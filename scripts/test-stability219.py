#!/usr/bin/env python3
"""STABILITY219 harness (stdlib only): upstream provenance + manifest
cross-check (pinned HEADs, a71 dts family counts, single-file git-show
fetches, local checker-fallback r07 byte-identity) + census/promoted-9 +
forward finals + exact-reverse pristine + per-step counts + parser fuzz.
Git use read-only single-file only (rev-parse/ls-tree/show HEAD:<path>).

Read-only inputs: patches/, /home/signalss/a71/uefi (scratch copies only in
tmp/phase-stability219/). Canonical basis imported live from
scripts/test-buglesslane10.py (lane6 verbatim PATCHES/FORWARD_SEQ/SOURCE_PINS/
POST_SHA, INF pristine None/absent).
(1) Census headline: count measured (baseline >=83; any boot-*.patch beyond
promoted-9 listed plainly as EXTRA-BOOT), per-file size+sha12 logged, orphans
(0 boundary-regex refs in scripts/test-*.py excl self) NONE asserted, dup
full-sha groups {} asserted. Promoted-9 LEVEL=census-token-only (plainly;
apply proofs in boot-lane harnesses, not repeated here).
(2) Forward canonical 21 in scratch --fuzz=0 (2s/step, stop-at-first-fail
recorded): expect 21/21 rc0, finals 11/11 == POST_SHA, tuple (sha256 of concat
sha12s in TARGET_RELS order [:12]) == 2cb3c6320bcf, MM 13947B 0fec3c1d..,
DSC 6006B c81bb8cb...
(3) EXACT reverse in same scratch tree: reversed canonical order, each
patch -R --fuzz=0 (2s/step): expect 21/21 rc0, .rej files NONE. Then INF
guard (lane8): log pre-guard INF pin, remove 0B empty-INF leftover iff
pristine SOURCE_PINS[INF] is None; pristine check expect 11/11 == SOURCE_PINS.
(4) Fuzz: stdlib random.Random(0xB219), 12 cases cycling truncate/byteflip/
line-delete/garbage on scratch patch copies, lane187 parser must never raise,
wall <=2s/case; baseline census count + finals tuple re-printed verbatim.
--seed flips first malformed fuzz case asserted parse-ok -> FAIL rc1. Wall
<=300s asserted. patches/ + sources re-hashed intact; scratch removed.
nice -n 10 patch.
"""
import collections
import hashlib
import importlib.util
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-stability219"
PATCHDIR = ROOT / "patches"
SCRIPTDIR = ROOT / "scripts"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
SELF_NAME = pathlib.Path(__file__).name
NCASES = 12
CASE_BUDGET_S = 2.0
MIN_COUNT = 83
EXPECTED_TUPLE = "2cb3c6320bcf"
EMPTY_PIN = (0, hashlib.sha256(b"").hexdigest())
EXPECTED_PROMOTED = {
    "boot-acpi-off.patch": (607, "0e3d1402f2d7"),
    "boot-xhci-off.patch": (610, "1be19e69bb5f"),
    "boot-cnthctl-off.patch": (646, "975c6c145d3f"),
    "boot-uiapp-off.patch": (514, "6b00219f45e7"),
    "boot-dsc-uiapp-off.patch": (380, "97aa08292231"),
    "boot-hakishim-restore.patch": (531, "ed417b6780d7"),
    "boot-boottimeout-restore.patch": (359, "7f602bea195d"),
    "boot-seclog-restore.patch": (507, "a2ee143c789e"),
    "boot-devbootmgr-restore.patch": (411, "d743de8da702"),
}
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def load_basis():
    spec = importlib.util.spec_from_file_location("lane10basis", LANE10_SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def pin_of(p):
    p = pathlib.Path(p)
    return (p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()) if p.is_file() else None


def fmt_pin(pin):
    return "ABSENT" if pin is None else f"size={pin[0]} sha={pin[1]}"


def parse_diff(data):
    """Lane187 lightweight unified-diff parser. Returns (errors, nhunks). Never raises."""
    errors = []
    try:
        lines = bytes(data).decode("utf-8", errors="replace").splitlines()
    except Exception as e:
        return [f"decode-error:{e}"], 0
    if not any(l.startswith("--- a/") for l in lines):
        errors.append("no-diff-headers:no --- a/ line")
    if not any(l.startswith("+++ b/") for l in lines):
        errors.append("no-diff-headers:no +++ b/ line")
    nhunks = 0
    i = 0
    while i < len(lines):
        m = HUNK_RE.match(lines[i])
        if not m:
            i += 1
            continue
        nhunks += 1
        oc = int(m.group(2) or 1)
        nc = int(m.group(4) or 1)
        hdr_line = i + 1
        i += 1
        o = n = 0
        bad = None
        while i < len(lines) and (o < oc or n < nc):
            l = lines[i]
            if l.startswith("\\"):
                i += 1
                continue
            if l.startswith("+"):
                n += 1
            elif l.startswith("-"):
                o += 1
            elif l.startswith(" ") or l == "":
                o += 1
                n += 1
            else:
                bad = f"bad-hunk-prefix@{i + 1}:{l[:40]!r}"
                break
            i += 1
        if bad:
            errors.append(bad)
        if o != oc or n != nc:
            errors.append(f"hunk-count-mismatch@line{hdr_line}:o={o}/{oc} n={n}/{nc}")
    return errors, nhunks


def run_patch(tree, patch_path, tag, timeout=2, reverse=False, label="APPLY"):
    cmd = ["nice", "-n", "10", "patch", "--batch"]
    if reverse:
        cmd.append("-R")
    cmd += ["--fuzz=0", "-p1", "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        rc, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        rc, out = "TIMEOUT", ""
        for part in (getattr(e, "stdout", None), getattr(e, "stderr", None)):
            if part:
                out += part.decode(errors="replace") if isinstance(part, bytes) else str(part)
    if rc != 0:
        print(f"{label} {tag} rc={rc} reverse={reverse} fuzz=0 timeout={timeout}s")
        for line in out.splitlines()[:10]:
            print(f"  | {line}")
    return rc, out


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("QUESTION pinned HEADs+manifests+a71-family counts match; local r07 DTS == a71-kernel HEAD r07 bytes; sm7150 overlay-r07 is 1200B stub?")
    if seed:
        print("SEED-ARMED expectation-flip: first malformed fuzz case asserted parse-ok -> FAIL expected")

    L = load_basis()
    PATCHES, SOURCE_PINS, POST_SHA = L.PATCHES, L.SOURCE_PINS, L.POST_SHA
    FORWARD_SEQ, TARGET_RELS = L.FORWARD_SEQ, L.TARGET_RELS
    patch_paths = {tag: PATCHDIR / PATCHES[tag][0] for tag in PATCHES}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"{tag}: replay patch pin mismatch {fname}")
        fails += L.scope(tag, PATCHDIR / fname, files, hunks)

    def stage(work):
        work.mkdir(parents=True, exist_ok=True)
        for rel in TARGET_RELS:
            src = L.src_path(rel)
            if src.is_file():
                dst = work / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)

    def finals_of(work):
        return {rel: pin_of(work / rel) for rel in TARGET_RELS}

    def tuple_id(finals):
        joined = "".join((finals[r][1][:12] if finals[r] else "ABSENT") for r in TARGET_RELS)
        return hashlib.sha256(joined.encode()).hexdigest()[:12]

    def pristine_check(work, label):
        """Lane8 INF guard: log pre-guard pin, remove 0B INF leftover iff pristine absent."""
        inf_path = work / L.INF_REL
        pre = pin_of(inf_path)
        removed = False
        if pre == EMPTY_PIN and SOURCE_PINS[L.INF_REL] is None:
            inf_path.unlink()
            removed = True
        fin = finals_of(work)
        same = sum(1 for r in TARGET_RELS if fin[r] == SOURCE_PINS[r])
        print(f"PRISTINE {label} preGuardINF={fmt_pin(pre)} removed0B={removed} "
              f"pristineSRC={fmt_pin(SOURCE_PINS[L.INF_REL])} same={same}/11")
        for rel in TARGET_RELS:
            ok = fin[rel] == SOURCE_PINS[rel]
            print(f"PRISTINE-FILE {label} {rel} {fmt_pin(fin[rel])} expectPristine={fmt_pin(SOURCE_PINS[rel])} {'MATCH' if ok else 'DIFF'}")
        return same, fin, pre

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    try:
        # --- Census/promoted headline (concise) ---
        patch_files = sorted(PATCHDIR.glob("*.patch"))
        print(f"CENSUS-COUNT {len(patch_files)} baselineMin={MIN_COUNT}")
        if len(patch_files) < MIN_COUNT:
            fails.append(f"patch count {len(patch_files)} < baseline {MIN_COUNT}")
        census = {}
        for f in patch_files:
            size, sha = pin_of(f)
            census[f.name] = (size, sha)
            print(f"CENSUS {f.name} size={size} sha12={sha[:12]}")
        extra_boot = sorted(n for n in census if n.startswith("boot-") and n not in EXPECTED_PROMOTED)
        print(f"EXTRA-BOOT-SINCE192BASELINE {[(n, census[n][0], census[n][1][:12]) for n in extra_boot]} count={len(extra_boot)} (plain concurrent promotions, not failures)")
        script_texts = {}
        for s in sorted(SCRIPTDIR.glob("test-*.py")):
            if s.name == SELF_NAME:
                continue
            script_texts[s.name] = s.read_text(errors="replace")
        orphans = []
        for name in census:
            rx = re.compile(re.escape(name) + r"(?![0-9A-Za-z._-])")
            occ = sum(len(rx.findall(t)) for t in script_texts.values())
            if occ == 0:
                orphans.append(name)
        print(f"ORPHAN-LIST {orphans} count={len(orphans)} scope=scripts/test-*.py excl-self {SELF_NAME} boundary-regex")
        if orphans:
            fails.append(f"orphan patch files unexpectedly present: {orphans}")
        groups = collections.defaultdict(list)
        for name, (_size, sha) in census.items():
            groups[sha].append(name)
        dup_groups = {h[:12]: sorted(g) for h, g in groups.items() if len(g) > 1}
        print(f"DUP-GROUPS {dup_groups} groupCount={len(dup_groups)} over={len(census)} files")
        if dup_groups:
            fails.append(f"duplicate-content sha groups unexpectedly present: {dup_groups}")
        print("PROMOTED-LEVEL census-token-only (apply proofs in boot-lane harnesses, not here)")
        promoted_rows = []
        for name, (exp_size, exp_sha12) in EXPECTED_PROMOTED.items():
            got = census.get(name)
            ok = got is not None and got[0] == exp_size and got[1][:12] == exp_sha12
            print(f"PROMOTED {name} size={got[0] if got else None} sha12={got[1][:12] if got else None} expect=({exp_size},{exp_sha12}) {'MATCH' if ok else 'DRIFT'} level=census-token-only")
            promoted_rows.append(ok)
            if not ok:
                fails.append(f"promoted {name} token drift got={got} expect=({exp_size},{exp_sha12})")
        print(f"PROMOTED-SUMMARY match={sum(promoted_rows)}/9 level=census-token-only")
        # --- Upstream provenance: pinned HEADs + manifests + dts family ---
        SRCDIFF = ROOT / "tmp/srcdiff"
        MANIFESTS = ROOT / "tmp/srcdiff-manifests"
        EXP_HEADS = {"a71-kernel": "1ba7a90fd164cd9e1137d72e63949178e73afc51",
                     "sm7150-kernel": "94f64a6ccc5c93030fe4977e74deb3618cde6506",
                     "a71-common": "79a66bc396ea4dbadaaf31030690933378714910",
                     "a71-device": "db7cbe04a9886113b375b5fb39098d5472003304"}
        def git_out(args, timeout=120):
            r = subprocess.run(["nice", "-n", "10"] + args, capture_output=True, timeout=timeout)
            return r.returncode, r.stdout
        for repo, exp_sha in EXP_HEADS.items():
            rc_g, out_g = git_out(["git", "-C", str(SRCDIFF / repo), "rev-parse", "HEAD"], timeout=30)
            got_sha = out_g.decode("utf-8", "replace").strip()
            print(f"UPSTREAM-HEAD {repo} rc={rc_g} sha={got_sha} expect={exp_sha} match={got_sha == exp_sha}")
            if rc_g != 0 or got_sha != exp_sha:
                fails.append(f"upstream HEAD drift {repo} got={got_sha!r} expect={exp_sha}")
        EXP_OVERLAYS = [f"arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r0{i}.dts" for i in range(8)]
        EXP_MAN = {"a71-kernel": (72881, "1fc6d32fbb55", 8, {"arch/arm64/boot/dts/samsung": 8}),
                   "sm7150-kernel": (75589, "e65f67a1cd0b", 47, {"arch/arm64/boot/dts/samsung": 8,
                    "arch/arm64/boot/dts/samsung/a71": 16, "arch/arm64/boot/dts/samsung/common": 5,
                    "arch/arm64/boot/dts/samsung/drivers": 18})}
        for mname, (exp_n, exp_sha12, exp_a71, exp_dirs) in EXP_MAN.items():
            mpath = MANIFESTS / f"{mname}.files.txt"
            mbytes = mpath.read_bytes()
            mlines = mbytes.decode("utf-8", "replace").splitlines()
            a71_lines = [l for l in mlines if "sm7150-sec-a71" in l]
            dirs = {}
            for l in a71_lines:
                dirs["/".join(l.split("/")[:-1])] = dirs.get("/".join(l.split("/")[:-1]), 0) + 1
            msha12 = hashlib.sha256(mbytes).hexdigest()[:12]
            print(f"MANIFEST {mname} lines={len(mlines)} uniq={len(set(mlines))} sha12={msha12} a71mentions={len(a71_lines)} dirs={dirs}")
            if not (len(mlines) == exp_n and len(set(mlines)) == exp_n and msha12 == exp_sha12
                    and len(a71_lines) == exp_a71 and dirs == exp_dirs):
                fails.append(f"manifest drift {mname} n={len(mlines)} sha12={msha12} a71={len(a71_lines)} dirs={dirs}")
            if mname == "a71-kernel" and sorted(a71_lines) != sorted(EXP_OVERLAYS):
                fails.append(f"a71-kernel overlay list drift {sorted(a71_lines)}")
        overlay_rel = "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"
        fetched = {}
        for repo in ("a71-kernel", "sm7150-kernel"):
            rc_g, out_g = git_out(["git", "-C", str(SRCDIFF / repo), "show", f"HEAD:{overlay_rel}"])
            fetched[repo] = out_g
            print(f"UPSTREAM-FETCH {repo} overlay-r07 rc={rc_g} bytes={len(out_g)} sha12={hashlib.sha256(out_g).hexdigest()[:12]}")
            if rc_g != 0:
                fails.append(f"upstream fetch failed {repo} rc={rc_g}")
        local_r07 = pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
        local_bytes = local_r07.read_bytes() if local_r07.is_file() else b""
        a71_r07 = fetched["a71-kernel"]
        head_lines = [l.strip() for l in a71_r07.decode("utf-8", "replace").splitlines()
                      if "model =" in l or "qcom,board-id" in l or "compatible =" in l][:3]
        print(f"UPSTREAM-R07 head={head_lines}")
        sm_stub_first = fetched["sm7150-kernel"].decode("utf-8", "replace").splitlines()[:1]
        print(f"UPSTREAM-SM7150-R07 firstline={sm_stub_first} bytes={len(fetched['sm7150-kernel'])}")
        local_eq = local_bytes == a71_r07 and len(local_bytes) == 454763
        print(f"UPSTREAM-LOCAL-EQ local={local_r07} exists={local_r07.is_file()} bytes={len(local_bytes)} sha12={hashlib.sha256(local_bytes).hexdigest()[:12]} eqA71Kernel={local_eq}")
        exp_models = ['model = "Samsung A71 PROJECT Rev0.7 (board-id,07)";',
                      'compatible = "qcom,sdmmagpie-idp", "qcom,sdmmagpie", "qcom,idp";',
                      "qcom,board-id = <0x22 0x7>;"]
        if not local_eq or head_lines != exp_models:
            fails.append(f"upstream r07 identity drift local_eq={local_eq} head={head_lines}")
        if not (len(fetched["sm7150-kernel"]) == 1200 and len(a71_r07) == 454763):
            fails.append(f"overlay-r07 size drift sm={len(fetched['sm7150-kernel'])} a71={len(a71_r07)} expect 1200/454763")
        print(f"UPSTREAM-SUMMARY heads=4/4 manifests=2/2 a71mentions=8+47 localR07eqA71={local_eq} sm7150R07bytes={len(fetched['sm7150-kernel'])}")

        # --- Forward canonical 21 with all-11 lifecycle tracking ---
        # Exploratory map (lane213): rel -> [(step, size, sha12), ...] at each change.
        LIFE = {
            "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": [(3, 4679, "9527b970e24b"), (15, 4813, "aa1c1842ffc8")],
            "Platforms/Samsung/a71Pkg/Include/DXE.inc": [(3, 5231, "5c67ea65ea13"), (14, 6035, "600633de8e6f"), (15, 6169, "d8595cc10651")],
            L.MM_REL: [(5, 9677, "e79943e1fbca"), (6, 10044, "dd806d73f254"), (7, 10822, "a8081afe77f3"),
                       (8, 12803, "7bfbeebac39c"), (10, 13176, "c64c0e858be8"), (11, 13521, "9854437d23ee"),
                       (12, 13937, "8e35e293d3a5"), (18, 13947, "21618f94ce9a"), (19, 13947, "0fec3c1dddaa")],
            L.DSC_REL: [(1, 5556, "5cd3379817f6"), (2, 5415, "40e25882b5eb"), (9, 6006, "c81bb8cb17b0")],
            "Platforms/Samsung/a71Pkg/a71.fdf": [(1, 4580, "ded3248ad1be")],
            L.INF_REL: [(1, 508, "155c806cea97"), (4, 464, "ca6a0f430be9")],
            "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S": [(13, 701, "2caf2056c6df")],
            "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c": [(19, 5110, "6a225a3feb4c")],
            "Silicon/Silicium/SiliciumPkg/Sec/Sec.c": [(16, 5240, "2b15afe78dce"), (17, 5364, "a102d12e9eac"), (20, 5469, "6c33400b7cc7")],
            "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": [(14, 20302, "b1528cda1623")],
            "acpi/merged9/a71-merged9.dsl": [(21, 162122, "92f0bd22941d")],
        }
        if sorted(LIFE) != sorted(TARGET_RELS):
            fails.append(f"LIFE keys {sorted(LIFE)} != TARGET_RELS {sorted(TARGET_RELS)}")
        work = SCRATCH / "canon/work"
        stage(work)
        staged = finals_of(work)
        staged_same = sum(1 for r in TARGET_RELS if staged[r] == SOURCE_PINS[r])
        print(f"STAGED-PRISTINE same={staged_same}/11")
        prev = dict(staged)
        changes = {r: [] for r in TARGET_RELS}
        fwd_rcs = []
        ff = None
        for sno, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(work, patch_paths[tag], f"canon/s{sno}/{tag}", timeout=2)
            fwd_rcs.append(rc)
            cur = finals_of(work)
            ch = [r for r in TARGET_RELS if cur[r] != prev[r]]
            for r in ch:
                pin = cur[r]
                changes[r].append((sno, pin[0] if pin else None, pin[1][:12] if pin else None))
            print(f"FWD step={sno} tag={tag} patch={PATCHES[tag][0]} rc={rc} changedFiles={ch}")
            prev = cur
            if rc != 0:
                ff = (sno, tag, rc, out[:200])
                break
        fin = prev if ff is None else {}
        tid = tuple_id(fin) if ff is None else None
        match = sum(1 for r in TARGET_RELS if fin.get(r) == POST_SHA[r]) if ff is None else 0
        print(f"FWD-RCS {fwd_rcs} ff={ff}")
        print(f"FWD-FINAL-MATCH {match}/11 tuple={tid} expectTuple={EXPECTED_TUPLE}")
        if ff is None:
            for r in TARGET_RELS:
                exp = LIFE[r]
                got = changes[r]
                ok = got == exp
                print(f"LIFE-FILE {r} changes={got} expect={exp} {'MATCH' if ok else 'DRIFT'} finalEq={fin[r] == POST_SHA[r]}")
                if not ok:
                    fails.append(f"lifecycle drift {r} got={got} expect={exp}")
            # Per-step counts: measured (changes) vs derived from LIFE map
            exp_counts = [sum(1 for r in TARGET_RELS if any(s == sno for s, _s, _h in LIFE[r])) for sno in range(1, 22)]
            got_counts = [sum(1 for r in TARGET_RELS if any(s == sno for s, _s, _h in changes[r])) for sno in range(1, 22)]
            multi = [i + 1 for i, c in enumerate(got_counts) if c > 1]
            for sno, gc, ec in zip(range(1, 22), got_counts, exp_counts):
                files = [r for r in TARGET_RELS if any(s == sno for s, _s, _h in changes[r])]
                print(f"STEPCOUNT step={sno} count={gc} expect={ec} files={files}")
            print(f"STEPCOUNT-SUMMARY counts={got_counts} expect={exp_counts} sum={sum(got_counts)} multiSteps={multi}")
            if got_counts != exp_counts or exp_counts != [3,1,2,1,1,1,1,1,1,1,1,1,1,2,2,1,1,1,2,1,1] or sum(got_counts) != 27 or multi != [1, 3, 14, 15, 19]:
                fails.append(f"per-step count drift got={got_counts} exp={exp_counts} sum={sum(got_counts)} multi={multi}")
        if ff is not None or fwd_rcs != [0] * 21 or match != 11 or tid != EXPECTED_TUPLE:
            fails.append(f"forward replay drift ff={ff} rcs={fwd_rcs} match={match}/11 tuple={tid}")
        baseline_finals = fin if ff is None else {}
        baseline_tuple = tid

        # --- Exact reverse in same tree ---
        rev_rcs = []
        rff = None
        rev_seq = list(reversed(FORWARD_SEQ))
        print(f"REV-SEQUENCE {' '.join(rev_seq)}")
        if ff is None:
            for ridx, tag in enumerate(rev_seq, 1):
                rc, out = run_patch(work, patch_paths[tag], f"rev/r{ridx}/{tag}", timeout=2, reverse=True, label="REVERSE")
                rev_rcs.append(rc)
                print(f"REV step={ridx} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
                if rc != 0:
                    rff = (ridx, tag, rc, out[:200])
                    break
        print(f"REV-RCS {rev_rcs} rff={rff}")
        rej = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej")) if work.exists() else []
        print(f"REV-REJ {rej} count={len(rej)}")
        pristine_same = None
        if ff is None and rff is None:
            pristine_same, _pfin, _pre = pristine_check(work, "exactRev")
        print(f"REV-SUMMARY revRcsAll0={rev_rcs == [0] * 21} pristineSame={pristine_same}/11 rejCount={len(rej)}")
        if ff is None and (rff is not None or rev_rcs != [0] * 21 or pristine_same != 11 or rej):
            fails.append(f"exact-reverse drift rff={rff} revRcs={rev_rcs} pristine={pristine_same}/11 rej={rej}")
        shutil.rmtree(SCRATCH / "canon", ignore_errors=True)

        # --- Fuzz Random(0xB219) ---
        print("FUZZ-BASELINE-CENSUS-VERBATIM (name size sha12):")
        for name in sorted(census):
            print(f"FUZZ-BASELINE {name} size={census[name][0]} sha12={census[name][1][:12]}")
        print(f"FUZZ-BASELINE-COUNT {len(census)} fwdFinalsTuple={baseline_tuple} revPristineSame={pristine_same}/11")
        rng = random.Random(0xB219)
        classes = ["truncate", "byteflip", "line-delete", "garbage"]
        names_sorted = sorted(census)
        fuzz_rows = []
        for ci in range(NCASES):
            caseid = f"case{ci:02d}"
            cls = classes[ci % 4]
            src_name = rng.choice(names_sorted)
            data = bytearray((PATCHDIR / src_name).read_bytes())
            detail = ""
            if cls == "truncate" and data:
                cut = rng.randrange(0, len(data))
                detail = f"cut@{cut}/{len(data)}"
                data = data[:cut]
            elif cls == "byteflip" and data:
                flips = []
                for _ in range(rng.randrange(1, 5)):
                    pos = rng.randrange(len(data))
                    data[pos] ^= 0xFF
                    flips.append(pos)
                detail = f"xorFF@{flips}"
            elif cls == "line-delete":
                lines_b = bytes(data).splitlines(keepends=True)
                if lines_b:
                    a = rng.randrange(len(lines_b))
                    b = rng.randrange(a, len(lines_b))
                    detail = f"delLines[{a}:{b}]of{len(lines_b)}"
                    lines_b = lines_b[:a] + lines_b[b + 1:]
                    data = bytearray(b"".join(lines_b))
                else:
                    detail = "empty-orig"
            else:
                data += b"\n@@ -999,999 +999,999 @@\n+garbage-mutation\n"
                detail = "append bad @@ -999,999 +999,999 @@ hunk"
            cdir = SCRATCH / caseid
            cdir.mkdir(parents=True, exist_ok=True)
            mut_path = cdir / src_name
            mut_path.write_bytes(bytes(data))
            mut_pin = pin_of(mut_path)
            case_t0 = time.time()
            crashed = None
            try:
                errors, nhunks = parse_diff(bytes(data))
            except Exception as e:
                crashed = f"{type(e).__name__}:{e}"
                errors, nhunks = [f"crashed:{crashed}"], 0
            wall = time.time() - case_t0
            kind = "crashed" if crashed else ("parse-ok" if not errors else "parse-malformed")
            print(f"FUZZ-CASE {caseid} class={cls} src={src_name} detail={detail} "
                  f"origSize={census[src_name][0]} origSha12={census[src_name][1][:12]} "
                  f"mutSize={mut_pin[0]} mutSha12={mut_pin[1][:12]} wall={wall:.4f}s cap={CASE_BUDGET_S}s "
                  f"kind={kind} hunks={nhunks} errors={errors[:3]}")
            if crashed:
                fails.append(f"{caseid}: parser crashed {crashed}")
            if wall > CASE_BUDGET_S:
                fails.append(f"{caseid}: wall {wall:.3f}s > {CASE_BUDGET_S}s/case")
            fuzz_rows.append((caseid, cls, src_name, kind, errors[0] if errors else None))
            classifications.append((caseid, cls, src_name, kind, errors))
            shutil.rmtree(cdir, ignore_errors=True)
        cnt = collections.Counter(k for _c, _cl, _s, k, _e in fuzz_rows)
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB219 classify={dict(cnt)} "
              f"rows={[(c, cl, s, k) for c, cl, s, k, _e in fuzz_rows]}")
        if seed:
            mal_cases = [r for r in fuzz_rows if r[3] == "parse-malformed"]
            if mal_cases:
                c0, _cl0, _s0, _k0, e0 = mal_cases[0]
                fails.append(f"SEED expectation-flip: asserted {c0} malformed ({e0}) parse-ok (actual malformed)")
                print(f"SEED-FLIP asserted {c0} parse-malformed == parse-ok -> FAIL required")
            else:
                fails.append(f"SEED expectation-flip: asserted census count==wrong-token (actual {len(census)})")
                print("SEED-FLIP fallback -> FAIL required")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    L.sources_intact(fails, "post-cleanup")
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    print("checks: census>=83 + promoted9 census-token-only MATCH; orphans NONE; dups NONE; "
          "forward 21/21 fuzz0 tuple2cb3c6320bcf finals11; exact-reverse 21/21 -R fuzz0 rejNONE "
          "pristine11/11 SOURCE_PINS with lane8 INF 0B guard logged; fuzz12 Random(0xB219) "
          "parser-no-crash <=2s/case census+finals-verbatim; seed-flip; sources+patches rehash; scratch clean; wall<=300s")
    print(f"ELAPSED-S {elapsed:.1f}")
    if fails:
        for f in fails:
            print(f"FAIL: {f}")
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
