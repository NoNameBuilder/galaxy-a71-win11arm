#!/usr/bin/env python3
"""DRIVERS1 harness: vendor/drivers SM7150 census. Stdlib only, read-only vendor tree.
Re-walks vendor/drivers, asserts census tables. --seed flips verdict in scratch copy -> FAIL rc1.
Scratch tmp/phase-drivers1/ self-cleaned + verified absent. No audit doc (policy)."""
import re, shutil, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers1"
VDRV_REL = "vendor/drivers"
VDRV = ROOT / VDRV_REL
VERDICT = "DRIVERS1-7150-DOMINANT-INF106"
EXP_TOTAL, EXP_PRIOR = 770, 770  # GPULANE1 quoted 770
EXP_EXT_TOP10 = [(".cat",110),(".inf",110),(".sys",84),(".dll",56),(".so",36),
                 (".txt",29),(".1",28),(".acdb",16),(".bin",11),(".mbn",11)]
EXP_TOK_TOP12 = [("7150",308),("2647",3),("7185",1)]  # only 3 distinct \d{4} tokens exist
EXP_7150_FILES, EXP_7150_UNIQUE = 308, 300
EXP_7150_SUBSTR_FILES, EXP_7150_SUBSTR_UNIQUE = 311, 303
EXP_EDGE = ["qcvidencarm64xmfth2647150.dll","qcvidencmfth2647150.dll","qcvidencx86mfth2647150.dll"]
EXP_FIRST60 = ['AudioResourceConstraints_7150.xml', 'AudioService7150.inf', 'HalExtQCTimer7150.inf', 'HalExtQCWdogTimer7150.inf', 'PPMSettings-7150Profiles.wd.ppkg', 'PPMSettings-7150Profiles.wp.ppkg', 'QCListenSM7150.inf', 'QCListenSM_swc7150.inf', 'QcIMSDataDaemon_mbb_ext7150.inf', 'QcIMSQMIDaemon_mbb_ext7150.inf', 'QcLteCoexMgr7150.inf', 'QcLteCoexMgr7150.sys', 'QcPmicApps7150.inf', 'QcPmicApps7150.sys', 'QcRCSPresSvc_mbb_ext7150.inf', 'QcSkExt7150.exe', 'QcTrEE7150.cat', 'QcTrEE7150.inf', 'QcTrEE7150.sys', 'QcUSBAudio7150.cat', 'QcUSBAudio7150.inf', 'QcUSBAudio7150.sys', 'QcUsbFnSsFilter7150.inf', 'QcUsbFnSsFilter7150.sys', 'QcUsbFnSsFilterti7150.sys', 'QcWICEncoder7150.dll', 'QcWICEncoderARM7150.dll', 'QcXhciFilter7150.inf', 'QcXhciFilter7150.sys', 'QcXhciFilterti7150.sys', 'Qcfgbcl7150.sys', 'map_AVS_SHARED_LIBS_7150.adsp.prodQ.txt', 'map_CHRE_SHARED_LIBS_7150.adsp.prodQ.txt', 'map_SHARED_LIBS_7150.adsp.prodQ.txt', 'map_SHARED_LIBS_7150.cdsp.prodQ.txt', 'mcfg_subsys_ext7150.cat', 'mcfg_subsys_ext7150.inf', 'qSarMgr7150.cat', 'qSarMgr7150.inf', 'qcSensors7150.dll', 'qcSensors7150.inf', 'qcWMRil7150.inf', 'qcWMRil_mbb_ext7150.inf', 'qcacsp7150.cat', 'qcacsp7150.inf', 'qcadc7150.cat', 'qcadc7150.inf', 'qcadc7150.sys', 'qcadcm7150.cat', 'qcadcm7150.inf', 'qcadcm7150.sys', 'qcadsp7150.mbn', 'qcadsprpc7150.cat', 'qcadsprpc7150.inf', 'qcadsprpc7150.sys', 'qcadsprpcd7150.cat', 'qcadsprpcd7150.inf', 'qcadsprpcd7150.sys', 'qcadsprpcdti7150.sys', 'qcadsprpcti7150.sys']
EXP_INF_TOTAL, EXP_INF_BOM, EXP_INF_HIT_FILES, EXP_INF_HIT_LINES = 110, 110, 106, 933
EXP_INF_PERPAT = {"7150":(97,732), "QCOM14":(80,201), "QCOM143":(10,19)}  # (infs, lines) case-insens
EXP_INF_NOHIT = ["vendor/drivers/Drivers/USBFn/Interfaces/ufnserialcomposite.inf",
                 "vendor/drivers/Extensions/USB/DualRoleExtension/qcursext.inf",
                 "vendor/drivers/Libraries/FMRadio/qcfmminiport.inf",
                 "vendor/drivers/fingertips556a/FingerTipS556A.inf"]
EXP_INF_FIRST3 = [("vendor/drivers/Drivers/Audio/ADCM/qcadcm7150.inf",19,"CatalogFile = qcadcm7150.cat"),
                  ("vendor/drivers/Drivers/Audio/ADCM/qcadcm7150.inf",29,"qcadcm7150.sys = 1"),
                  ("vendor/drivers/Drivers/Audio/ADCM/qcadcm7150.inf",40,r"%ADCM.DeviceDesc% = ADCM_Device, ADSP\QCOM1424")]
