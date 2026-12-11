#!/usr/bin/env python3
"""Moorea driver-staging harness (stdlib only).

Runs scripts/stage-drivers.py fresh into tmp/phase-drivers2/harness-staging
(manifest to tmp, never the root out/), then asserts:
  - manifest JSON valid; INF counts/paths/hashes match a fresh staged scan
  - every '+' line of the base Moorea patches, plus the PIL-ext patch
    (patches/moorea-pil-ext-subsys.patch, applied after moorea-pil-pgm
    when present), is present, decoded, in its staged target INF; every
    SUBSYS_SEC07150 line likewise; per-INF patched_by lists agree
  - pil_ext_patch flag: APPLIED with pil-ext patched-INF/SEC counts when
    the patch file is present, PENDING with base-only counts when absent;
    a second run with --extra-patch pointing at a missing file must also
    degrade to PENDING (exit 0), never crash
  - checklist HID set == independently parsed DSDT _HID QCOMxxxx set
    (acpi/perfect2/a71-perfect2.dsl if present, else acpi/merged/...);
    every HID without an INF carries an explicit NO-INF* verdict row;
    gap_hid_audit rows for QCOM1409/QCOM24A5/QCOM2466 carry the audited
    verdicts and decoded BSP INF line counts (2/0/0)
  - manifest summary counts are self-consistent; source commit pinned
  - seed: flip one byte in a staged INF copy (tmp only) -> stage
    --verify exits 1 naming the path; restore byte -> verify exits 0
Writes logs/phase-drivers2-harness.log + logs/phase-drivers2-seed.log.
Exit 0 = PASS, 1 = FAIL.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STAGE = ROOT / "scripts/stage-drivers.py"
TMP = ROOT / "tmp/phase-drivers2"
STAGING = TMP / "harness-staging"
MANIFEST = TMP / "harness-manifest.json"
PENDING_STAGING = TMP / "pending-staging"
PENDING_MANIFEST = TMP / "pending-manifest.json"
PATCHES = [ROOT / "patches/moorea-a71-subsys.patch",
           ROOT / "patches/moorea-amss-subsys.patch",
           ROOT / "patches/moorea-pil-pgm.patch"]
PIL_EXT = ROOT / "patches/moorea-pil-ext-subsys.patch"
GAP_EXPECTED = {  # lane AR audit: hid -> (verdict, decoded BSP INF lines)
    "QCOM1409": ("UNKNOWN-needs-device-test", 2),
    "QCOM24A5": ("BSP-INF-missing-proven", 0),
    "QCOM2466": ("BSP-INF-missing-proven", 0),
}
EXPECTED_COMMIT = "3a2f39bc612f648c1e12c6dfa38821229b0e95c7"
SEED_INF = "Drivers/WLAN/qcwlan7150.inf"

fails = []
log_lines = []
seed_lines = []


def emit(s=""):
    print(s)
    log_lines.append(s)


def check(label, ok, detail=""):
    emit(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def sha256_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def decode(raw):
    return raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") \
        else raw.decode("utf-8", "surrogateescape")


def strip_comments(text):
    out, i, in_str = [], 0, False
    while i < len(text):
        c = text[i]
        if in_str:
            out.append(c)
            in_str = c != '"'
        elif c == '"':
            in_str = True
            out.append(c)
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = len(text) if j < 0 else j + 2
            out.append("".join("\n" if ch == "\n" else " " for ch in text[i:j]))
            i = j - 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            j = len(text) if j < 0 else j
            out.append(" " * (j - i))
            i = j - 1
        else:
            out.append(c)
        i += 1
    return "".join(out)


def dsdt_hids():
    for cand in ("acpi/perfect2/a71-perfect2.dsl", "acpi/merged/a71-merged.dsl"):
        p = ROOT / cand
        if p.exists():
            text = strip_comments(p.read_text(errors="replace"))
            return p, {v.upper() for v in re.findall(
                r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"\s*\)', text)
                if v.upper().startswith("QCOM")}
    return None, set()


def main():
    for p in [STAGE, *PATCHES]:
        if not check(f"source exists {p.relative_to(ROOT)}", p.exists()):
            return finish()
    pil_present = PIL_EXT.is_file()
    emit(f"pil-ext patch at harness start: "
         f"{'PRESENT ' + PIL_EXT.relative_to(ROOT).as_posix() if pil_present else 'ABSENT (expect PENDING)'}")
    applied_patches = PATCHES + ([PIL_EXT] if pil_present else [])

    proc = subprocess.run(
        [sys.executable, str(STAGE), "--out", str(STAGING),
         "--manifest", str(MANIFEST)],
        cwd=ROOT, capture_output=True, text=True)
    for ln in (proc.stdout + proc.stderr).splitlines():
        emit(ln)
    if not check("stage-drivers.py fresh run into tmp exits 0",
                 proc.returncode == 0, f"exit={proc.returncode}"):
        return finish()

    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        check("manifest JSON valid", True, f"{MANIFEST.relative_to(ROOT)}")
    except Exception as e:  # noqa: BLE001 - harness must report, not crash
        check("manifest JSON valid", False, repr(e))
        return finish()

    staged = {p.relative_to(STAGING).as_posix(): p
              for p in STAGING.rglob("*")
              if p.is_file() and p.suffix.lower() == ".inf"}
    entries = {e["path"]: e for e in manifest.get("infs", [])}
    check("INF count: manifest == fresh staged scan",
          len(entries) == len(staged) == manifest["summary"]["inf_total"],
          f"manifest={len(entries)} scan={len(staged)}")
    check("INF path sets equal", set(entries) == set(staged),
          f"only-manifest={sorted(set(entries) - set(staged))[:3]} "
          f"only-scan={sorted(set(staged) - set(entries))[:3]}")
    bad_hash = [rel for rel, e in entries.items() if rel in staged and (
        sha256_file(staged[rel]) != e["sha256_after"]
        or staged[rel].stat().st_size != e["size"])]
    check("every INF sha256_after/size matches fresh re-hash",
          not bad_hash, f"mismatches={bad_hash[:5] or 'none'}")
    check("source commit pinned to Moorea 3a2f39b",
          manifest.get("source", {}).get("commit") == EXPECTED_COMMIT,
          f"commit={manifest.get('source', {}).get('commit')}")

    # Every '+' patch line (incl. SEC07150 + PGCM) present decoded in target.
    added, sec_added = 0, 0
    missing = []
    patch_targets = {}
    for patch in applied_patches:
        target, cache = None, {}
        for line in patch.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("+++ b/"):
                target = line[6:].strip()
                patch_targets.setdefault(patch.name, []).append(target)
            elif line.startswith("+") and not line.startswith("+++") and target:
                content = line[1:].strip()
                added += 1
                sec_added += "SEC07150" in content
                if target not in cache:
                    p = STAGING / target
                    cache[target] = ({ln.strip() for ln in decode(p.read_bytes()).splitlines()}
                                     if p.is_file() else set())
                if content not in cache[target]:
                    missing.append(f"{patch.name}:{target}:{content[:80]}")
    check(f"every '+' patch line present in staged INFs (decoded grep, {added} lines)",
          not missing, f"missing={missing[:5] or 'none'}")
    check("every SEC07150 patch line present (counted from patches)",
          sec_added > 0 and manifest["summary"]["sec07150_subsys_lines"] == sec_added,
          f"patch SEC lines={sec_added} manifest={manifest['summary']['sec07150_subsys_lines']}")

    # PIL-ext integration: flag + counts delta (or PENDING when absent).
    want_targets = {t for v in patch_targets.values() for t in v}
    want_flag = "APPLIED" if pil_present else "PENDING"
    check("pil_ext_patch flag matches patch-file presence",
          manifest.get("pil_ext_patch") == want_flag
          and manifest["summary"].get("pil_ext_patch") == want_flag,
          f"manifest={manifest.get('pil_ext_patch')} want={want_flag}")
    check("patched INF count == distinct applied-patch targets",
          manifest["summary"]["patched_inf_count"] == len(want_targets),
          f"manifest={manifest['summary']['patched_inf_count']} want={len(want_targets)}")
    patched_by_bad = [e["path"] for e in entries.values()
                      if e.get("patched_by") is None
                      or bool(e.get("patched_by")) != bool(e.get("patched"))]
    check("per-INF patched_by present and agrees with patched flag",
          not patched_by_bad, f"bad={patched_by_bad[:5] or 'none'}")
    if pil_present:
        pil_targets = patch_targets.get(PIL_EXT.name, [])
        pil_bad = [t for t in pil_targets
                   if PIL_EXT.name not in " ".join(entries.get(t, {}).get("patched_by", []))]
        check(f"pil-ext patched INFs carry patched_by ({len(pil_targets)} targets)",
              not pil_bad and len(pil_targets) == 3, f"bad={pil_bad or 'none'}")

    # Gap-HID audit rows (1409 REV-only, 24A5/2466 no BSP INF).
    gap_rows = {r["hid"]: r for r in manifest.get("gap_hid_audit", [])}
    check("gap_hid_audit rows present for QCOM1409/QCOM24A5/QCOM2466",
          set(gap_rows) == set(GAP_EXPECTED), f"got={sorted(gap_rows)}")
    gap_bad = [hid for hid, (verdict, lines) in GAP_EXPECTED.items()
               if gap_rows.get(hid, {}).get("verdict") != verdict
               or gap_rows.get(hid, {}).get("bsp_inf_decoded_lines") != lines]
    check("gap verdicts + decoded BSP INF line counts (1409=2, storage=0)",
          not gap_bad, f"bad={gap_bad or 'none'}")

    # DSDT HID checklist, independently parsed.
    dsdt_path, want_hids = dsdt_hids()
    rows = manifest.get("checklist", [])
    got_hids = {r["hid"] for r in rows}
    check("checklist HID set == independently parsed DSDT _HID QCOM set",
          got_hids == want_hids,
          f"dsdt={dsdt_path.relative_to(ROOT) if dsdt_path else None} "
          f"want={len(want_hids)} got={len(got_hids)} "
          f"diff={sorted(want_hids ^ got_hids) or 'none'}")
    no_inf_bad = [r["hid"] for r in rows
                  if not r["inf_present"] and not r["verdict"].startswith("NO-INF")]
    check("every HID without INF has explicit NO-INF* verdict row",
          not no_inf_bad, f"bad={no_inf_bad or 'none'}")
    dangling = [r["hid"] for r in rows if r["inf_present"]
                and (not r["infs"] or any(i not in entries for i in r["infs"]))]
    check("every HID with INF names staged INF paths from manifest",
          not dangling, f"dangling={dangling or 'none'}")
    s = manifest["summary"]
    check("summary self-consistent (patched/ready/gap/no-inf counts)",
          s["patched_inf_count"] == sum(e["patched"] for e in entries.values())
          and s["ready_count"] + s["gap_count"] + s["no_inf_count"] == s["checklist_total"]
          and s["checklist_total"] == len(rows),
          f"summary={s}")

    # PENDING path: --extra-patch at a missing file degrades gracefully.
    missing_patch = TMP / "no-such-pil-ext.patch"
    missing_patch.unlink(missing_ok=True)
    pproc = subprocess.run(
        [sys.executable, str(STAGE), "--out", str(PENDING_STAGING),
         "--manifest", str(PENDING_MANIFEST),
         "--extra-patch", str(missing_patch)],
        cwd=ROOT, capture_output=True, text=True)
    for ln in (pproc.stdout + pproc.stderr).splitlines():
        emit(ln)
    base_targets = {t for name, v in patch_targets.items()
                    if name != PIL_EXT.name for t in v}
    base_sec = sum(1 for patch in PATCHES
                   for ln in patch.read_text(encoding="utf-8", errors="replace").splitlines()
                   if ln.startswith("+") and not ln.startswith("+++")
                   and "SEC07150" in ln)
    try:
        pman = json.loads(PENDING_MANIFEST.read_text(encoding="utf-8"))
        p_ok = (pman.get("pil_ext_patch") == "PENDING"
                and pman["summary"]["patched_inf_count"] == len(base_targets)
                and pman["summary"]["sec07150_subsys_lines"] == base_sec)
        p_detail = (f"flag={pman.get('pil_ext_patch')} "
                    f"patched={pman['summary']['patched_inf_count']} want={len(base_targets)} "
                    f"sec={pman['summary']['sec07150_subsys_lines']} want={base_sec}")
    except Exception as e:  # noqa: BLE001
        p_ok, p_detail = False, repr(e)
    check("missing --extra-patch -> PENDING skip, base counts, exit 0",
          pproc.returncode == 0 and "PENDING" in pproc.stdout and p_ok,
          f"exit={pproc.returncode} {p_detail}")

    # Seed: corrupt one staged byte (tmp only) -> --verify must fail by name.
    seed_path = STAGING / SEED_INF
    raw = bytearray(seed_path.read_bytes())
    orig = raw[100]
    raw[100] ^= 0xFF
    seed_path.write_bytes(raw)
    seed_lines.append(f"seed: flipped byte 100 of {SEED_INF} "
                      f"(0x{orig:02x} -> 0x{raw[100]:02x}, tmp copy only)")
    vbad = subprocess.run([sys.executable, str(STAGE), "--verify",
                           "--out", str(STAGING), "--manifest", str(MANIFEST)],
                          cwd=ROOT, capture_output=True, text=True)
    seed_lines.append(f"verify-corrupt exit={vbad.returncode}")
    seed_lines.extend((vbad.stdout + vbad.stderr).splitlines())
    check("seed: corrupted staged INF detected by --verify (exit 1, path named)",
          vbad.returncode == 1 and f"HASH-MISMATCH {SEED_INF}" in vbad.stdout,
          f"exit={vbad.returncode}")
    raw[100] ^= 0xFF
    seed_path.write_bytes(raw)
    vgood = subprocess.run([sys.executable, str(STAGE), "--verify",
                            "--out", str(STAGING), "--manifest", str(MANIFEST)],
                           cwd=ROOT, capture_output=True, text=True)
    seed_lines.append(f"verify-restored exit={vgood.returncode}")
    seed_lines.extend((vgood.stdout + vgood.stderr).splitlines())
    check("seed: byte restored -> --verify PASS (exit 0)",
          vgood.returncode == 0, f"exit={vgood.returncode}")
    return finish()


def finish():
    emit(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks)")
    for log_path, lines in ((ROOT / "logs/phase-drivers2-harness.log", log_lines),
                            (ROOT / "logs/phase-drivers2-seed.log", seed_lines)):
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
