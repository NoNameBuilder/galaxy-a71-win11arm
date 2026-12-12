#!/usr/bin/env python3
"""DRIVERS3 harness: provenance of 16 INF-referenced-but-missing binaries + tas/touch/UFS INF content ID.
Stdlib only, read-only vendor+project trees. Reuses drivers2 basis (770/110, BIN_RE, INF decode).
--seed flips verdict in scratch copy -> FAIL rc1. Scratch tmp/phase-drivers3/ self-cleaned + verified absent.
No audit doc (policy); evidence on stdout -> logs/phase-drivers3-*.log (gitignored)."""
import os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers3"
VDRV_REL = "vendor/drivers"
VDRV = ROOT / VDRV_REL
VERDICT = "DRIVERS3-MISSING16-ELSEWHERE0-TAS5FP-TOUCH1-UFSINF0"
EXP_TOTAL, EXP_PRIOR = 770, 770
EXP_INF_TOTAL, EXP_INF_BOM, EXP_TXT_TOTAL = 110, 110, 29
BIN_RE = r"[A-Za-z0-9][A-Za-z0-9._\-]*\.(?:sys|dll|cat|bin|mbn|dat)\b"  # same basis as drivers2, re.I
EXP_BIN_DISTINCT, EXP_BIN_PRESENT, EXP_BIN_MISSING = 273, 257, 16
EXP_MISSING16 = ['apttestapp.mbn','dxhdcp2.mbn','mcfg_hw.mbn','mcfg_sw.mbn','netevent.dll','pr_3_wp.mbn','qcauddev7150_ext.cat','qcauddevti7150.sys','qcaudminiportcls_extension7150.cat','qcaudminiportti7150.sys','qcdiaglogging7150.dll','qcdx12arm32um7150.dll','qcsensor1um7150.dll','voicewakeup_v2_module.so.1.bin','wudfcoinstaller.dll','wudfrd.sys']
# Ref contexts: decoded-INF CI line search; (distinct INF count, first INF relpath, first lineno) infs sorted by relpath
EXP_REF = {
 'apttestapp.mbn': (1,'vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',113),
 'dxhdcp2.mbn': (1,'vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',221),
 'mcfg_hw.mbn': (1,'vendor/drivers/Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf',32),
 'mcfg_sw.mbn': (1,'vendor/drivers/Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf',33),
 'netevent.dll': (4,'vendor/drivers/Drivers/Cellular/LinkLocal/qclinklocal.wp7150.inf',93),
 'pr_3_wp.mbn': (1,'vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',136),
 'qcauddev7150_ext.cat': (1,'vendor/drivers/Extensions/Audio/Device/qcauddev_ext7150.inf',24),
 'qcauddevti7150.sys': (1,'vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf',29),
 'qcaudminiportcls_extension7150.cat': (1,'vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf',17),
 'qcaudminiportti7150.sys': (1,'vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf',24),
 'qcdiaglogging7150.dll': (1,'vendor/drivers/Drivers/Sensors/SSC/qcSensors7150.inf',33),
 'qcdx12arm32um7150.dll': (1,'vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf',64),
 'qcsensor1um7150.dll': (1,'vendor/drivers/Drivers/Sensors/SSC/qcSensors7150.inf',32),
 'voicewakeup_v2_module.so.1.bin': (1,'vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf',149),
 'wudfcoinstaller.dll': (3,'vendor/drivers/Drivers/GPS/qcgnss7150.inf',267),
 'wudfrd.sys': (3,'vendor/drivers/Drivers/GPS/qcgnss7150.inf',88),
}
EXP_TAS_PATHS = ['vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf','vendor/drivers/Drivers/Cellular/DiagRouter/qcdiagrouter7150.inf','vendor/drivers/Drivers/USBFn/Interfaces/ufnserialcomposite.inf','vendor/drivers/Services/Cellular/IMSData/QcIMSDataDaemon_mbb_ext7150.inf','vendor/drivers/Services/RCS/QcRCSPresSvc_mbb_ext7150.inf']
EXP_TAS_LOCS = [(EXP_TAS_PATHS[0],336),(EXP_TAS_PATHS[0],846),(EXP_TAS_PATHS[1],88),(EXP_TAS_PATHS[2],223),(EXP_TAS_PATHS[2],228),(EXP_TAS_PATHS[3],51),(EXP_TAS_PATHS[3],54),(EXP_TAS_PATHS[4],61)]
EXP_TOUCH_PATH = 'vendor/drivers/fingertips556a/FingerTipS556A.inf'
EXP_TOUCH_LOCS = [(EXP_TOUCH_PATH,n) for n in (10,90,91,92,93)]
UFS_TOKENS = ["ufs","scsi","storport","miniport.*ufs"]  # first 3 CI substrings; last CI regex re.search(r'miniport.*ufs', line, re.I)
EXP_UFS_INF = {"ufs":0,"scsi":1,"storport":0,"miniport.*ufs":0}
EXP_UFS_TXT = {"ufs":23,"scsi":2,"storport":0,"miniport.*ufs":0}

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def clip(s): return s[:200] if len(s) > 200 else s
def decode(data): return data.decode("utf-16", errors="replace") if data[:2] == b"\xff\xfe" else data.decode("latin1", errors="replace")
def relp(p): return p.relative_to(ROOT).as_posix()