SUBSYS = ["ufs","tas256","audio","touch","camera","wlan","gpu","adsp","modem"]
EXP_SUBSYS_FILES = {"ufs":0,"tas256":0,"audio":9,"touch":0,"camera":1,"wlan":5,"gpu":0,"adsp":20,"modem":3}
EXP_SUBSYS_UNIQUE = {"ufs":0,"tas256":0,"audio":9,"touch":0,"camera":1,"wlan":5,"gpu":0,"adsp":19,"modem":3}
EXP_SUBSYS_EX10 = {"audio":['AudioContextDetection.so.1','AudioResourceConstraints_7150.xml','AudioService.dll','AudioService7150.inf','AudioSphereModule.so.1','QcUSBAudio7150.cat','QcUSBAudio7150.inf','QcUSBAudio7150.sys','audioservice.cat'],
 "camera":['CAMERA_ICP_AAAAAA.elf'],
 "wlan":['WLANMDSP.MBN','bdwlan.bin','qcwlan7150.cat','qcwlan7150.inf','qcwlan7150.sys'],
 "adsp":['adspr.jsn','adsps.jsn','adspua.jsn','libadsprpc.dll','libadsprpcarm32.dll','map_AVS_SHARED_LIBS_7150.adsp.prodQ.txt','map_CHRE_SHARED_LIBS_7150.adsp.prodQ.txt','map_SHARED_LIBS_7150.adsp.prodQ.txt','qcadsp7150.mbn','qcadsprpc7150.cat'],
 "modem":['chre_drv_modem.so','modemr.jsn','modemuw.jsn']}
EXP_INTERSECT = {"ufs":[], "audio":['AudioResourceConstraints_7150.xml','AudioService7150.inf','QcUSBAudio7150.cat','QcUSBAudio7150.inf','QcUSBAudio7150.sys']}
EXP_GRAPHICS_FILES = 31  # vendor/drivers/Drivers/Graphics subdir, inside walk (not excluded)

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)

