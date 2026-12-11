#!/usr/bin/env python3
"""Stdlib harness for patches/moorea-amss-subsys.patch (AMSSRECOVER lane).

Static mode (default): patch-parse asserts (1 target INF, 2 added
SEC07150 lines, DEV_141E shape, recovered sha256), stage-drivers order
(a71 before amss before pil-pgm), merged8 AMSS _HID/_SUB tokens, and
the flip-seed segment. Live BSP mode (--bsp DIR, or auto-detected
pristine/snapshot tree): decoded-copy stacked apply rc0, counts per INF.
Own scratch is tmp/phase-amssrecover/test-amssrecover/, removed on exit.
--seed-only: flipped tmp patch copy must FAIL the token check (exit 1).
"""
import argparse
import hashlib
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches/moorea-amss-subsys.patch"
A71_PATCH = ROOT / "patches/moorea-a71-subsys.patch"
TARGET = "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
EXPECTED_SHA256 = "9ad0c807dec1729056964aceafbeca6dad0383cc282697f58598a948ed0b6203"
LINE_RE = re.compile(r"^\+(?!\+\+).*VEN_QCOM&DEV_141E&SUBSYS_SEC07150")
SHAPE_RE = re.compile(r"ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SEC07150")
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
    return text, targets, added


def token_check(patch_path):
    """(ok, detail) for SEC07150/DEV_141E/1-INF/2-line token assert."""
    _, targets, added = parse(patch_path)
    sec = [ln for ln in added if "SUBSYS_SEC07150" in ln]
    ok = (targets == [TARGET] and len(sec) == 2
          and all(LINE_RE.match(ln) and SHAPE_RE.search(ln) for ln in sec)
          and all("SEC07151" not in ln for ln in added))
    return ok, f"targets={targets} sec_lines={len(sec)}"


def decode(raw):
    if raw[:2] == b"\xff\xfe":
        return raw.decode("utf-16"), lambda t: b"\xff\xfe" + t.encode("utf-16-le")
    return raw.decode("utf-8", "surrogateescape"), lambda t: t.encode("utf-8", "surrogateescape")


