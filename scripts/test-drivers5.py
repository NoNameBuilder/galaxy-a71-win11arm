#!/usr/bin/env python3
"""DRIVERS5 harness (permanent drivers lane): non-PE binary census + per-INF audio pairing + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers4.py basis (seeded Random, SCRATCH copies,
per-case timing/exception classification, baseline-verbatim asserts, --seed FAIL rc1, scratch absent).
Scratch ONLY tmp/phase-drivers5/. No audit doc (policy); logs/phase-drivers5-*.log."""
import hashlib, random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers5"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS5-NONPE74-AUDIO39-MISS5-FUZZ15"
FUZZ_SEED = 0xD55
BIN_RE = r"[A-Za-z0-9][A-Za-z0-9._\-]*\.(?:sys|dll|cat|bin|mbn|dat)\b"  # drivers2 basis, re.I
NONPE_EXTS = [".so", ".acdb", ".mbn", ".bin"]
TOKEN_CLASSES = ["adsp","audio","camera","modem","wlan","gps","sensor","mcfg","firmware","elf","pil"]
EXP_TOTAL = 770
EXP_EXT = {".so":36, ".acdb":16, ".mbn":11, ".bin":11, ".inf":110}
EXP_NONPE = 74
EXP_DIRTOP10 = [('Extensions/Subsystems/Compute',25),('Extensions/Audio/ACDB',16),('Extensions/Subsystems/Audio',14),('Drivers/Bluetooth/BTFMUART',5),('Drivers/SOC/TrEE',5),('Drivers/Graphics/DXKM',2),('Drivers/SOC/SMMU',2),('Extensions/Subsystems/Modem',2),('Drivers/Camera/Platform',1),('Drivers/WLAN/WLANMDSP.MBN',1)]
EXP_TOKENS = {"adsp":1,"audio":0,"camera":0,"modem":1,"wlan":2,"gps":0,"sensor":1,"mcfg":0,"firmware":0,"elf":0,"pil":0}
EXP_MBN_SHA = {'qcdxkmsuc7150.mbn':('14272','7f0744e28c89'),'qcvss7150.mbn':('1159200','da69392bbbb1'),'fingerpr.mbn':('5364384','56ad3ed47e68'),'hdcp1.mbn':('45124','2b7c6e200878'),'hdcp2p2.mbn':('115462','4a9d964b6a27'),'hdcpsrm.mbn':('36610','b97b3d04b60b'),'rtic.mbn':('304543','0f1e7d1bd986'),'WLANMDSP.MBN':('3983056','74a3040c1399'),'qcadsp7150.mbn':('14934572','f80f33852d7d'),'qccdsp7150.mbn':('2922004','fad57be6adc6'),'qcmpss7150.mbn':('60827184','591e44b0793b')}
EXP_MBN_7150, EXP_BIN_7150 = 5, 0
EXP_BIN_NAMES = ['apnv10.bin','apnv11.bin','com.qti.tuned.default.bin','crnv11.bin','crnv20.bin','crnv21.bin','SMMC.bin','SMMCpatched.bin','bdwlan.bin','RCDS.bin','RAMS.bin']
EXP_ACDB_NAMES = ['Bluetooth_cal.acdb','Bluetooth_cal_qsp.acdb','Codec_cal.acdb','Codec_cal_qsp.acdb','General_cal.acdb','General_cal_qsp.acdb','Global_cal.acdb','Global_cal_qsp.acdb','Handset_cal.acdb','Handset_cal_qsp.acdb','Hdmi_cal.acdb','Hdmi_cal_qsp.acdb','Headset_cal.acdb','Headset_cal_qsp.acdb','Speaker_cal.acdb','Speaker_cal_qsp.acdb']
EXP_ACDB_RANGE = (3177, 495984)
EXP_AUDIO_COUNT = 17
# per audio INF (sorted relpath order as in drivers2 walk): basename, refs, present, missing
EXP_AUDIO_TABLE = [
 ('qcadcm7150.inf',2,2,0),('qcaudminiport_Base7150.inf',4,3,1),('qcauddev7150.inf',3,2,1),('QCListenSM_swc7150.inf',2,2,0),
 ('AudioService7150.inf',2,2,0),('qcadsprpcd7150.inf',3,3,0),('qcpep.wd7150.inf',2,2,0),('qcpep.wp7150.inf',2,2,0),
 ('qcsmmu7150.inf',4,4,0),('qcsyscache7150.inf',2,2,0),('qcsubsys7150.inf',4,4,0),('QcUSBAudio7150.inf',2,2,0),
 ('qcacsp7150.inf',1,1,0),('qcaudminiport_Extension7150.inf',1,0,1),('qcauddev_ext7150.inf',1,0,1),
 ('qcsubsys_ext_adsp7150.inf',3,2,1),('qcfmminiport.inf',2,2,0)]
