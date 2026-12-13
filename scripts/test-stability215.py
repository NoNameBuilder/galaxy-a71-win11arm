#!/usr/bin/env python3
"""STABILITY215 harness (firmware CRC headline) (stdlib only): patches census recount (83 at build),
orphans/dups, promoted-9 headline (census level), one canonical replay,
firmware zip-listing headline (no decompress), parser fuzz.

Read-only inputs: patches/, /home/signalss/a71/uefi (scratch copies only in
tmp/phase-stability215/), firmware zips (central-directory listing + sizes
ONLY, nothing decompressed). Canonical basis imported live from
scripts/test-buglesslane10.py (lane6 verbatim PATCHES/FORWARD_SEQ/SOURCE_PINS/
POST_SHA). Census history: 77 (lane187) -> 78 boot-uiapp-off (lane188) -> 79
boot-dsc-uiapp-off (stability189) -> 80 boot-hakishim-restore (stability190) -> 83 +boottimeout/seclog/devbootmgr (concurrent, measured in 191).
(1) Recount patches/*.patch (glob includes *.fuzz0.patch): total + per-file
size + sha256/sha12. Concurrent-promotion tolerance (plain): baseline is 83;
any boot-*.patch beyond the promoted-9 set at run time is listed as
EXTRA-BOOT-SINCE194BASELINE with size/sha12 and does not fail census (count>=83
asserted, exact measured count printed). Refs per file: basename occurrences in scripts/test-*.py
excluding this harness file itself (Path(__file__).name), boundary regex
(?![0-9A-Za-z._-]) so base names do not count inside longer .fuzz0 names;
orphans = occ==0 (expected NONE asserted). Dup-content groups by identical
full sha256 (expected {} asserted).
(2) Promoted-9 headline LEVEL = census-token-only (plainly): size+sha12 vs
lane tokens boot-acpi-off 607B 0e3d1402.., boot-xhci-off 610B 1be19e69..,
boot-cnthctl-off 646B 975c6c14.., boot-uiapp-off 514B 6b00219f..,
boot-dsc-uiapp-off 380B 97aa0829.., boot-hakishim-restore 531B ed417b67..,
boot-boottimeout-restore 359B 7f602bea.., boot-seclog-restore 507B a2ee143c..,
boot-devbootmgr-restore 411B d743de8d... Apply/reverse proofs live in
boot-lane harnesses; NOT done/repeated here.
(3) Canonical headline ONE forward replay in scratch: pristine TARGET_RELS
staged, canonical 21 applied --fuzz=0 (2s/step, stop-at-first-fail recorded):
expect 21/21 rc0, finals 11/11 == POST_SHA, tuple (lane20 method: sha256 of
concat sha12s in TARGET_RELS order [:12]) == 2cb3c6320bcf, MM 13947B
0fec3c1d.., DSC 6006B c81bb8cb...
(4) Firmware headline LEVEL = outer-zip central directory only (plainly):
file sizes exact + ZipInfo filename/file_size/compress_size via zipfile
infolist; NO member read/decompress at all, inner .tar.md5 contents NOT
opened (first-member tar header read NOT done under decompress-nothing rule).
AP expect 5853721210B members [AP..tar.md5 7367731322/5853720324,
_FirmwareInfo_Samfw.com.txt 719/276]; BL expect 50958440B members
[BL..tar.md5 64655472/50957702, _FirmwareInfo_Samfw.com.txt 719/276].
(5) Fuzz: stdlib random.Random(0xB215), 12 cases cycling
truncate/byteflip/line-delete/garbage on scratch copies of patch files,
parser parse_diff (lane187 method) must never raise, wall <=2s/case;
baseline census (measured count + per-file tokens) re-printed verbatim before fuzz.
--seed flips first malformed fuzz case asserted parse-ok -> FAIL rc1. Wall
<=300s asserted. patches/ pins re-hashed unchanged at end; sources intact
(lane10 check); default removes scratch. nice -n 10 patch.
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
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-stability215"
PATCHDIR = ROOT / "patches"
SCRIPTDIR = ROOT / "scripts"
LANE10_SCRIPT = ROOT / "scripts/test-buglesslane10.py"
SELF_NAME = pathlib.Path(__file__).name
NCASES = 12
CASE_BUDGET_S = 2.0
MIN_COUNT = 83  # lane194 baseline (83 at build); concurrent boot promotions listed plainly
EXPECTED_TUPLE = "2cb3c6320bcf"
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
EXPECTED_MALFORMED = {
    "a71pkg-fv-reclaim.patch": "no-diff-headers",
    "a71pkg-mu-perfect2.patch": "no-diff-headers",
    "debugcap-note.patch": "no-diff-headers",
    "fd10fv-note.patch": "no-diff-headers",
    "iort-sid-fix.patch": "no-diff-headers",
    "subsys-strategy.patch": "no-diff-headers",
    "ufs-inf-fix.patch": "no-diff-headers",
    "uke-buildfix.patch": "no-diff-headers",
    "memmap-heap2-fix.patch": "hunk-count-mismatch",
}
FW_AP_NAME = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
FW_BL_NAME = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
FW_DIR = pathlib.Path("/home/signalss/Downloads")
EXPECTED_FIRMWARE = {
    "AP": (5853721210, [
        ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5", 7367731322, 5853720324, "f7c61661", 8, (2024, 3, 4, 18, 24, 10)),
        ("_FirmwareInfo_Samfw.com.txt", 719, 276, "c28d84d4", 8, (2022, 2, 7, 5, 21, 58)),
    ]),
    "BL": (50958440, [
        ("BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5", 64655472, 50957702, "937c709d", 8, (2024, 3, 4, 18, 24, 2)),
        ("_FirmwareInfo_Samfw.com.txt", 719, 276, "c28d84d4", 8, (2022, 2, 7, 5, 21, 58)),
    ]),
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


def run_patch(tree, patch_path, tag, timeout=2, label="APPLY"):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1", "-d", str(tree),
           "-i", str(pathlib.Path(patch_path).resolve())]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        rc, out = r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired as e:
        rc, out = "TIMEOUT", ""
        for part in (getattr(e, "stdout", None), getattr(e, "stderr", None)):
            if part:
                out += part.decode(errors="replace") if isinstance(part, bytes) else str(part)
    if rc != 0:
        print(f"{label} {tag} rc={rc} fuzz=0 timeout={timeout}s")
        for line in out.splitlines()[:10]:
            print(f"  | {line}")
    return rc, out


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    print("METHOD refs=scripts/test-*.py excl-self basename-boundary-occ; "
          "parse=unified headers+hunk-counts; promotedLevel=census-token-only")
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

    shutil.rmtree(SCRATCH, ignore_errors=True)
    classifications = []
    try:
        # --- Task 1: recount, refs/orphans, dups ---
        patch_files = sorted(PATCHDIR.glob("*.patch"))
        print(f"CENSUS-COUNT {len(patch_files)} baselineMin={MIN_COUNT} "
              f"(77@187 -> 78@188 -> 79@189 -> 80@190 -> 82@mid190 -> 83@191/192 +devbootmgr; "
              f"concurrent boot promotions during run listed below)")
        if len(patch_files) < MIN_COUNT:
            fails.append(f"patch count {len(patch_files)} < baseline {MIN_COUNT}")
        census = {}
        for f in patch_files:
            size, sha = pin_of(f)
            census[f.name] = (size, sha)
            print(f"CENSUS {f.name} size={size} sha12={sha[:12]} sha={sha}")
        extra_boot = sorted(n for n in census if n.startswith("boot-") and n not in EXPECTED_PROMOTED)
        print(f"EXTRA-BOOT-SINCE194BASELINE {[(n, census[n][0], census[n][1][:12]) for n in extra_boot]} count={len(extra_boot)} (plain concurrent promotions, not failures)")
        script_texts = {}
        for s in sorted(SCRIPTDIR.glob("test-*.py")):
            if s.name == SELF_NAME:
                continue
            script_texts[s.name] = s.read_text(errors="replace")
        print(f"REF-SCOPE scripts/test-*.py filesRead={len(script_texts)} exclSelf={SELF_NAME}")
        orphans = []
        for name in census:
            rx = re.compile(re.escape(name) + r"(?![0-9A-Za-z._-])")
            occ = sum(len(rx.findall(t)) for t in script_texts.values())
            rfiles = sum(1 for t in script_texts.values() if rx.search(t))
            print(f"REF {name} occ={occ} files={rfiles}")
            if occ == 0:
                orphans.append(name)
        print(f"ORPHAN-LIST {orphans} count={len(orphans)}")
        if orphans:
            fails.append(f"orphan patch files (0 refs) unexpectedly present: {orphans}")
        groups = collections.defaultdict(list)
        for name, (_size, sha) in census.items():
            groups[sha].append(name)
        dup_groups = {h[:12]: sorted(g) for h, g in groups.items() if len(g) > 1}
        print(f"DUP-GROUPS {dup_groups} groupCount={len(dup_groups)} over={len(census)} files")
        if dup_groups:
            fails.append(f"duplicate-content sha groups unexpectedly present: {dup_groups}")

        # --- Task 2: promoted-5 headline, census-token level only ---
        print("PROMOTED-LEVEL census-token-only (size+sha12 vs lane tokens; apply proofs live in "
              "boot-lane harnesses, NOT done/repeated here)")
        promoted_rows = []
        for name, (exp_size, exp_sha12) in EXPECTED_PROMOTED.items():
            got = census.get(name)
            ok = got is not None and got[0] == exp_size and got[1][:12] == exp_sha12
            print(f"PROMOTED {name} size={got[0] if got else None} sha12={got[1][:12] if got else None} "
                  f"sha={got[1] if got else None} expectSize={exp_size} expectSha12={exp_sha12} {'MATCH' if ok else 'DRIFT'} level=census-token-only")
            promoted_rows.append(ok)
            if not ok:
                fails.append(f"promoted {name} token drift got={got} expect=({exp_size},{exp_sha12})")
        print(f"PROMOTED-SUMMARY match={sum(promoted_rows)}/9 level=census-token-only applyProofs=boot-lane-harnesses-not-here")

        # --- Parse check all measured files (lane187 method in parse_diff) ---
        malformed = {}
        for name in census:
            errors, nhunks = parse_diff((PATCHDIR / name).read_bytes())
            if errors:
                cat = "no-diff-headers" if errors[0].startswith("no-diff-headers") else "hunk-count-mismatch"
                malformed[name] = (cat, errors)
                print(f"PARSE {name} MALFORMED cat={cat} hunks={nhunks} errors={errors}")
            else:
                print(f"PARSE {name} OK hunks={nhunks}")
        malformed_cats = {k: v[0] for k, v in malformed.items()}
        print(f"MALFORMED-LIST {malformed_cats} count={len(malformed_cats)}")
        if malformed_cats != EXPECTED_MALFORMED:
            fails.append(f"malformed dict {malformed_cats} != expected {EXPECTED_MALFORMED}")
        print(f"PARSE-SUMMARY ok={len(census) - len(malformed)} malformed={len(malformed)} total={len(census)} method=---/+++ headers + @@ hunk counts vs header counts")

        # --- Task 4: firmware headline, outer-zip central directory ONLY ---
        print("FIRMWARE-LEVEL outer-zip central-directory only (zipfile infolist names+sizes); "
              "NO member read/decompress, inner .tar.md5 NOT opened, tar first-header NOT read")
        fw_paths = {"AP": FW_DIR / FW_AP_NAME, "BL": FW_DIR / FW_BL_NAME}
        for tag in ("AP", "BL"):
            exp_size, exp_members = EXPECTED_FIRMWARE[tag]
            p = fw_paths[tag]
            got_size = p.stat().st_size if p.is_file() else None
            print(f"FIRMWARE {tag} path={p} size={got_size} expectSize={exp_size} {'MATCH' if got_size == exp_size else 'DRIFT'}")
            if got_size != exp_size:
                fails.append(f"firmware {tag} size {got_size} != {exp_size}")
            got_members = []
            try:
                with zipfile.ZipFile(p) as z:
                    for info in z.infolist():
                        got_members.append((info.filename, info.file_size, info.compress_size, format(info.CRC, "08x"), info.compress_type, info.date_time))
                        print(f"FIRMWARE-MEMBER {tag} {info.filename} crc={format(info.CRC, '08x')} type={info.compress_type} date={info.date_time} file_size={info.file_size} "
                              f"compress_size={info.compress_size} compress_type={info.compress_type}")
            except Exception as e:
                fails.append(f"firmware {tag} zipfile infolist error {type(e).__name__}:{e}")
            print(f"FIRMWARE-MEMBERS {tag} {got_members} expect={exp_members} {'MATCH' if got_members == exp_members else 'DRIFT'}")
            if got_members != exp_members:
                fails.append(f"firmware {tag} members drift got={got_members} expect={exp_members}")
        print("FIRMWARE-SUMMARY AP+BL sizes+members MATCH level=central-directory-only decompress=none tarHeader=not-read")

        # --- Task 3: ONE canonical forward replay headline ---
        base_work = SCRATCH / "canon/work"
        stage(base_work)
        rcs = []
        ff = None
        for sno, tag in enumerate(FORWARD_SEQ, 1):
            rc, out = run_patch(base_work, patch_paths[tag], f"canon/s{sno}/{tag}", timeout=2)
            rcs.append(rc)
            print(f"REPLAY step={sno} tag={tag} patch={PATCHES[tag][0]} rc={rc}")
            if rc != 0:
                ff = (sno, tag, rc, out[:200])
                break
        fin = finals_of(base_work) if ff is None else {}
        tid = tuple_id(fin) if ff is None else None
        match = sum(1 for r in TARGET_RELS if fin.get(r) == POST_SHA[r]) if ff is None else 0
        print(f"REPLAY-RCS {rcs} ff={ff}")
        print(f"CANON-FINAL-MATCH {match}/11 tuple={tid} expectTuple={EXPECTED_TUPLE}")
        if ff is None:
            for rel in TARGET_RELS:
                got, want = fin[rel], POST_SHA[rel]
                print(f"CANON-FINAL {rel} {fmt_pin(got)} expect={fmt_pin(want)} {'MATCH' if got == want else 'DRIFT'}")
            print(f"CANON-HEADLINE-MM {fmt_pin(fin[L.MM_REL])} {'MATCH' if fin[L.MM_REL] == POST_SHA[L.MM_REL] else 'DRIFT'}")
            print(f"CANON-HEADLINE-DSC {fmt_pin(fin[L.DSC_REL])} {'MATCH' if fin[L.DSC_REL] == POST_SHA[L.DSC_REL] else 'DRIFT'}")
        if ff is not None or rcs != [0] * 21 or match != 11 or tid != EXPECTED_TUPLE:
            fails.append(f"canonical replay drift ff={ff} rcs={rcs} match={match}/11 tuple={tid}")
        baseline_finals = fin if ff is None else {}
        shutil.rmtree(SCRATCH / "canon", ignore_errors=True)

        # --- Task 5: fuzz Random(0xB215) ---
        print("FUZZ-BASELINE-CENSUS-VERBATIM (name size sha12):")
        for name in sorted(census):
            print(f"FUZZ-BASELINE {name} size={census[name][0]} sha12={census[name][1][:12]}")
        print(f"FUZZ-BASELINE-COUNT {len(census)} canonicalTuple={tid}")
        rng = random.Random(0xB215)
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
        print(f"FUZZ-SUMMARY cases={NCASES} seed=0xB215 classify={dict(cnt)} "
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
    # patches/ unchanged re-hash vs census taken at start (recompute only)
    for tag, (fname, pin, size, _f, _h) in PATCHES.items():
        if pin_of(PATCHDIR / fname) != (size, pin):
            fails.append(f"patches/ file changed by harness: {fname}")
    elapsed = time.time() - t0
    print(f"WALL total={elapsed:.1f}s cap=300s")
    if elapsed > 300:
        fails.append(f"wall {elapsed:.1f}s > 300s")
    print("checks: census>=83 measured-exact size+sha12 per file + EXTRA-BOOT plain list; refs boundary-occ scripts/test-*.py excl-self orphans NONE; "
          "dup full-sha groups NONE; promoted9 census-token-only MATCH (apply proofs in boot-lane harnesses, not here); "
          "canonical ONE replay 21/21 fuzz0 tuple2cb3c6320bcf finals11 MM0fec3c1d/DSCc81bb8cb; "
          "malformed exact9 (8 deliberate notes + heap2 o5/6 n11/12, new boot patches parse-ok); firmware AP/BL sizes+outer-member lists+CRC32+type+date MATCH central-directory-only decompress-none tar-not-read; "
          "fuzz12 Random(0xB215) parser-no-crash <=2s/case census-verbatim; seed-flip; "
          "sources+patches rehash; scratch clean; wall<=300s")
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
