#!/usr/bin/env python3
"""Stdlib harness for patches/moorea-pil-pgm.patch (PILPGMRECOVER lane).

Static mode (default): patch exists + sha256 (recovered blob e21d12ff),
target/SEC/PGCM/MODEM tokens, stage-drivers stack order (a71 < amss <
pil-pgm < pil-ext slot), dry-run next-blocker tokens embedded, merged8
PILC/PDSR/AMSS _HID/_SUB tokens, flip-seed segment. Live BSP mode
(--bsp DIR, or auto-detected pristine tree): decoded-copy stacked
apply a71->amss->pil-pgm rc0, per-INF counts. Own scratch
tmp/phase-pilpgmrecover/test-pilpgmrecover/, removed on exit.
--seed-only: flipped tmp patch copy must FAIL token check (exit 1).
"""
import argparse
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches/moorea-pil-pgm.patch"
A71_PATCH = ROOT / "patches/moorea-a71-subsys.patch"
AMSS_PATCH = ROOT / "patches/moorea-amss-subsys.patch"
TARGETS = [
    "Drivers/SOC/HexagonLoader/qcpil7150.inf",
    "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf",
]
EXPECTED_SHA256 = "d476fad2ac1673e0976357e9602ab94e0aa9a501ba8bc4c4113359b445595bf5"
EXPECTED_BLOB = "e21d12ff17a9e3c9807829b1731578a950f7f80d"
# Dry-run next blocker (embedded token): pil-pgm restored -> stage-drivers
# rc0 with pil-ext skipped gracefully; only remaining referenced patch gap.
NEXT_BLOCKER_PATCH = "patches/moorea-pil-ext-subsys.patch"
NEXT_BLOCKER_TOKEN = "pil_ext_patch: PENDING"
WARNING_TOKEN = "WARNING: extra patch missing, skipping (pil_ext_patch: PENDING)"
SEC_RE = re.compile(r"ACPI\\VEN_QCOM&DEV_(141E|14DF|14DC)&SUBSYS_SEC07150")
PGCM_ADDED = ("+HKR, PGCM, BaseAddress, %REG_DWORD%, 0x8D000000",
              "+HKR, PGCM, Size,        %REG_DWORD%, 0x8C00000")
MODEM_ADDED = ("+HKR, SubsystemLoad\\MODEM, MemoryAddress, %REG_DWORD%, 0x8D000000",
               "+HKR, SubsystemLoad\\MODEM, MemoryReservation, %REG_DWORD%, 0x8C00000")
FAILS = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAILS.append(msg)
    return cond


def parse(patch_path):
    text = patch_path.read_text(encoding="utf-8")
    targets = [ln[6:].strip() for ln in text.splitlines() if ln.startswith("+++ b/")]
    added = [ln for ln in text.splitlines()
             if ln.startswith("+") and not ln.startswith("+++")]
    removed = [ln for ln in text.splitlines()
               if ln.startswith("-") and not ln.startswith("---")]
    return text, targets, added, removed


def token_check(patch_path):
    """(ok, detail): 2 targets, 3 SEC lines (141E/14DF/14DC), PGCM+MODEM winner values."""
    _, targets, added, removed = parse(patch_path)
    sec = [ln for ln in added if "SUBSYS_SEC07150" in ln]
    devs = sorted(m.group(1) for ln in sec for m in [SEC_RE.search(ln)] if m)
    ok = (targets == TARGETS and len(sec) == 3
          and devs == ["141E", "14DC", "14DF"]
          and all(tok in added for tok in PGCM_ADDED + MODEM_ADDED)
          and any("0x8B000000" in ln for ln in removed)
          and all("SEC07151" not in ln and "qcpil9999" not in ln for ln in added))
    return ok, f"targets={targets} sec_lines={len(sec)} devs={devs}"


def decode(raw):
    if raw[:2] == b"\xff\xfe":
        return raw.decode("utf-16"), lambda t: b"\xff\xfe" + t.encode("utf-16-le")
    return raw.decode("utf-8", "surrogateescape"), lambda t: t.encode("utf-8", "surrogateescape")


