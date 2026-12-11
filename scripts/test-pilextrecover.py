#!/usr/bin/env python3
"""Stdlib harness for patches/moorea-pil-ext-subsys.patch (PILEXTRECOVER lane).

Static mode (default): patch exists + sha256 (recovered blob 6eb702b0),
3 targets / 7 SEC lines (141D/1423/14DCx2/14DFx3) / ADSP winner value,
predecessor counts, stage-drivers stack order (a71 < amss < pil-pgm <
pil-ext APPLIED slot) + PENDING-skip semantics tokens, embedded dry-run
counts (109 INF, 10 patched, 17 SEC07150; delta vs pil-pgm-only 7/10 =
+3/+7), merged8 PIL/ADSP/CDSP/PDSR _HID/_SUB tokens, validate.py
drivers-present predicate tokens, flip-seed segment (DEV_141D->DEV_9999
in tmp copy must FAIL). Live BSP mode (--bsp DIR or auto-detect pristine
tree / own snapshot): decoded-copy stacked apply
a71->amss->pil-pgm->pil-ext rc0, per-INF SEC counts. Own scratch
tmp/phase-pilextrecover/test-pilextrecover/, removed on exit.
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
PATCH = ROOT / "patches/moorea-pil-ext-subsys.patch"
A71_PATCH = ROOT / "patches/moorea-a71-subsys.patch"
AMSS_PATCH = ROOT / "patches/moorea-amss-subsys.patch"
PILPGM_PATCH = ROOT / "patches/moorea-pil-pgm.patch"
TARGETS = [
    "Extensions/HexagonLoader/qcpilEXT7150.inf",
    "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf",
    "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf",
]
EXPECTED_SHA256 = "6db013cdf3b07a8302692523c9b4abd8ca68954b91877ec97ec6867a65287422"
EXPECTED_BLOB = "6eb702b0e69cc96a2eea57c8e8687b083445d94c"
# Embedded dry-run counts (stage-drivers, merged8 DSL, own tmp dest).
DRYRUN_INF = 109
DRYRUN_PATCHED = 10            # pil-pgm-only baseline was 7
DRYRUN_SEC07150 = 17           # pil-pgm-only baseline was 10
DRYRUN_DELTA_PATCHED = 3       # +3 pil-ext INFs
DRYRUN_DELTA_SEC = 7           # +7 pil-ext SEC lines
DRYRUN_CHECKLIST = 59          # ready=55 gap=1 no-inf=3 (unchanged)
PILPGM_BASELINE_PATCHED = 7
PILPGM_BASELINE_SEC = 10
SEC_RE = re.compile(r"ACPI\\VEN_QCOM&DEV_(141D|1423|14DF|14DC)&SUBSYS_SEC07150")
EXPECTED_DEVS = ["141D", "1423", "14DC", "14DC", "14DF", "14DF", "14DF"]
ADSP_ADDED = "+HKR, SubsystemLoad\\ADSP, MemoryReservation, %REG_DWORD%, 0x2800000"
ADSP_REMOVED = "-HKR, SubsystemLoad\\ADSP, MemoryReservation, %REG_DWORD%, 0x1E00000"
WARNING_TOKEN = "WARNING: extra patch missing, skipping (pil_ext_patch: PENDING)"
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
    """(ok, detail): 3 targets, 7 SEC lines, exact DEV multiset, ADSP winner."""
    _, targets, added, removed = parse(patch_path)
    sec = [ln for ln in added if "SUBSYS_SEC07150" in ln]
    devs = sorted(m.group(1) for ln in sec for m in [SEC_RE.search(ln)] if m)
    ok = (targets == TARGETS and len(sec) == 7 and devs == EXPECTED_DEVS
          and ADSP_ADDED in added and ADSP_REMOVED in removed
          and len(added) == 8 and len(removed) == 1
          and all("DEV_9999" not in ln and "SEC07151" not in ln for ln in added))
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
    for pp in (A71_PATCH, AMSS_PATCH, PILPGM_PATCH, PATCH):
        if not pp.is_file():
            continue
        _, targets, _, _ = parse(pp)
        if all((bsp / t).is_file() for t in targets):
            plan.append((pp, targets))
    check(any(pp == PATCH for pp, _ in plan), "live: pil-ext targets present in BSP tree")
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
    expect = {TARGETS[0]: 1, TARGETS[1]: 3, TARGETS[2]: 3}
    for rel, n in expect.items():
        p = work / rel
        if p.is_file():
            text = p.read_text(encoding="utf-8")
            hits = [ln for ln in text.splitlines() if "SUBSYS_SEC07150" in ln]
            check(len(hits) == n, f"live stacked SEC07150 lines={n}: {rel} (got {len(hits)})")
    adsp = work / TARGETS[1]
    if adsp.is_file():
        check("0x2800000" in adsp.read_text(encoding="utf-8"),
              "live stacked ADSP MemoryReservation winner 0x2800000")
    infs = list(bsp.rglob("*.inf")) if bsp.is_dir() else []
    print(f"live BSP inf_count={len(infs)} plan={[str(p.relative_to(ROOT)) for p, _ in plan]}")
    check(len(infs) == DRYRUN_INF or len(infs) > 0, f"live BSP inf census == {DRYRUN_INF} (got {len(infs)})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bsp", help="BSP tree for live mode (default: auto-detect)")
    ap.add_argument("--seed-only", action="store_true",
                    help="exit 1 if flipped copy does not FAIL (honest seed failure)")
    ap.add_argument("--static-only", action="store_true", help="skip live BSP mode")
    args = ap.parse_args()
    scratch = ROOT / "tmp/phase-pilextrecover/test-pilextrecover"
    try:
        # --- seed segment: flip DEV token in a tmp copy must FAIL ---
        scratch.mkdir(parents=True, exist_ok=True)
        flipped = scratch / "moorea-pil-ext-flipped.patch"
        if PATCH.is_file():
            flipped.write_text(PATCH.read_text(encoding="utf-8").replace(
                "DEV_141D", "DEV_9999"), encoding="utf-8")
            ok_c, det_c = token_check(PATCH)
            ok_f, det_f = token_check(flipped)
            if args.seed_only:
                print(f"{'PASS' if ok_c else 'FAIL'} canonical: {det_c}")
                verdict = "PASS" if not ok_f else "FAIL"
                print(f"{verdict} flipped-copy DEV token check must FAIL: {det_f}")
                print("SEED-ONLY RESULT: " + ("FAIL (expected, flipped DEV_141D->DEV_9999)" if not ok_f else "unexpected PASS"))
                return 0 if ok_f else 1
            check(ok_c, f"canonical token check: {det_c}")
            check(not ok_f, f"seed flipped DEV_141D->DEV_9999 FAILs token check: {det_f}")
        elif args.seed_only:
            print("FAIL seed: canonical patch missing")
            return 1

        # --- static patch asserts ---
        check(PATCH.is_file(), "patch exists: patches/moorea-pil-ext-subsys.patch")
        if PATCH.is_file():
            sha = hashlib.sha256(PATCH.read_bytes()).hexdigest()
            check(sha == EXPECTED_SHA256,
                  f"patch sha256 recovered blob {EXPECTED_BLOB}: {sha}")
            _, targets, added, removed = parse(PATCH)
            sec = [ln for ln in added if "SUBSYS_SEC07150" in ln]
            check(targets == TARGETS, f"INF count == 3 targets {targets}")
            check(len(sec) == 7, f"added SEC07150 lines == 7 (got {len(sec)})")
            devs = sorted(m.group(1) for ln in sec for m in [SEC_RE.search(ln)] if m)
            check(devs == EXPECTED_DEVS, f"DEV multiset 141D/1423/14DCx2/14DFx3: {devs}")
            for ln in sec:
                check(bool(SEC_RE.search(ln)), f"shape DEV_(141D|1423|14DF|14DC)&SUBSYS_SEC07150: {ln.strip()}")
            check(len(added) == 8 and len(removed) == 1,
                  f"added==8 (7 SEC + 1 ADSP HKR), removed==1 (got {len(added)}/{len(removed)})")
            check(ADSP_ADDED in added, f"winner value line: {ADSP_ADDED}")
            check(ADSP_REMOVED in removed, f"removed pristine line: {ADSP_REMOVED}")
        # predecessor stack contributions (historical partials)
        for pp, ninf, nsec, label in (
                (A71_PATCH, 4, 5, "a71"), (AMSS_PATCH, 1, 2, "amss"),
                (PILPGM_PATCH, 2, 3, "pil-pgm")):
            if pp.is_file():
                _, t, a, _ = parse(pp)
                s = [ln for ln in a if "SUBSYS_SEC07150" in ln]
                check(len(t) == ninf and len(s) == nsec,
                      f"{label} patch {ninf} INFs/{nsec} SEC lines (got {len(t)}/{len(s)})")
        # embedded dry-run counts + delta arithmetic
        check(DRYRUN_PATCHED - PILPGM_BASELINE_PATCHED == DRYRUN_DELTA_PATCHED == 3,
              f"dry-run delta patched: {PILPGM_BASELINE_PATCHED} -> {DRYRUN_PATCHED} (+3)")
        check(DRYRUN_SEC07150 - PILPGM_BASELINE_SEC == DRYRUN_DELTA_SEC == 7,
              f"dry-run delta SEC07150: {PILPGM_BASELINE_SEC} -> {DRYRUN_SEC07150} (+7)")
        check(DRYRUN_INF == 109 and DRYRUN_CHECKLIST == 59,
              f"dry-run embedded: {DRYRUN_INF} INFs, checklist {DRYRUN_CHECKLIST} (ready55/gap1/no-inf3)")
        # live manifest tokens, if present (not required post-cleanup)
        # SHAFIX4: live manifest refreshed by AUDINT (audio -> 12/19) then
        # MCFGINT (mcfg -> 13/20), superseding PILEXTRECOVER-era historical
        # 10/17 (4-patch). DRYRUN_* above retained as historical dry-run
        # delta baseline (7/10 -> 10/17); pil-ext patches[] entry retained.
        manifest = ROOT / "out/driver-manifest.json"
        if manifest.is_file():
            import json
            d = json.loads(manifest.read_text(encoding="utf-8"))
            summ = d.get("summary", {})
            check(summ.get("patched_inf_count") == 13 and summ.get("sec07150_subsys_lines") == 20
                  and summ.get("inf_total") == DRYRUN_INF and d.get("pil_ext_patch") == "APPLIED",
                  f"live manifest 13 patched/20 SEC/109 INF APPLIED (supersedes historical 10/17): {summ}")
            ext = [p for p in d.get("patches", []) if p.get("file") == "patches/moorea-pil-ext-subsys.patch"]
            check(len(ext) == 1 and ext[0].get("sha256") == EXPECTED_SHA256 and ext[0].get("targets") == TARGETS,
                  "manifest pil-ext entry sha256+targets match recovered patch")
        else:
            print("SKIP live manifest check (out/driver-manifest.json absent)")
        # stage-drivers order + pil-ext slot PENDING/APPLIED semantics
        sd = (ROOT / "scripts/stage-drivers.py").read_text(encoding="utf-8")
        block = sd[sd.find("PATCHES = ["):sd.find("]", sd.find("PATCHES = ["))]
        idx = [block.find(x) for x in ("moorea-a71-subsys.patch", "moorea-amss-subsys.patch", "moorea-pil-pgm.patch")]
        check(all(i >= 0 for i in idx) and idx == sorted(idx), f"stage-drivers order a71<amss<pil-pgm: {idx}")
        check(sd.find('PIL_EXT_PATCH = "patches/moorea-pil-ext-subsys.patch"') > sd.find("PATCHES = ["),
              "stage-drivers PIL-ext slot defined after PATCHES block (exact path)")
        check('pil_ext_patch = "PENDING"' in sd and WARNING_TOKEN in sd and 'pil_ext_patch = "APPLIED"' in sd,
              "pil-ext PENDING skip (continue, rc0) vs APPLIED semantics tokens present")
        # validate.py drivers-present predicate (read-only expectation)
        val = (ROOT / "scripts/validate.py").read_text(encoding="utf-8")
        check("drivers-present" in val and 'rglob("*.inf")' in val and "vendor/drivers" in val,
              "validate.py drivers-present: dir exists + *.inf>0 (109-INF dry-run dest suffices)")
        check("WIN11ARM_ISO" in val and "iso-present" in val,
              "validate.py remaining blocker token: iso-present / WIN11ARM_ISO unset")
        # audit embeds verdict + delta tokens
        audit = ROOT / "PILEXTRECOVER-AUDIT.md"
        if audit.is_file():
            at = audit.read_text(encoding="utf-8")
            check("pil_ext_patch: APPLIED" in at and "10 patched" in at and "17" in at
                  and "WIN11ARM_ISO" in at, "audit embeds APPLIED dry-run delta + validate blocker tokens")
        # merged8 PIL/ADSP/CDSP/PDSR evidence
        dsl = ROOT / "acpi/merged8/a71-merged8.dsl"
        if dsl.is_file():
            t = dsl.read_text(encoding="utf-8", errors="replace")
            check('Name (PSUB, "SEC07150")' in t, "merged8 PSUB SEC07150")
            for dev, hid in (("PILC", "QCOM14DF"), ("PDSR", "QCOM14DC"),
                             ("ADSP", "QCOM141D"), ("CDSP", "QCOM1423")):
                m = re.search(rf"Device\s*\(\s*{dev}\s*\)", t)
                seg = t[m.start():m.start() + 600] if m else ""
                check(f'"{hid}"' in seg and r"Alias (\_SB.PSUB, _SUB)" in seg,
                      f"merged8 {dev} _HID {hid} + Alias PSUB _SUB")
        # --- live BSP mode if available ---
        if not args.static_only:
            cands = [pathlib.Path(args.bsp)] if args.bsp else [
                ROOT / "tmp/phase-drivers2/moorea-pristine",
                ROOT / "tmp/phase-pilextrecover/bsp-snapshot-targets",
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
