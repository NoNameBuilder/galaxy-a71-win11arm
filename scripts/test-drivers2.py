#!/usr/bin/env python3
"""DRIVERS2 harness: INF-content census + INF-referenced binary pairing. Stdlib only, read-only vendor tree.
Re-walks vendor/drivers, asserts census/pairing tables. --seed flips verdict in scratch copy -> FAIL rc1.
Scratch tmp/phase-drivers2/ self-cleaned + verified absent. No audit doc (policy)."""
import re, shutil, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers2"
VDRV_REL = "vendor/drivers"
VDRV = ROOT / VDRV_REL
VERDICT = "DRIVERS2-PAIR257OF273-QCOM129"
EXP_TOTAL, EXP_PRIOR = 770, 770
EXP_INF_TOTAL, EXP_INF_BOM = 110, 110
# INF-content census: case-insensitive substring per token, per-INF presence (count of INFs containing token)
SUBSYS = ["audio","wlan","adsp","modem","mpss","camera","camx","ufs","tas","touch","adreno","qcdx","display","panel","bluetooth","gnss","gps","nfc","sensor"]
EXP_CONTENT = {"audio":17,"wlan":7,"adsp":13,"modem":18,"mpss":4,"camera":7,"camx":0,"ufs":0,"tas":5,"touch":1,"adreno":1,"qcdx":1,"display":88,"panel":2,"bluetooth":5,"gnss":2,"gps":1,"nfc":0,"sensor":6}
EXP_CONTENT_EX = {
 "audio":["vendor/drivers/Drivers/Audio/ADCM/qcadcm7150.inf","vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf"],
 "wlan":["vendor/drivers/Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf","vendor/drivers/Drivers/GPS/qcgnss7150.inf"],
 "adsp":["vendor/drivers/Drivers/Audio/ADCM/qcadcm7150.inf","vendor/drivers/Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf"],
 "modem":["vendor/drivers/Drivers/Cellular/MBB/qcmbb.wp7150.inf","vendor/drivers/Drivers/Cellular/MBB_QBI/qcmbb7150.inf"],
 "mpss":["vendor/drivers/Drivers/Cellular/IPCRouter/qcipcrouter7150.inf","vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"],
 "camera":["vendor/drivers/Drivers/Camera/ISP/qccamisp7150.inf","vendor/drivers/Drivers/Camera/JPEGEncoder/qccamjpege7150.inf"],
 "camx":[], "ufs":[],
 "tas":["vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf","vendor/drivers/Drivers/Cellular/DiagRouter/qcdiagrouter7150.inf"],
 "touch":["vendor/drivers/fingertips556a/FingerTipS556A.inf"],
 "adreno":["vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"],
 "qcdx":["vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"],
 "display":["vendor/drivers/Drivers/Audio/ADCM/qcadcm7150.inf","vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf"],
 "panel":["vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf","vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"],
 "bluetooth":["vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf","vendor/drivers/Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf"],
 "gnss":["vendor/drivers/Drivers/GPS/qcgnss7150.inf","vendor/drivers/Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf"],
 "gps":["vendor/drivers/Drivers/GPS/qcgnss7150.inf"],
 "nfc":[],
 "sensor":["vendor/drivers/Drivers/GPS/qcgnss7150.inf","vendor/drivers/Drivers/SOC/PowerManagement/qcpep.wd7150.inf"],
}
EXP_ZERO = ["camx","ufs","nfc"]
# Referenced-binary pairing: regex below, distinct lowercased basenames; present = basename (lower) anywhere under vendor/drivers
BIN_RE = r"[A-Za-z0-9][A-Za-z0-9._\-]*\.(?:sys|dll|cat|bin|mbn|dat)\b"  # re.I on decoded INF text
EXP_BIN_DISTINCT, EXP_BIN_PRESENT, EXP_BIN_MISSING = 273, 257, 16
EXP_BIN_MISSING15 = ['apttestapp.mbn','dxhdcp2.mbn','mcfg_hw.mbn','mcfg_sw.mbn','netevent.dll','pr_3_wp.mbn','qcauddev7150_ext.cat','qcauddevti7150.sys','qcaudminiportcls_extension7150.cat','qcaudminiportti7150.sys','qcdiaglogging7150.dll','qcdx12arm32um7150.dll','qcsensor1um7150.dll','voicewakeup_v2_module.so.1.bin','wudfcoinstaller.dll']
EXP_BIN_PEREXT = {".sys":(83,80,3),".dll":(56,51,5),".cat":(107,105,2),".bin":(11,10,1),".mbn":(16,11,5),".dat":(0,0,0)}  # (referenced,present,missing)
# HardwareID census: regex QCOM[0-9A-Z_]+ case-insensitive, tokens uppercased; rank by INF-count desc, token asc
QCOM_RE = r"QCOM[0-9A-Z_]+"
EXP_QCOM_DISTINCT = 129
EXP_QCOM_TOP20 = [('QCOM0200',3),('QCOM1417',3),('QCOMSRCDISK',3),('QCOM0EA0',2),('QCOM1410',2),('QCOM1419',2),('QCOM1424',2),('QCOM1425',2),('QCOM142C',2),('QCOM1436',2),('QCOM143B',2),('QCOM143C',2),('QCOM143D',2),('QCOM143E',2),('QCOM143F',2),('QCOM1440',2),('QCOM1441',2),('QCOM1442',2),('QCOM1443',2),('QCOM1444',2)]
EXP_7150_LINES, EXP_7150_QCOM_LINES = 732, 0

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)