def live_apply(bsp, work):
    """Stacked a71->amss on decoded copies; only patches whose targets exist."""
    present = bsp.is_dir()
    check(present, f"live BSP dir exists: {bsp}")
    if not present:
        return
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    plan = []
    for pp in (A71_PATCH, PATCH):
        if not pp.is_file():
            continue
        _, targets, _ = parse(pp)
        if all((bsp / t).is_file() for t in targets):
            plan.append((pp, targets))
    check(any(pp == PATCH for pp, _ in plan), "live: amss targets present in BSP tree")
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
    if (work / TARGET).is_file():
        text = (work / TARGET).read_text(encoding="utf-8")
        hits = [ln for ln in text.splitlines() if "SUBSYS_SEC07150" in ln]
        check(len(hits) == 2 and all("DEV_141E" in ln for ln in hits),
              f"live stacked qcsubsys SEC07150 lines=2 (got {len(hits)})")
    infs = list(bsp.rglob("*.inf")) if bsp.is_dir() else []
    print(f"live BSP inf_count={len(infs)} plan={[str(p.relative_to(ROOT)) for p,_ in plan]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bsp", help="BSP tree for live mode (default: auto-detect)")
    ap.add_argument("--seed-only", action="store_true",
                    help="exit 1 if flipped copy does not FAIL (honest seed failure)")
    ap.add_argument("--static-only", action="store_true", help="skip live BSP mode")
    args = ap.parse_args()
    scratch = ROOT / "tmp/phase-amssrecover/test-amssrecover"
    try:
        # --- seed segment (in full run: flipped copy must fail; canonical pass) ---
        scratch.mkdir(parents=True, exist_ok=True)
        flipped = scratch / "moorea-amss-flipped.patch"
        if PATCH.is_file():
            flipped.write_text(PATCH.read_text(encoding="utf-8").replace("SEC07150", "SEC07151"),
                               encoding="utf-8")
            ok_c, det_c = token_check(PATCH)
            ok_f, det_f = token_check(flipped)
            if args.seed_only:
                print(f"{'PASS' if ok_c else 'FAIL'} canonical: {det_c}")
                verdict = "PASS" if not ok_f else "FAIL"
                print(f"{verdict} flipped-copy token check must FAIL: {det_f}")
                print("SEED-ONLY RESULT: " + ("FAIL (expected, flipped patch)" if not ok_f else "unexpected PASS"))
                return 0 if ok_f else 1
            check(ok_c, f"canonical token check: {det_c}")
            check(not ok_f, f"seed flipped SEC07150->SEC07151 FAILs token check: {det_f}")
        elif args.seed_only:
            print("FAIL seed: canonical patch missing")
            return 1

        # --- static patch asserts ---
        check(PATCH.is_file(), "patch exists: patches/moorea-amss-subsys.patch")
        if PATCH.is_file():
            sha = hashlib.sha256(PATCH.read_bytes()).hexdigest()
            check(sha == EXPECTED_SHA256, f"patch sha256 recovered blob: {sha}")
            _, targets, added = parse(PATCH)
            sec = [ln for ln in added if "SUBSYS_SEC07150" in ln]
            check(targets == [TARGET], f"INF count == 1 target {targets}")
            check(len(sec) == 2, f"added SEC07150 lines == 2 (got {len(sec)})")
            for ln in sec:
                check(bool(LINE_RE.match(ln)) and bool(SHAPE_RE.search(ln)),
                      f"shape ACPI\\VEN_QCOM&DEV_141E&SUBSYS_SEC07150: {ln.strip()}")
            check(len(added) == 2, f"no extra added lines (got {len(added)})")
        # a71 contribution (historical partial): 5 lines / 4 INFs; amss adds 2/1
        if A71_PATCH.is_file():
            _, t71, a71 = parse(A71_PATCH)
            s71 = [ln for ln in a71 if "SUBSYS_SEC07150" in ln]
            check(len(t71) == 4 and len(s71) == 5, f"a71 patch 4 INFs/5 SEC lines (got {len(t71)}/{len(s71)})")
        # live full-set manifest tokens, if present (not required post-cleanup)
        # SHAFIX3: live manifest refreshed by AUDINT (audio -> 12/19) then
        # MCFGINT (mcfg -> 13/20), superseding AMSSRECOVER-era historical
        # 10/17 (4-patch). Amss patches[] entry below retained in refresh.
        manifest = ROOT / "out/driver-manifest.json"
        if manifest.is_file():
            import json
            d = json.loads(manifest.read_text(encoding="utf-8"))
            summ = d.get("summary", {})
            check(summ.get("patched_inf_count") == 13 and summ.get("sec07150_subsys_lines") == 20,
                  f"live manifest 13 patched INFs/20 SEC lines (supersedes historical 10/17): {summ.get('patched_inf_count')}/{summ.get('sec07150_subsys_lines')}")
            amss = [p for p in d.get("patches", []) if p.get("file") == "patches/moorea-amss-subsys.patch"]
            check(len(amss) == 1 and amss[0].get("sha256") == EXPECTED_SHA256 and amss[0].get("targets") == [TARGET],
                  "manifest amss entry sha256+targets match recovered patch")
        else:
            print("SKIP live manifest check (out/driver-manifest.json absent)")
        # stage-drivers order + mandatory patch presence in PATCHES list
        sd = (ROOT / "scripts/stage-drivers.py").read_text(encoding="utf-8")
        block = sd[sd.find("PATCHES = ["):sd.find("]", sd.find("PATCHES = ["))]
        idx = [block.find(x) for x in ("moorea-a71-subsys.patch", "moorea-amss-subsys.patch", "moorea-pil-pgm.patch")]
        check(all(i >= 0 for i in idx) and idx == sorted(idx), f"stage-drivers order a71<amss<pil-pgm: {idx}")
        # merged8 AMSS device evidence
        dsl = ROOT / "acpi/merged8/a71-merged8.dsl"
        if dsl.is_file():
            t = dsl.read_text(encoding="utf-8", errors="replace")
            check('Name (PSUB, "SEC07150")' in t, "merged8 PSUB SEC07150")
            m = re.search(r"Device\s*\(\s*AMSS\s*\)\s*\{(.*?)\n\s*Device\s*\(\s*QWLN\s*\)", t, re.S)
            seg = m.group(1) if m else ""
            check('"QCOM141E"' in seg and r"Alias (\_SB.PSUB, _SUB)" in seg,
                  "merged8 AMSS _HID QCOM141E + Alias PSUB _SUB")
        # --- live BSP mode if available ---
        if not args.static_only:
            cands = [pathlib.Path(args.bsp)] if args.bsp else [
                ROOT / "tmp/phase-drivers2/moorea-pristine",
                ROOT / "tmp/phase-amssrecover/bsp-snapshot",
                ROOT / "tmp/phase-amssrecover/moorea"]
            for c in cands:
                bsp = c if c.is_absolute() else ROOT / c
                if (bsp / TARGET).is_file():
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