def main():
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("INF106", "INF999")
            p = SCRATCH / "verdict.txt"
            p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print(f"DRIVERS1 ROOT {VDRV_REL} (project-relative, read-only walk)")
        print("TOKEN_METHOD re.findall(r'\\d{4}', basename) non-overlapping, per file")
        print("INF_DECODE_METHOD UTF16LE-BOM if FF FE else latin1; match 7150|QCOM14|QCOM143 case-insensitive")
        print("EXT_SORT count desc, suffix asc (tie-break)")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        bas = [p.name for p in files]
        print(f"TOTAL_FILES={len(files)} PRIOR_GPULANE1_QUOTED={EXP_PRIOR} DRIFT={len(files)-EXP_PRIOR}")
        check(len(files) == EXP_TOTAL, f"total files {len(files)} == {EXP_TOTAL} (drift {len(files)-EXP_PRIOR})")

        ext = Counter(p.suffix.lower() or "<none>" for p in files)
        top10 = sorted(ext.items(), key=lambda kv: (-kv[1], kv[0]))[:10]
        for suf, n in top10: print(f"EXT_TOP10 {suf}={n}")
        check(top10 == EXP_EXT_TOP10, f"ext top10 {top10}")

        tok = Counter()
        for b in bas: tok.update(re.findall(r"\d{4}", b))
        toptok = sorted(tok.items(), key=lambda kv: (-kv[1], kv[0]))[:12]
        for t, n in toptok: print(f"TOKEN_TOP12 {t}={n}")
        print(f"TOKEN_DISTINCT={len(tok)}")
        check(toptok == EXP_TOK_TOP12, f"token top12 {toptok} (distinct {len(tok)})")

        tok7150 = [b for b in bas if "7150" in re.findall(r"\d{4}", b)]
        sub7150 = [b for b in bas if "7150" in b]
        edge = sorted(set(sub7150) - set(tok7150))
        sub730 = sum(1 for b in bas if "730" in b)
        occ0730 = sum(re.findall(r"\d{4}", b).count("0730") for b in bas)
        print(f"TOKEN_7150_OCC={tok['7150']} TOKEN_7150_FILES={len(tok7150)} TOKEN_7150_UNIQUE_BASENAMES={len(set(tok7150))}")
        print(f"SUBSTR_7150_FILES={len(sub7150)} SUBSTR_7150_UNIQUE_BASENAMES={len(set(sub7150))}")
        print(f"SUBSTR_ONLY_EDGE_H264_COUNT={len(edge)} {edge}")
        print(f"TOKEN_730_SUBSTR_FILES={sub730} TOKEN_0730_OCC={occ0730}")
        check(len(tok7150) == EXP_7150_FILES and tok["7150"] == EXP_7150_FILES and len(set(tok7150)) == EXP_7150_UNIQUE,
              f"7150 token files/unique {len(tok7150)}/{len(set(tok7150))} == {EXP_7150_FILES}/{EXP_7150_UNIQUE}")
        check(len(sub7150) == EXP_7150_SUBSTR_FILES and len(set(sub7150)) == EXP_7150_SUBSTR_UNIQUE and edge == EXP_EDGE,
              f"7150 substr files/unique/edge {len(sub7150)}/{len(set(sub7150))}/{edge}")
        check(sub730 == 0 and occ0730 == 0, f"730 substr files {sub730} / 0730 occ {occ0730} == 0/0")
        first60 = sorted(set(tok7150))[:60]
        print(f"7150_LIST_COUNT_STATED token_files={len(tok7150)} unique_basenames={len(set(tok7150))} quoted_first60_unique_sorted=60")
        for n in first60: print(f"7150_NAME {n}")
        check(first60 == EXP_FIRST60, "7150 first60 unique sorted exact")

        infs = [p for p in files if p.suffix.lower() == ".inf"]
        bom = 0; hits = []; hit_files = set(); perpat = {k:[0,0] for k in EXP_INF_PERPAT}
        for p in infs:
            data = p.read_bytes(); rel = p.relative_to(ROOT).as_posix()
            if data[:2] == b"\xff\xfe":
                bom += 1; text = data.decode("utf-16", errors="replace")
            else:
                text = data.decode("latin1")
            lines = text.splitlines()
            for pat in perpat:
                pl = [l for l in lines if pat.lower() in l.lower()]
                perpat[pat][0] += bool(pl); perpat[pat][1] += len(pl)
            for i, l in enumerate(lines, 1):
                if re.search(r"7150|QCOM14|QCOM143", l, re.I):
                    hits.append((rel, i, l.strip())); hit_files.add(rel)
        nohit = sorted(p.relative_to(ROOT).as_posix() for p in infs if p.relative_to(ROOT).as_posix() not in hit_files)
        print(f"INF_TOTAL={len(infs)} INF_UTF16LE_BOM={bom} INF_OTHER_DECODE={len(infs)-bom}")
        print(f"INF_HIT_FILES={len(hit_files)} INF_HIT_LINES={len(hits)} INF_NOHIT_FILES={len(nohit)}")
        for pat in ["7150","QCOM14","QCOM143"]:
            print(f"INF_PERPATTERN {pat} infs={perpat[pat][0]} lines={perpat[pat][1]} (case-insensitive)")
        for r in nohit: print(f"INF_NOHIT {r}")
        print("INF_HIT_SAMPLE first15 sorted-by-path:line (path:line: text):")
        for rel, i, txt in hits[:15]: print(f"INF_HIT {rel}:{i}: {txt}")
        check(len(infs) == EXP_INF_TOTAL and bom == EXP_INF_BOM, f"INF total/bom {len(infs)}/{bom} == {EXP_INF_TOTAL}/{EXP_INF_BOM}")
        check(len(hit_files) == EXP_INF_HIT_FILES and len(hits) == EXP_INF_HIT_LINES,
              f"INF hits files/lines {len(hit_files)}/{len(hits)} == {EXP_INF_HIT_FILES}/{EXP_INF_HIT_LINES}")
        check({k: tuple(v) for k, v in perpat.items()} == EXP_INF_PERPAT, f"INF perpattern {perpat}")
        check(nohit == sorted(EXP_INF_NOHIT), f"INF nohit {nohit}")
        check(hits[:3] == EXP_INF_FIRST3, f"INF first3 hits {hits[:3]}")

        for t in SUBSYS:
            lst = [b for b in bas if t in b.lower()]
            ex10 = sorted(set(lst))[:10]
            print(f"SUBSYS {t} files={len(lst)} unique_basenames={len(set(lst))} examples_first10_unique_sorted={ex10}")
            check(len(lst) == EXP_SUBSYS_FILES[t] and len(set(lst)) == EXP_SUBSYS_UNIQUE[t],
                  f"subsys {t} files/unique {len(lst)}/{len(set(lst))} == {EXP_SUBSYS_FILES[t]}/{EXP_SUBSYS_UNIQUE[t]}")
            if t in EXP_SUBSYS_EX10:
                check(ex10 == EXP_SUBSYS_EX10[t], f"subsys {t} examples10 {ex10}")
        for t in ["ufs","audio"]:
            inter = sorted(set(b for b in bas if "7150" in b.lower() and t in b.lower()))
            print(f"INTERSECT_7150_AND_{t.upper()} substr7150 count_unique={len(inter)} names={inter if inter else 'x0'}")
            check(inter == EXP_INTERSECT[t], f"intersect 7150&{t} {inter}")

        gfx = VDRV / "Drivers" / "Graphics"
        gfx_n = len([p for p in gfx.rglob("*") if p.is_file()]) if gfx.exists() else 0
        print(f"GRAPHICS_CONTRAST vendor/drivers/Drivers/Graphics files={gfx_n} included_in_walk=1 (inside vendor/drivers, not excluded)")
        check(gfx_n == EXP_GRAPHICS_FILES, f"Graphics subdir files {gfx_n} == {EXP_GRAPHICS_FILES}")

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