def live_apply(bsp, work):
    present = bsp.is_dir()
    check(present, f"live BSP dir exists: {bsp}")
    if not present:
        return
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    plan = []
    for pp in (A71_PATCH, AMSS_PATCH, PATCH):
        if not pp.is_file():
            continue
        _, targets, _, _ = parse(pp)
        if all((bsp / t).is_file() for t in targets):
            plan.append((pp, targets))
    check(any(pp == PATCH for pp, _ in plan), "live: pil-pgm targets present in BSP tree")
    for pp, targets in plan:
        for rel in targets:
            text, _ = decode((bsp / rel).read_bytes())
            check("SEC07150" not in text, f"live pristine 0 SEC07150: {rel}")
            dst = work / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8", newline="")
    for pp, _ in plan:
        r = subprocess.run(["git", "apply", "--whitespace=nowarn", str(pp.resolve())],
                           cwd=work, capture_output=True, text=True)
        check(r.returncode == 0, f"live apply rc0: {pp.relative_to(ROOT)} rc={r.returncode} {r.stderr.strip()}")
        if r.returncode != 0:
            return
    mpss = work / TARGETS[1]
    if mpss.is_file():
        text = mpss.read_text(encoding="utf-8")
        hits = [ln for ln in text.splitlines() if "SUBSYS_SEC07150" in ln]
        devs = sorted({m.group(1) for ln in hits for m in [SEC_RE.search(ln)] if m})
        check(len(hits) == 3 and devs == ["141E", "14DC", "14DF"],
              f"live stacked mpss-ext SEC07150 lines=3 devs={devs} (got {len(hits)})")
        check("0x8D000000" in text and "0x8C00000" in text,
              "live stacked MODEM winner 0x8D000000/0x8C00000")
    qcpil = work / TARGETS[0]
    if qcpil.is_file():
        text = qcpil.read_text(encoding="utf-8")
        check(text.count("SUBSYS_SEC07150") == 0
              and any(tok[1:] in text for tok in PGCM_ADDED),
              "live stacked qcpil PGCM-only: 0 SEC lines, winner PGCM values")
    infs = list(bsp.rglob("*.inf")) if bsp.is_dir() else []
    print(f"live BSP inf_count={len(infs)} plan={[str(p.relative_to(ROOT)) for p,_ in plan]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bsp", help="BSP tree for live mode (default: auto-detect)")
    ap.add_argument("--seed-only", action="store_true",
                    help="exit 1 if flipped copy does not FAIL (honest seed failure)")
    ap.add_argument("--static-only", action="store_true", help="skip live BSP mode")
    args = ap.parse_args()
    scratch = ROOT / "tmp/phase-pilpgmrecover/test-pilpgmrecover"
    try:
        # --- seed segment: flip target INF token in a tmp copy must FAIL ---
        scratch.mkdir(parents=True, exist_ok=True)
        flipped = scratch / "moorea-pil-pgm-flipped.patch"
        if PATCH.is_file():
            flipped.write_text(PATCH.read_text(encoding="utf-8").replace(
                "qcpil7150.inf", "qcpil9999.inf"), encoding="utf-8")
            ok_c, det_c = token_check(PATCH)
            ok_f, det_f = token_check(flipped)
            if args.seed_only:
                print(f"{'PASS' if ok_c else 'FAIL'} canonical: {det_c}")
                verdict = "PASS" if not ok_f else "FAIL"
                print(f"{verdict} flipped-copy target-INF token check must FAIL: {det_f}")
                print("SEED-ONLY RESULT: " + ("FAIL (expected, flipped target INF token)" if not ok_f else "unexpected PASS"))
                return 0 if ok_f else 1
            check(ok_c, f"canonical token check: {det_c}")
            check(not ok_f, f"seed flipped qcpil7150.inf->qcpil9999.inf FAILs token check: {det_f}")
        elif args.seed_only:
            print("FAIL seed: canonical patch missing")
            return 1

        # --- static patch asserts ---
        check(PATCH.is_file(), "patch exists: patches/moorea-pil-pgm.patch")
        if PATCH.is_file():
            sha = hashlib.sha256(PATCH.read_bytes()).hexdigest()
            check(sha == EXPECTED_SHA256,
                  f"patch sha256 recovered blob {EXPECTED_BLOB}: {sha}")
            _, targets, added, removed = parse(PATCH)
            sec = [ln for ln in added if "SUBSYS_SEC07150" in ln]
            check(targets == TARGETS, f"INF count == 2 targets {targets}")
            check(len(sec) == 3, f"added SEC07150 lines == 3 (got {len(sec)})")
            for ln in sec:
                check(bool(SEC_RE.search(ln)), f"shape DEV_(141E|14DF|14DC)&SUBSYS_SEC07150: {ln.strip()}")
            check(len(added) == 7 and len(removed) == 4,
                  f"added==7 (3 SEC + 2 PGCM + 2 MODEM), removed==4 (got {len(added)}/{len(removed)})")
            for tok in PGCM_ADDED + MODEM_ADDED:
                check(tok in added, f"winner value line: {tok}")
            check(not any("SUBSYS_SEC07150" in ln for ln in removed),
                  "no SEC line removed (qcpil PGCM-only/0 SEC)")
        # predecessor stack contributions (historical partials)
        if A71_PATCH.is_file():
            _, t71, a71, _ = parse(A71_PATCH)
            s71 = [ln for ln in a71 if "SUBSYS_SEC07150" in ln]
            check(len(t71) == 4 and len(s71) == 5, f"a71 patch 4 INFs/5 SEC lines (got {len(t71)}/{len(s71)})")
        if AMSS_PATCH.is_file():
            _, tam, aam, _ = parse(AMSS_PATCH)
            sam = [ln for ln in aam if "SUBSYS_SEC07150" in ln]
            check(len(tam) == 1 and len(sam) == 2, f"amss patch 1 INF/2 SEC lines (got {len(tam)}/{len(sam)})")
        # live full-set manifest tokens, if present (not required post-cleanup)
        # SHAFIX4: live manifest refreshed by AUDINT (audio -> 12/19) then
        # MCFGINT (mcfg -> 13/20), superseding PILPGMRECOVER-era historical
        # 10/17 (4-patch). Pil-pgm patches[] entry below retained in refresh.
        manifest = ROOT / "out/driver-manifest.json"
        if manifest.is_file():
            import json
            d = json.loads(manifest.read_text(encoding="utf-8"))
            summ = d.get("summary", {})
            check(summ.get("patched_inf_count") == 13 and summ.get("sec07150_subsys_lines") == 20,
                  f"live manifest 13 patched INFs/20 SEC lines (supersedes historical 10/17): {summ.get('patched_inf_count')}/{summ.get('sec07150_subsys_lines')}")
            pgm = [p for p in d.get("patches", []) if p.get("file") == "patches/moorea-pil-pgm.patch"]
            check(len(pgm) == 1 and pgm[0].get("sha256") == EXPECTED_SHA256 and pgm[0].get("targets") == TARGETS,
                  "manifest pil-pgm entry sha256+targets match recovered patch")
        else:
            print("SKIP live manifest check (out/driver-manifest.json absent)")
        # stage-drivers order + mandatory list + pil-ext slot (stack-order asserts)
        sd = (ROOT / "scripts/stage-drivers.py").read_text(encoding="utf-8")
        block = sd[sd.find("PATCHES = ["):sd.find("]", sd.find("PATCHES = ["))]
        idx = [block.find(x) for x in ("moorea-a71-subsys.patch", "moorea-amss-subsys.patch", "moorea-pil-pgm.patch")]
        check(all(i >= 0 for i in idx) and idx == sorted(idx), f"stage-drivers order a71<amss<pil-pgm: {idx}")
        check(sd.find("PIL_EXT_PATCH") > sd.find("PATCHES = ["),
              "stage-drivers PIL-ext slot defined after PATCHES block")
        # dry-run next-blocker tokens embedded (pil-ext is the only remaining gap)
        check(NEXT_BLOCKER_PATCH in sd, f"stage-drivers references next blocker: {NEXT_BLOCKER_PATCH}")
        check(NEXT_BLOCKER_TOKEN in sd and WARNING_TOKEN in sd,
              f"dry-run blocker token: {WARNING_TOKEN}")
        print(f"next-blocker patch present={ (ROOT / NEXT_BLOCKER_PATCH).is_file() } "
              f"(absent -> pil_ext_patch: PENDING, non-fatal; present -> APPLIED slot)")
        audit = ROOT / "PILPGMRECOVER-AUDIT.md"
        if audit.is_file():
            at = audit.read_text(encoding="utf-8")
            check(NEXT_BLOCKER_PATCH in at and NEXT_BLOCKER_TOKEN in at,
                  "audit embeds dry-run next-blocker tokens")
        # merged8 PIL-device evidence (PILC 14DF, PDSR 14DC, AMSS 141E)
        dsl = ROOT / "acpi/merged8/a71-merged8.dsl"
        if dsl.is_file():
            t = dsl.read_text(encoding="utf-8", errors="replace")
            check('Name (PSUB, "SEC07150")' in t, "merged8 PSUB SEC07150")
            for dev, hid in (("PILC", "QCOM14DF"), ("PDSR", "QCOM14DC")):
                m = re.search(rf"Device\s*\(\s*{dev}\s*\)\s*\{{(.*?)\n\s*\}}", t, re.S)
                seg = m.group(1) if m else ""
                check(f'"{hid}"' in seg and r"Alias (\_SB.PSUB, _SUB)" in seg,
                      f"merged8 {dev} _HID {hid} + Alias PSUB _SUB")
            m = re.search(r"Device\s*\(\s*AMSS\s*\)\s*\{(.*?)\n\s*Device\s*\(\s*QWLN\s*\)", t, re.S)
            seg = m.group(1) if m else ""
            check('"QCOM141E"' in seg and r"Alias (\_SB.PSUB, _SUB)" in seg,
                  "merged8 AMSS _HID QCOM141E + Alias PSUB _SUB")
        # --- live BSP mode if available ---
        if not args.static_only:
            cands = [pathlib.Path(args.bsp)] if args.bsp else [
                ROOT / "tmp/phase-drivers2/moorea-pristine",
                ROOT / "tmp/phase-pilpgmrecover/bsp-snapshot",
            ]
            for c in cands:
                bsp = c if c.is_absolute() else ROOT / c
                if (bsp / TARGETS[0]).is_file():
                    live_apply(bsp, scratch / "live")
                    break
            else:
                print("SKIP live BSP mode (no BSP tree with target INF; static PASS stands)")
        print("RESULT: " + ("PASS" if not FAILS else f"FAIL ({len(FAILS)})"))
        return 1 if FAILS else 0
    finally:
        if scratch.exists():
            shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