def main():
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("MISSING16", "MISSING999")
            p = SCRATCH / "verdict.txt"
            p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print(f"DRIVERS3 ROOT {VDRV_REL} (project-relative, read-only walk)")
        print("INF_DECODE UTF16LE-BOM if FF FE else latin1 (same basis as drivers2)")
        print(f"BIN_REGEX re.findall(r'{BIN_RE}', text, re.I), lowercased distinct basenames")
        print("REF_METHOD per missing basename: decoded INF lines, CI substring (name in line.lower()), distinct INF count, first hit in relpath-sorted INFs; CTX = first-hit line -1/0/+1 clipped 200")
        print("ELSEWHERE_METHOD os.walk(ROOT) basename lower-compare (fn.lower()==name); prune vendor/drivers + any dir named .git/tmp/out (top tmp/out/.git included); no content grep")
        print("UFS_METHOD tokens ufs/scsi/storport CI substrings + miniport.*ufs CI regex, over decoded INF lines and decoded vendor/drivers *.txt lines")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        print(f"TOTAL_FILES={len(files)} PRIOR_DRIVERS2_QUOTED={EXP_PRIOR} DRIFT={len(files)-EXP_PRIOR}")
        check(len(files) == EXP_TOTAL, f"total files {len(files)} == {EXP_TOTAL} (drift {len(files)-EXP_PRIOR})")

        infs = [p for p in files if p.suffix.lower() == ".inf"]
        bom = 0; texts = {}; lines_of = {}
        for p in infs:
            data = p.read_bytes()
            if data[:2] == b"\xff\xfe": bom += 1
            texts[p] = decode(data); lines_of[p] = texts[p].splitlines()
        print(f"INF_TOTAL={len(infs)} INF_UTF16LE_BOM={bom} INF_OTHER_DECODE={len(infs)-bom}")
        check(len(infs) == EXP_INF_TOTAL and bom == EXP_INF_BOM, f"INF total/bom {len(infs)}/{bom} == {EXP_INF_TOTAL}/{EXP_INF_BOM} (non-BOM {len(infs)-bom})")

        txts = [p for p in files if p.suffix.lower() == ".txt"]
        txt_lines = {p: decode(p.read_bytes()).splitlines() for p in txts}
        print(f"TXT_TOTAL_VENDOR={len(txts)}")
        check(len(txts) == EXP_TXT_TOTAL, f"txt total {len(txts)} == {EXP_TXT_TOTAL}")

        # 1. re-derive missing16 (same regex basis as drivers2)
        refs = set()
        for t in texts.values(): refs.update(m.lower() for m in re.findall(BIN_RE, t, re.I))
        present_set = {p.name.lower() for p in files}
        present = {r for r in refs if r in present_set}
        missing = sorted(refs - present_set)
        print(f"BIN_REFERENCED_DISTINCT={len(refs)} PRESENT={len(present)} MISSING={len(missing)}")
        print("MISSING_TABLE idx basename ext")
        for i, name in enumerate(missing): print(f"MISSING {i} {name} ext={Path(name).suffix}")
        check(len(refs) == EXP_BIN_DISTINCT and len(present) == EXP_BIN_PRESENT and len(missing) == EXP_BIN_MISSING,
              f"pairing distinct/present/missing {len(refs)}/{len(present)}/{len(missing)} == {EXP_BIN_DISTINCT}/{EXP_BIN_PRESENT}/{EXP_BIN_MISSING}")
        check(missing == EXP_MISSING16, f"missing16 re-derived {missing} == EXP_MISSING16 ({len(EXP_MISSING16)})")

        # 2. reference contexts (log only detail; brief uses counts)
        for name in missing:
            hits = []
            for p in infs:
                for i, line in enumerate(lines_of[p], 1):
                    if name in line.lower(): hits.append((p, i, line)); break
            if hits:
                fp, fl, ftext = hits[0]
                exp = EXP_REF.get(name)
                print(f"REF {name} ext={Path(name).suffix} infs={len(hits)} first={relp(fp)}:{fl}: {clip(ftext)}")
                ls = lines_of[fp]
                for ln in (fl-1, fl, fl+1):
                    if 1 <= ln <= len(ls): print(f"  REFCTX {name} {relp(fp)}:{ln}: {clip(ls[ln-1])}")
                check(exp is not None and len(hits) == exp[0] and relp(fp) == exp[1] and fl == exp[2],
                      f"ref {name} infs/first {len(hits)}/{relp(fp)}:{fl} == {exp}")
            else:
                print(f"REF {name} ext={Path(name).suffix} infs=0 first=NONE")
                check(False, f"ref {name} infs/first 0/NONE == {EXP_REF.get(name)}")

        # 3. elsewhere search (basename walk only, excl. vendor/drivers/.git/tmp/out)
        want = {m.lower(): m for m in missing}
        found = {m: [] for m in missing}; walked = 0
        for dirpath, dirnames, filenames in os.walk(ROOT):
            kept = []
            for d in dirnames:
                rel = (Path(dirpath) / d).relative_to(ROOT).as_posix()
                if rel == "vendor/drivers" or d in (".git", "tmp", "out"): continue
                kept.append(d)
            dirnames[:] = sorted(kept)
            for fn in filenames:
                walked += 1
                m = want.get(fn.lower())
                if m:
                    fp = Path(dirpath) / fn
                    found[m].append((relp(fp), fp.stat().st_size))
        print(f"ELSEWHERE_FILES_WALKED={walked} roots=ROOT excl vendor/drivers,.git,tmp,out")
        for name in missing:
            if found[name]:
                for hp, hs in found[name]: print(f"ELSEWHERE {name} hits=1 path={hp} size={hs}")
            else:
                print(f"ELSEWHERE {name} hits=0 not-on-disk (x0)")
            check(found[name] == [], f"elsewhere {name} hits {found[name]} == [] (x0 not-on-disk)")

        # 4a. tas (CI substring) in INFs: paths + <=8 lines verbatim; word-boundary check exposes false positives
        tas_lines = []; tas_paths = []
        for p in infs:
            for i, line in enumerate(lines_of[p], 1):
                if "tas" in line.lower():
                    tas_lines.append((relp(p), i, line))
                    if relp(p) not in tas_paths: tas_paths.append(relp(p))
        print(f"TAS_INFS={len(tas_paths)} paths={tas_paths}")
        print(f"TAS_MATCHED_LINES_TOTAL={len(tas_lines)} shown_first8:")
        for rp, ln, line in tas_lines[:8]: print(f"TAS_LINE {rp}:{ln}: {clip(line)}")
        wb = [(rp, ln) for rp, ln, line in tas_lines if re.search(r"\btas\b", line, re.I)]
        print(f"TAS_WORD_BOUNDARY_LINES={len(wb)} {wb} (0 = all hits are substrings inside other words, e.g. SetAs/Data/IMSDATA)")
        check(tas_paths == EXP_TAS_PATHS, f"tas INF paths {tas_paths} == EXP_TAS_PATHS")
        check([(rp, ln) for rp, ln, _ in tas_lines] == EXP_TAS_LOCS, f"tas line locs {[(rp,ln) for rp,ln,_ in tas_lines]} == EXP_TAS_LOCS")
        check(len(wb) == 0, f"tas word-boundary lines {len(wb)} == 0 (all substring false positives)")

        # 4b. touch (CI substring) in INFs
        touch_paths = []; touch_lines = []
        for p in infs:
            for i, line in enumerate(lines_of[p], 1):
                if "touch" in line.lower():
                    touch_lines.append((relp(p), i, line))
                    if relp(p) not in touch_paths: touch_paths.append(relp(p))
        print(f"TOUCH_INFS={len(touch_paths)} paths={touch_paths}")
        for rp, ln, line in touch_lines[:8]: print(f"TOUCH_LINE {rp}:{ln}: {clip(line)}")
        check(touch_paths == [EXP_TOUCH_PATH], f"touch INF paths {touch_paths} == [{EXP_TOUCH_PATH}]")
        check([(rp, ln) for rp, ln, _ in touch_lines] == EXP_TOUCH_LOCS, f"touch line locs {[(rp,ln) for rp,ln,_ in touch_lines]} == EXP_TOUCH_LOCS")

        # 4c. UFS zero-check tokens over INFs and *.txt
        def tok_hit(tok, line):
            return re.search(r"miniport.*ufs", line, re.I) is not None if tok == "miniport.*ufs" else tok in line.lower()
        for tok in UFS_TOKENS:
            for label, pool, lines_map, exp in (("INF", infs, lines_of, EXP_UFS_INF), ("TXT", txts, txt_lines, EXP_UFS_TXT)):
                hit_files = [p for p in pool if any(tok_hit(tok, l) for l in lines_map[p])]
                shown = []
                for p in pool:
                    for i, l in enumerate(lines_map[p], 1):
                        if tok_hit(tok, l): shown.append((relp(p), i, l))
                    if len(shown) >= 5: break
                print(f"UFS_TOKEN {tok} {label} hits={len(hit_files)} files={len(pool)}")
                if shown:
                    for rp, ln, line in shown[:5]: print(f"UFS_LINE {tok} {label} {rp}:{ln}: {clip(line)}")
                else:
                    print(f"UFS_LINE {tok} {label} x0 (no matching lines)")
                check(len(hit_files) == exp[tok], f"UFS {tok} {label} hits {len(hit_files)} == {exp[tok]}")

        print(f"VERDICT {VERDICT}")
    finally:
        if SCRATCH.exists(): shutil.rmtree(SCRATCH)
        absent = not SCRATCH.exists()
        print(f"SCRATCH {'ABSENT' if absent else 'PRESENT'} {SCRATCH}")
        if not absent: failures.append("scratch not absent")
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures)"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