EXP_AUDIO_UNION = (39,34,5)
EXP_AUDIO_MISSING_INFS = ['qcaudminiport_Base7150.inf','qcauddev7150.inf','qcaudminiport_Extension7150.inf','qcauddev_ext7150.inf','qcsubsys_ext_adsp7150.inf']
EXP_AUDIO_MISSING = ['qcauddev7150_ext.cat','qcauddevti7150.sys','qcaudminiportcls_extension7150.cat','qcaudminiportti7150.sys','voicewakeup_v2_module.so.1.bin']
EXP_OVERALL_PAIR = (273,257,16)
EXP_FUZZ_CASES = 15

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def relp(p): return p.relative_to(ROOT).as_posix()
def relv(p): return p.relative_to(VDRV).as_posix()
def sha12(data): return hashlib.sha256(data).hexdigest()[:12]
def classify(name, data):
    """Census fn (also fuzzed on copies): size/sha12/ext/token-class flags/7150 flag for a basename+bytes."""
    lname = name.lower()
    return {"size": len(data), "sha12": sha12(data), "ext": Path(lname).suffix,
            "tokens": {t: int(t in lname) for t in TOKEN_CLASSES}, "in7150": int("7150" in lname)}

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("NONPE74", "NONPE999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS5 ROOT vendor/drivers (read-only)")
        print("EXT_METHOD Path.suffix.lower()==ext (.so.1 files suffix=.1 excluded from .so74); NONPE grouped .so/.acdb/.mbn/.bin")
        print("DIRPREFIX_METHOD first 3 path components under vendor/drivers, rank count desc then prefix asc, top10")
        print(f"TOKEN_METHOD CI substring in basename: {TOKEN_CLASSES}")
        print(f"BIN_REGEX re.findall(r'{BIN_RE}', text, re.I); AUDIO_METHOD drivers2: 'audio' CI substring in decoded INF text")
        print(f"FUZZ reuse test-drivers4.py basis: Random(0xD55)={FUZZ_SEED}, SCRATCH copies, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        ext_counts = Counter(p.suffix.lower() for p in files)
        print(f"TOTAL_FILES={len(files)} EXT so={ext_counts['.so']} acdb={ext_counts['.acdb']} mbn={ext_counts['.mbn']} bin={ext_counts['.bin']} inf={ext_counts['.inf']}")
        check(len(files) == EXP_TOTAL, f"total files {len(files)} == {EXP_TOTAL} (drift {len(files)-EXP_TOTAL})")
        for ext, exp in EXP_EXT.items():
            check(ext_counts[ext] == exp, f"ext {ext} count {ext_counts[ext]} == {exp} (drift {ext_counts[ext]-exp})")
        nonpe = [p for p in files if p.suffix.lower() in NONPE_EXTS]
        print(f"NONPE_TOTAL={len(nonpe)} expected={EXP_NONPE} drift={len(nonpe)-EXP_NONPE}")
        check(len(nonpe) == EXP_NONPE, f"nonPE (.so+.acdb+.mbn+.bin) {len(nonpe)} == {EXP_NONPE}")

        # 1. non-PE census table grouped by ext + dir-prefix top10 + token classes
        for ext in NONPE_EXTS:
            grp = [p for p in nonpe if p.suffix.lower() == ext]
            print(f"NONPE_GROUP {ext} count={len(grp)}")
            for p in grp: print(f"NONPE {ext} {relp(p)} size={p.stat().st_size}")
        dir_counts = Counter("/".join(p.relative_to(VDRV).parts[:3]) for p in nonpe)
        top10 = sorted(dir_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:10]
        print(f"DIRPREFIX_TOP10 {top10}")
        print(f"DIRPREFIX_DISTINCT={len(dir_counts)}")
        check(top10 == EXP_DIRTOP10, f"dir-prefix top10 {top10} == EXP_DIRTOP10")
        for tok in TOKEN_CLASSES:
            hits = [p.name for p in nonpe if tok in p.name.lower()]
            print(f"NONPE_TOKEN {tok} files={len(hits)} names_first5={hits[:5]}")
            check(len(hits) == EXP_TOKENS[tok], f"nonPE token {tok} {len(hits)} == {EXP_TOKENS[tok]}")

        # 2. .mbn/.bin 7150 + sha, .acdb list+range
        mbns = [p for p in nonpe if p.suffix.lower() == ".mbn"]; bins = [p for p in nonpe if p.suffix.lower() == ".bin"]
        mbn_7150 = [p.name for p in mbns if "7150" in p.name.lower()]; bin_7150 = [p.name for p in bins if "7150" in p.name.lower()]
        print(f"MBN_7150_COUNT={len(mbn_7150)} {mbn_7150}")
        print(f"BIN_7150_COUNT={len(bin_7150)} {bin_7150}")
        check(len(mbn_7150) == EXP_MBN_7150 and len(bin_7150) == EXP_BIN_7150, f"7150 counts mbn/bin {len(mbn_7150)}/{len(bin_7150)} == {EXP_MBN_7150}/{EXP_BIN_7150}")
        for p in mbns:
            c = classify(p.name, p.read_bytes())
            print(f"MBN {p.name} size={c['size']} sha256first12={c['sha12']} path={relp(p)}")
            exp = EXP_MBN_SHA.get(p.name)
            check(exp is not None and (str(c["size"]), c["sha12"]) == exp, f"mbn {p.name} size/sha12 {(c['size'],c['sha12'])} == {exp}")
        for p in bins:
            c = classify(p.name, p.read_bytes())
            print(f"BIN {p.name} size={c['size']} sha256first12={c['sha12']} path={relp(p)}")
        check(sorted(p.name for p in bins) == sorted(EXP_BIN_NAMES), f"bin basenames {sorted(p.name for p in bins)} == EXP_BIN_NAMES")
        acdbs = [p for p in nonpe if p.suffix.lower() == ".acdb"]
        acdb_names = [p.name for p in acdbs]
        acdb_sizes = [p.stat().st_size for p in acdbs]
        print(f"ACDB_NAMES {acdb_names}")
        print(f"ACDB_SIZE_RANGE min={min(acdb_sizes)} max={max(acdb_sizes)}")
        check(acdb_names == EXP_ACDB_NAMES, f"acdb basenames verbatim {acdb_names} == EXP_ACDB_NAMES ({len(acdb_names)})")
        check((min(acdb_sizes), max(acdb_sizes)) == EXP_ACDB_RANGE, f"acdb size range {(min(acdb_sizes),max(acdb_sizes))} == {EXP_ACDB_RANGE}")

        # 3. audio pairing detail (drivers2 regex + audio token method)
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        def dec_inf(d): return d.decode("utf-16", errors="replace") if d[:2] == b"\xff\xfe" else d.decode("latin1")
        texts = {p: dec_inf(p.read_bytes()) for p in infs}
        present_set = {p.name.lower() for p in files}
        def refs_of(p): return {m.lower() for m in re.findall(BIN_RE, texts[p], re.I)}
        audio_infs = [p for p in infs if "audio" in texts[p].lower()]
        print(f"AUDIO_INFS={len(audio_infs)}")
        check(len(audio_infs) == EXP_AUDIO_COUNT, f"audio INFs {len(audio_infs)} == {EXP_AUDIO_COUNT}")
        audio_table = []; audio_union = set(); audio_missing_infs = []
        for p in audio_infs:
            r = refs_of(p); pr = r & present_set; mi = r - present_set
            audio_table.append((p.name, len(r), len(pr), len(mi))); audio_union |= r
            print(f"AUDIO_PAIR {p.name} refs={len(r)} present={len(pr)} missing={len(mi)} missing_names={sorted(mi)}")
            if mi: audio_missing_infs.append(p.name)
        check(audio_table == EXP_AUDIO_TABLE, f"audio pairing table {audio_table} == EXP_AUDIO_TABLE")
        au = (len(audio_union), len(audio_union & present_set), len(audio_union - present_set))
        print(f"AUDIO_UNION refs/present/missing={au} missing={sorted(audio_union-present_set)}")
        check(au == EXP_AUDIO_UNION, f"audio union {au} == {EXP_AUDIO_UNION}")
        check(audio_missing_infs == EXP_AUDIO_MISSING_INFS, f"audio INFs with missing {audio_missing_infs} == EXP_AUDIO_MISSING_INFS")
        check(sorted(audio_union-present_set) == EXP_AUDIO_MISSING, f"audio missing basenames {sorted(audio_union-present_set)} == EXP_AUDIO_MISSING")
        all_refs = set()
        for p in infs: all_refs |= refs_of(p)
        overall = (len(all_refs), len(all_refs & present_set), len(all_refs-present_set))
        overlap = len(audio_union & (all_refs - audio_union))
        print(f"PAIRING_OVERALL refs/present/missing={overall} audio_union_subset_of_overall={audio_union <= all_refs} overlap_audio_vs_rest={overlap} nonaudio_only_refs={len(all_refs-audio_union)}")
        print(f"SUBSET_ARITHMETIC overall_refs={overall[0]} = audio_union={au[0]} + nonaudio_only={len(all_refs-audio_union)} - overlap={overlap}; audio_missing={au[2]} of overall_missing={overall[2]}")
        check(overall == EXP_OVERALL_PAIR and audio_union <= all_refs and au[2] <= overall[2],
              f"overall pairing {overall} == {EXP_OVERALL_PAIR} and audio subset (union {au}) within it")

        # 4. FUZZ (drivers4 basis): Random(0xD55) mutated .so/.mbn slices, <=15 cases
        rng = random.Random(FUZZ_SEED)
        pool = sorted([p for p in nonpe if p.suffix.lower() in (".so", ".mbn")], key=lambda p: relp(p))
        kinds = ["flips", "truncation"]
        stats = {k: Counter() for k in kinds}; violations = []
        for ci in range(EXP_FUZZ_CASES):
            kind = kinds[ci % len(kinds)]
            src = pool[rng.randrange(len(pool))]
            data = src.read_bytes()
            start = rng.randrange(len(data)) if len(data) > 1 else 0
            sl = bytearray(data[start:start+65536])
            if kind == "truncation": sl = sl[:max(1, int(len(sl) * rng.uniform(0.25, 0.75)))]
            else:
                for _ in range(rng.randint(1, 16)):
                    if sl: sl[rng.randrange(len(sl))] ^= rng.randint(1, 255)
            case_dir = SCRATCH / f"case{ci:02d}_{kind}"; case_dir.mkdir(parents=True, exist_ok=True)
            copy_path = case_dir / src.name; copy_path.write_bytes(bytes(sl))
            st = stats[kind]; st["cases"] += 1
            t1 = time.monotonic()
            try:
                c = classify(copy_path.name, copy_path.read_bytes())
                bad = []
                if not isinstance(c["size"], int) or c["size"] < 0: bad.append("size")
                if len(c["sha12"]) != 12 or any(ch not in "0123456789abcdef" for ch in c["sha12"]): bad.append("sha12")
                if any(not isinstance(v, int) or v < 0 for v in c["tokens"].values()): bad.append("tokens")
                if c["ext"] not in (".so", ".mbn"): bad.append(f"ext={c['ext']}")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} kind={kind} src={src.name} size={c['size']} sha12={c['sha12']} ext={c['ext']} dt={dt:.4f}s")
                if bad:
                    st["violations"] += 1
                    if len(violations) < 5: violations.append(f"{kind} {src.name} {bad}")
            except Exception as e:
                st["exceptions"] += 1; st["violations"] += 1
                if len(violations) < 5: violations.append(f"{kind} {src.name} EXC {type(e).__name__}: {e}")
        for k in kinds:
            st = stats[k]
            print(f"FUZZ {k} cases={st['cases']} exceptions={st['exceptions']} violations={st['violations']}")
        tot = sum(stats[k]["cases"] for k in kinds); tviol = sum(stats[k]["violations"] for k in kinds)
        print(f"FUZZ_TOTAL cases={tot} violations={tviol} examples={violations} wall={time.monotonic()-t0:.2f}s baseline=ext/dir/token/mbn-sha/acdb asserts above (task1-2 verbatim)")
        check(tot == EXP_FUZZ_CASES and tot <= 15, f"fuzz cases {tot} == {EXP_FUZZ_CASES} (<=15)")
        check(tviol == 0, f"fuzz violations {tviol} == 0 examples={violations}")
        check(time.monotonic() - t0 <= 45, f"fuzz wall {time.monotonic()-t0:.2f}s <= 45s")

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
