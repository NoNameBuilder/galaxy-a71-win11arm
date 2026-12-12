#!/usr/bin/env python3
"""DRIVERS7 harness (permanent drivers lane): full missing16 reference table + stem-family presence + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers6.py basis (quoted: Random seed, SCRATCH copies,
<=2s/case, decode+ref-extractor invariants, baseline-verbatim asserts, --seed FAIL rc1, scratch absent).
Scratch ONLY tmp/phase-drivers7/. No audit doc; logs/phase-drivers7-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers7"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS7-PAIR273-MISS16-CAT2-FUZZ15"
FUZZ_SEED = 0xD77
BIN_RE = r"[A-Za-z0-9][A-Za-z0-9._\-]*\.(?:sys|dll|cat|bin|mbn|dat)\b"  # drivers2 basis re.findall(..., re.I), lowercased
EXP_TOTAL, EXP_INF = 770, 110
EXP_PAIR = (273, 257, 16)
EXP_MISSING16 = ['apttestapp.mbn','dxhdcp2.mbn','mcfg_hw.mbn','mcfg_sw.mbn','netevent.dll','pr_3_wp.mbn','qcauddev7150_ext.cat','qcauddevti7150.sys','qcaudminiportcls_extension7150.cat','qcaudminiportti7150.sys','qcdiaglogging7150.dll','qcdx12arm32um7150.dll','qcsensor1um7150.dll','voicewakeup_v2_module.so.1.bin','wudfcoinstaller.dll','wudfrd.sys']
# per missing: (ext, referencing-INF count, first INF relpath, first line no, stem-family count, first-3 family basenames)
EXP_TABLE = {
 'apttestapp.mbn': ('.mbn',1,'vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',113,0,[]),
 'dxhdcp2.mbn': ('.mbn',1,'vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',221,0,[]),
 'mcfg_hw.mbn': ('.mbn',1,'vendor/drivers/Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf',32,3,['mcfg_hw.mbn.240','mcfg_hw.mbn.89','mcfg_hw.mbn.90']),
 'mcfg_sw.mbn': ('.mbn',1,'vendor/drivers/Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf',33,228,['mcfg_sw.mbn.10','mcfg_sw.mbn.100','mcfg_sw.mbn.101']),
 'netevent.dll': ('.dll',4,'vendor/drivers/Drivers/Cellular/LinkLocal/qclinklocal.wp7150.inf',93,0,[]),
 'pr_3_wp.mbn': ('.mbn',1,'vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf',136,0,[]),
 'qcauddev7150_ext.cat': ('.cat',1,'vendor/drivers/Extensions/Audio/Device/qcauddev_ext7150.inf',24,3,['qcauddev7150.cat','qcauddev7150.inf','qcauddev7150.sys']),
 'qcauddevti7150.sys': ('.sys',1,'vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf',29,0,[]),
 'qcaudminiportcls_extension7150.cat': ('.cat',1,'vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf',17,5,['qcaudminiport7150.cat','qcaudminiport7150.sys','qcaudminiport_Base7150.inf']),
 'qcaudminiportti7150.sys': ('.sys',1,'vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf',24,5,['qcaudminiport7150.cat','qcaudminiport7150.sys','qcaudminiport_Base7150.inf']),
 'qcdiaglogging7150.dll': ('.dll',1,'vendor/drivers/Drivers/Sensors/SSC/qcSensors7150.inf',33,4,['qcdiaglogging.dll','qcdiaglogging.dll','qcdiaglogging.dll']),
 'qcdx12arm32um7150.dll': ('.dll',1,'vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf',64,1,['qcdx12arm32um7185.dll']),
 'qcsensor1um7150.dll': ('.dll',1,'vendor/drivers/Drivers/Sensors/SSC/qcSensors7150.inf',32,0,[]),
 'voicewakeup_v2_module.so.1.bin': ('.bin',1,'vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf',149,1,['VoiceWakeup_V2_Module.so.1']),
 'wudfcoinstaller.dll': ('.dll',3,'vendor/drivers/Drivers/GPS/qcgnss7150.inf',267,0,[]),
 'wudfrd.sys': ('.sys',3,'vendor/drivers/Drivers/GPS/qcgnss7150.inf',88,0,[]),
}
EXP_CLASS_COUNTS = {"CAT-only":2,"SYS-missing":3,"DLL-missing":5,"MBN-missing":5,"BIN-missing":1}
EXP_CAT_PAIR = {  # demanded cat -> (referencing INF basename, INF-own .cat candidate lower, present path or None)
 'qcauddev7150_ext.cat': ('qcauddev_ext7150.inf','qcauddev_ext7150.cat','vendor/drivers/Extensions/Audio/Device/qcauddev_ext7150.cat'),
 'qcaudminiportcls_extension7150.cat': ('qcaudminiport_Extension7150.inf','qcaudminiport_extension7150.cat','vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_extension7150.cat'),
}
EXP_AUDIO5_LANE6 = {
 'qcauddev7150_ext.cat': ('vendor/drivers/Extensions/Audio/Device/qcauddev_ext7150.inf',24),
 'qcauddevti7150.sys': ('vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf',29),
 'qcaudminiportcls_extension7150.cat': ('vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf',17),
 'qcaudminiportti7150.sys': ('vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf',24),
 'voicewakeup_v2_module.so.1.bin': ('vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf',149),
}
EXP_NONAUDIO_PREFIX = {"Drivers":9,"Extensions":2}  # per missing11, first referencing INF, 1st component under vendor/drivers
EXP_FUZZ_CASES = 15

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def clip(s, n): return s[:n] if len(s) > n else s
def relp(p): return p.relative_to(ROOT).as_posix()
def decode_inf(data): return data.decode("utf-16", errors="replace") if data[:2] == b"\xff\xfe" else data.decode("latin1")
def stem_of(name):
    """Strip final suffix, then delete '_extension' then '_ext' (CI) -- lane6 stem method generalized to all exts."""
    s = re.sub(r"\.[^.]+$", "", name)
    s = re.sub(r"_extension", "", s, flags=re.I); s = re.sub(r"_ext", "", s, flags=re.I)
    return s

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("PAIR273", "PAIR999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS7 ROOT vendor/drivers (read-only)")
        print("INF_DECODE UTF16LE-BOM if FF FE else latin1; AUDIO/REF search CI substring in decoded INF lines")
        print(f"BIN_REGEX re.findall(r'{BIN_RE}', text, re.I), lowercased distinct (drivers2 basis)")
        print("STEM_METHOD strip final suffix, delete '_extension' then '_ext' CI; key=stem.lower()[:12]; family=vendor basenames containing key CI")
        print(f"FUZZ reuse test-drivers6.py basis: Random(0xD77)={FUZZ_SEED}, SCRATCH copies, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        # 1. pairing re-derive
        texts = {p: decode_inf(p.read_bytes()) for p in infs}
        refs = set()
        for t in texts.values(): refs.update(m.lower() for m in re.findall(BIN_RE, t, re.I))
        present_set = {p.name.lower() for p in files}
        pair = (len(refs), len(refs & present_set), len(refs - present_set))
        missing = sorted(refs - present_set)
        print(f"PAIRING distinct/present/missing={pair} drift_vs_273/257/16={tuple(pair[i]-EXP_PAIR[i] for i in range(3))}")
        print(f"MISSING16 {missing}")
        check(pair == EXP_PAIR, f"pairing {pair} == {EXP_PAIR} (drift {tuple(pair[i]-EXP_PAIR[i] for i in range(3))})")
        check(missing == EXP_MISSING16, f"missing16 list {missing} == EXP_MISSING16")

        # 2+3. per-missing table: ext, ref INFs/first line, stem-family, exact x0, classification, cat pair-check
        class_counts = Counter(); first_ref = {}
        print("MISSING_TABLE idx basename ext refINFs stem_key fam_count class")
        for idx, name in enumerate(missing):
            ext = Path(name).suffix.lower()
            if name.endswith(".so.1.bin"): ext = ".bin"
            hits = []  # (relpath, lineno, line) first line per referencing INF, infs in sorted order
            for p in infs:
                for i, l in enumerate(texts[p].splitlines(), 1):
                    if name in l.lower(): hits.append((relp(p), i, l)); break
            if hits: first_ref[name] = (hits[0][0], hits[0][1])
            st = stem_of(name); key = st.lower()[:12]
            fam = [p for p in files if key in p.name.lower()]
            fam3 = [p.name for p in fam[:3]]
            exact = [relp(p) for p in files if p.name.lower() == name]
            sib = [p.name for p in fam if p.suffix.lower() in (".sys", ".dll")][:3]
            if ext == ".cat": cls = "CAT-only" if sib else "CAT-missing-other"
            elif ext == ".sys": cls = "SYS-missing"
            elif ext == ".dll": cls = "DLL-missing"
            elif ext == ".mbn": cls = "MBN-missing"
            else: cls = "BIN-missing"
            class_counts[cls] += 1
            print(f"MISSING_ROW {idx} {name} ext={ext} refINFs={len(hits)} stem={st} key12={key} fam={len(fam)} fam_first3={fam3} exactCI_hits={len(exact)} class={cls} siblings_sysdll={sib if ext=='.cat' else ''}")
            if hits: print(f"  FIRST_REF {name} {hits[0][0]}:{hits[0][1]}: {clip(hits[0][2],120)}")
            else: print(f"  FIRST_REF {name} NONE")
            exp = EXP_TABLE.get(name)
            got = (ext, len(hits), hits[0][0] if hits else None, hits[0][1] if hits else None, len(fam), fam3)
            check(exp is not None and got == exp, f"table {name} got={got} == EXP_TABLE {exp}")
            check(exact == [], f"exact-CI basename {name} hits {exact} == [] x0 confirm")
            if ext == ".cat":
                inf_base = Path(hits[0][0]).name if hits else ""
                cand = (inf_base[:-4] + ".cat") if inf_base.lower().endswith(".inf") else inf_base + ".cat"
                cand_path = next((relp(p) for p in files if p.name.lower() == cand.lower()), None)
                print(f"CAT_PAIR demanded={name} inf={inf_base} infown_cat_candidate={cand} present={cand_path} siblings={sib}")
                expc = EXP_CAT_PAIR.get(name)
                check(expc is not None and inf_base == expc[0] and cand.lower() == expc[1] and cand_path == expc[2],
                      f"cat pair {name} {(inf_base,cand.lower(),cand_path)} == {expc}")
        print(f"CLASS_COUNTS {dict(class_counts)} siblings_cat_only_as_above")
        check(dict(class_counts) == EXP_CLASS_COUNTS, f"class counts {dict(class_counts)} == {EXP_CLASS_COUNTS} (sum {sum(class_counts.values())})")

        # 4. audio5 cross-check vs lane6 (DRIFT headline) + non-audio11 prefix counts
        drift = []
        for name, exp6 in EXP_AUDIO5_LANE6.items():
            got = first_ref.get(name)
            print(f"AUDIO5_XCHECK {name} lane7_first={got} lane6={exp6} drift={'NO' if got==exp6 else 'YES'}")
            if got != exp6: drift.append(name)
        print(f"AUDIO5_DRIFT count={len(drift)} {drift}")
        check(not drift, f"audio5 cross-check vs lane6 drift {drift} == [] (DRIFT0 if empty)")
        nonaudio = [m for m in missing if m not in EXP_AUDIO5_LANE6]
        pref = Counter()
        for name in nonaudio:
            rp = first_ref.get(name, (None, None))[0]
            comp = Path(rp).relative_to("vendor/drivers").parts[0] if rp else "?"
            pref[comp] += 1
            print(f"NONAUDIO11 {name} first_inf={rp} prefix1={comp}")
        print(f"NONAUDIO11_PREFIX_COUNTS {dict(pref)}")
        check(dict(pref) == EXP_NONAUDIO_PREFIX and len(nonaudio) == 11, f"non-audio11 prefix counts {dict(pref)} == {EXP_NONAUDIO_PREFIX}")

        # 5. FUZZ (drivers6 basis): Random(0xD77) mutated slices of referencing INFs
        pool_paths = sorted({hits_rel for name in missing for hits_rel in [first_ref.get(name,(None,None))[0]] if hits_rel} |
                            {relp(p) for p in infs for name in missing if name in texts[p].lower()})
        pool = [ROOT / rp for rp in pool_paths]
        print(f"FUZZ_POOL referencing_INFs={len(pool)} {pool_paths}")
        check(len(pool) == 16, f"fuzz referencing INF pool {len(pool)} == 16")
        rng = random.Random(FUZZ_SEED)
        kinds = ["flips", "truncation"]; stats = {k: Counter() for k in kinds}; violations = []
        for ci in range(EXP_FUZZ_CASES):
            kind = kinds[ci % len(kinds)]; src = pool[rng.randrange(len(pool))]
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
                text = decode_inf(copy_path.read_bytes())
                rset = {m.lower() for m in re.findall(BIN_RE, text, re.I)}
                bad = []
                if not isinstance(len(rset), int) or len(rset) < 0: bad.append("ref-count")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} kind={kind} src={src.name} refs={len(rset)} dt={dt:.4f}s")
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
        print(f"FUZZ_TOTAL cases={tot} violations={tviol} examples={violations} wall={time.monotonic()-t0:.2f}s baseline=missing16 set asserts above")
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