def main():
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("273", "999")
            p = SCRATCH / "verdict.txt"
            p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print(f"DRIVERS2 ROOT {VDRV_REL} (project-relative, read-only walk)")
        print(f"INF_DECODE UTF16LE-BOM if FF FE else latin1; SUBSYS_METHOD case-insensitive substring per token, per-INF presence")
        print(f"BIN_REGEX re.findall(r'{BIN_RE}', text, re.I), lowercased distinct basenames")
        print(f"QCOM_REGEX re.finditer(r'{QCOM_RE}', text, re.I), uppercased; top20 by INF-count desc, token asc")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        print(f"TOTAL_FILES={len(files)} PRIOR_DRIVERS1_QUOTED={EXP_PRIOR} DRIFT={len(files)-EXP_PRIOR}")
        check(len(files) == EXP_TOTAL, f"total files {len(files)} == {EXP_TOTAL} (drift {len(files)-EXP_PRIOR})")

        infs = [p for p in files if p.suffix.lower() == ".inf"]
        bom = 0; texts = {}
        for p in infs:
            data = p.read_bytes()
            if data[:2] == b"\xff\xfe":
                bom += 1; texts[p] = data.decode("utf-16", errors="replace")
            else:
                texts[p] = data.decode("latin1")
        print(f"INF_TOTAL={len(infs)} INF_UTF16LE_BOM={bom} INF_OTHER_DECODE={len(infs)-bom}")
        check(len(infs) == EXP_INF_TOTAL and bom == EXP_INF_BOM, f"INF total/bom {len(infs)}/{bom} == {EXP_INF_TOTAL}/{EXP_INF_BOM} (non-BOM {len(infs)-bom})")

        rel = {p: p.relative_to(ROOT).as_posix() for p in infs}  # infs already path-sorted via files
        for tok in SUBSYS:
            hits = [rel[p] for p in infs if tok in texts[p].lower()]
            print(f"INF_CONTENT {tok} infs={len(hits)} examples_first2={hits[:2]}")
            check(len(hits) == EXP_CONTENT[tok], f"content {tok} infs {len(hits)} == {EXP_CONTENT[tok]}")
            check(hits[:2] == EXP_CONTENT_EX[tok], f"content {tok} examples2 {hits[:2]}")
        zero = [t for t in SUBSYS if EXP_CONTENT[t] == 0]
        print(f"INF_CONTENT_ZERO_TOKENS {zero}")
        check(zero == EXP_ZERO, f"zero tokens {zero} == {EXP_ZERO}")

        refs = set()
        for t in texts.values():
            refs.update(m.lower() for m in re.findall(BIN_RE, t, re.I))
        present_set = {p.name.lower() for p in files}
        present = {r for r in refs if r in present_set}
        missing = sorted(refs - present_set)
        print(f"BIN_REFERENCED_DISTINCT={len(refs)} PRESENT={len(present)} MISSING={len(missing)}")
        print(f"BIN_MISSING_FIRST15 {missing[:15]}")
        check(len(refs) == EXP_BIN_DISTINCT and len(present) == EXP_BIN_PRESENT and len(missing) == EXP_BIN_MISSING,
              f"pairing distinct/present/missing {len(refs)}/{len(present)}/{len(missing)} == {EXP_BIN_DISTINCT}/{EXP_BIN_PRESENT}/{EXP_BIN_MISSING}")
        check(missing[:15] == EXP_BIN_MISSING15, f"missing first15 {missing[:15]}")
        for ext in [".sys",".dll",".cat",".bin",".mbn",".dat"]:
            r = {x for x in refs if x.endswith(ext)}; pr = {x for x in r if x in present_set}
            got = (len(r), len(pr), len(r-pr))
            print(f"BIN_PEREXT {ext} referenced={got[0]} present={got[1]} missing={got[2]}")
            check(got == EXP_BIN_PEREXT[ext], f"perext {ext} {got} == {EXP_BIN_PEREXT[ext]}")

        qpat = re.compile(QCOM_RE, re.I)
        qinf = Counter()
        lines7150 = lines7150q = 0
        for p in infs:
            qinf.update({m.group(0).upper() for m in qpat.finditer(texts[p])})
            for line in texts[p].splitlines():
                if "7150" in line.lower():
                    lines7150 += 1
                    if qpat.search(line): lines7150q += 1
        top20 = sorted(qinf.items(), key=lambda kv: (-kv[1], kv[0]))[:20]
        print(f"QCOM_DISTINCT={len(qinf)}")
        for tok, n in top20: print(f"QCOM_TOP20 {tok} infs={n}")
        print(f"QCOM_TOP20_LIST {top20}")
        print(f"LINES_7150={lines7150} LINES_7150_AND_QCOM={lines7150q}")
        check(len(qinf) == EXP_QCOM_DISTINCT, f"QCOM distinct {len(qinf)} == {EXP_QCOM_DISTINCT}")
        check(top20 == EXP_QCOM_TOP20, f"QCOM top20 {top20}")
        check(lines7150 == EXP_7150_LINES and lines7150q == EXP_7150_QCOM_LINES,
              f"7150 lines / 7150+QCOM lines {lines7150}/{lines7150q} == {EXP_7150_LINES}/{EXP_7150_QCOM_LINES}")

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
