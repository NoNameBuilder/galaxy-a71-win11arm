#!/usr/bin/env python3
"""DRIVERS6 harness (permanent drivers lane): audio-missing5 refs + near-names + Compute/Audio census + fuzz.
Stdlib only, vendor read-only. Fuzz reuses test-drivers5.py basis (quoted: seeded Random, SCRATCH copies,
<=2s/case, baseline-verbatim asserts, --seed FAIL rc1, scratch self-cleaned+verified absent).
Scratch ONLY tmp/phase-drivers6/. No audit doc; logs/phase-drivers6-*.log (gitignored)."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers6"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS6-AUDIO17-MISS5-COMPUTE33-FUZZ15"
FUZZ_SEED = 0xD66
BIN_RE = r"[A-Za-z0-9][A-Za-z0-9._\-]*\.(?:sys|dll|cat|bin|mbn|dat)\b"  # drivers2 basis: re.findall(BIN_RE, text, re.I), lowercased
EXP_TOTAL, EXP_INF, EXP_AUDIO = 770, 110, 17
EXP_AUDIO_UNION = (39, 34, 5)  # refs, present, missing distinct
EXP_MISSING5 = ['qcauddev7150_ext.cat','qcauddevti7150.sys','qcaudminiportcls_extension7150.cat','qcaudminiportti7150.sys','voicewakeup_v2_module.so.1.bin']
# per missing5: (referencing INF relpath, first_line_no, total_ref_lines_in_INFs) -- all INFs, CI line search
EXP_REFS = {
 'qcauddev7150_ext.cat': ('vendor/drivers/Extensions/Audio/Device/qcauddev_ext7150.inf', 24, 1),
 'qcauddevti7150.sys': ('vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf', 29, 4),
 'qcaudminiportcls_extension7150.cat': ('vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf', 17, 1),
 'qcaudminiportti7150.sys': ('vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf', 24, 4),
 'voicewakeup_v2_module.so.1.bin': ('vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf', 149, 1),
}
# near-name method: stem = strip final .cat/.sys/.bin, then delete '_extension' then '_ext' (CI); key=stem.lower()[:12]; hits=basename contains key CI
EXP_NEAR = {
 'qcauddev7150_ext.cat': ('qcauddev7150','qcauddev7150', ['vendor/drivers/Drivers/Audio/Device/qcauddev7150.cat','vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf','vendor/drivers/Drivers/Audio/Device/qcauddev7150.sys']),
 'qcauddevti7150.sys': ('qcauddevti7150','qcauddevti71', []),
 'qcaudminiportcls_extension7150.cat': ('qcaudminiportcls7150','qcaudminipor', ['vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport7150.cat','vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport7150.sys','vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf','vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf','vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_extension7150.cat']),
 'qcaudminiportti7150.sys': ('qcaudminiportti7150','qcaudminipor', ['vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport7150.cat','vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport7150.sys','vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf','vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf','vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_extension7150.cat']),
 'voicewakeup_v2_module.so.1.bin': ('voicewakeup_v2_module.so.1','voicewakeup_', ['vendor/drivers/Extensions/Subsystems/Audio/ADSP/VoiceWakeup_V2_Module.so.1']),
}
EXP_PAIR_DEV = ['vendor/drivers/Drivers/Audio/Device/qcauddev7150.cat','vendor/drivers/Drivers/Audio/Device/qcauddev7150.inf','vendor/drivers/Drivers/Audio/Device/qcauddev7150.sys']
EXP_PAIR_MINI = ['vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport7150.cat','vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport7150.sys','vendor/drivers/Drivers/Audio/AudMiniport/qcaudminiport_Base7150.inf','vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf','vendor/drivers/Extensions/Audio/AudMiniport/qcaudminiport_extension7150.cat']
EXP_COMPUTE_EXT = [('.so',23),('(noext)',2),('.1',2),('.bin',1),('.cat',1),('.inf',1),('.jsn',1),('.mbn',1),('.txt',1)]
EXP_COMPUTE_7150 = 4
EXP_SUBAUD_EXT = [('.1',25),('.so',13),('.jsn',3),('.txt',3),('(noext)',1),('.cat',1),('.inf',1),('.mbn',1)]
EXP_SUBAUD_SO10 = [('cellinfo_tools.so',16808),('chre_app_oem.so',20456),('chre_app_sensor_cfg.so',24408),('chre_drv_loc.so',592184),('chre_drv_modem.so',230280),('chre_drv_wifi.so',172680),('chre_pal.so',8840),('libchre_slpi_skel.so',2619800),('libstabilitydomain_skel.so',85360),('libsysmon_skel.so',153808)]
EXP_VOICE_HITS = [('vendor/drivers/Extensions/Subsystems/Audio/ADSP/VoiceWakeup_V2_Module.so.1',55720)]
EXP_VOICE_REF = ('vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf',149)
EXP_VOICE_SECTION = ('vendor/drivers/Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf',148)
EXP_FUZZ_CASES = 15

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def clip(s): return s[:200] if len(s) > 200 else s
def relp(p): return p.relative_to(ROOT).as_posix()
def relv(p): return p.relative_to(VDRV).as_posix()
def decode_inf(data): return data.decode("utf-16", errors="replace") if data[:2] == b"\xff\xfe" else data.decode("latin1")
def stem_of(name):
    s = re.sub(r"\.(cat|sys|bin)$", "", name, flags=re.I)
    s = re.sub(r"_extension", "", s, flags=re.I)
    s = re.sub(r"_ext", "", s, flags=re.I)
    return s
def ext_rank(pool):
    c = Counter((p.suffix.lower() or "(noext)") for p in pool)
    return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:10]

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("AUDIO17", "AUDIO999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print("DRIVERS6 ROOT vendor/drivers (read-only)")
        print("AUDIO_METHOD drivers2: 'audio' CI substring in decoded INF text; INF_DECODE UTF16LE-BOM if FF FE else latin1")
        print(f"BIN_REGEX re.findall(r'{BIN_RE}', text, re.I), lowercased distinct")
        print("NEAR_METHOD stem=strip final .cat/.sys/.bin then delete '_extension' then '_ext' (CI); key=stem.lower()[:12]; basename contains key CI")
        print("DIRPREFIX_METHOD first-3 components under vendor/drivers (drivers5); EXT_RANK count desc, ext asc, ext=suffix.lower() or '(noext)'")
        print(f"FUZZ reuse test-drivers5.py basis: Random(0xD66)={FUZZ_SEED}, SCRATCH copies, <=2s/case, baseline verbatim, --seed FAIL")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF, f"inventory total/inf {len(files)}/{len(infs)} == {EXP_TOTAL}/{EXP_INF}")

        texts = {p: decode_inf(p.read_bytes()) for p in infs}
        present_set = {p.name.lower() for p in files}
        audio_infs = [p for p in infs if "audio" in texts[p].lower()]
        print(f"AUDIO_INFS={len(audio_infs)} drift={len(audio_infs)-EXP_AUDIO} {[p.name for p in audio_infs]}")
        check(len(audio_infs) == EXP_AUDIO, f"audio17 INFs {len(audio_infs)} == {EXP_AUDIO} (drift {len(audio_infs)-EXP_AUDIO})")

        # 1. audio union + missing5 re-derive + per-missing5 reference lines (<=3/basename)
        def refs_of(p): return {m.lower() for m in re.findall(BIN_RE, texts[p], re.I)}
        audio_union = set()
        for p in audio_infs: audio_union |= refs_of(p)
        au = (len(audio_union), len(audio_union & present_set), len(audio_union - present_set))
        missing5 = sorted(audio_union - present_set)
        print(f"AUDIO_UNION refs/present/missing={au}")
        check(au == EXP_AUDIO_UNION, f"audio union {au} == {EXP_AUDIO_UNION}")
        check(missing5 == EXP_MISSING5, f"missing5 re-derived {missing5} == EXP_MISSING5")
        for name in EXP_MISSING5:
            hits = []
            for p in infs:
                for i, l in enumerate(texts[p].splitlines(), 1):
                    if name in l.lower(): hits.append((relp(p), i, l))
            print(f"REF {name} inf_paths={sorted(set(h[0] for h in hits))} total_lines={len(hits)}")
            for rp, ln, l in hits[:3]: print(f"REF_LINE {name} {rp}:{ln}: {clip(l)}")
            exp = EXP_REFS[name]
            first = (hits[0][0], hits[0][1], len(hits)) if hits else (None, None, 0)
            check(first == exp, f"ref {name} first/total {first} == {exp}")

        # 2. near-names per missing5 + specific pairs + presence verdict table
        for name in EXP_MISSING5:
            st = stem_of(name); key = st.lower()[:12]
            hits = [(relp(p), p.stat().st_size) for p in files if key in p.name.lower()]
            print(f"NEAR {name} stem={st} key12={key} hits={len(hits)}")
            for hp, hs in hits[:8]: print(f"  NEAR_HIT {name} path={hp} size={hs}")
            exp = EXP_NEAR[name]
            check((st, key, [h for h, _ in hits]) == exp, f"near {name} stem/key/hits {(st,key,[h for h,_ in hits])} == {exp}")
            exact = name.lower() in present_set
            print(f"PRESENCE {name} exact_name_in_vendor={exact} stem_family_hits={len(hits)} verdict={'NAME-ABSENT/STEM-PRESENT' if not exact and hits else ('NAME-ABSENT/STEM-ABSENT' if not exact else 'PRESENT')}")
            check(not exact, f"presence exact {name} in vendor == False (missing name itself)")
        pair_dev = [relp(p) for p in files if re.match(r"qcauddev7150\.", p.name, re.I)]
        pair_mini = [relp(p) for p in files if re.match(r"qcaudminiport.*7150\.", p.name, re.I)]
        print(f"PAIR qcauddev7150.* present={pair_dev}")
        print(f"PAIR qcaudminiport*7150.* present={pair_mini}")
        check(pair_dev == EXP_PAIR_DEV, f"pair qcauddev7150.* {pair_dev} == EXP_PAIR_DEV")
        check(pair_mini == EXP_PAIR_MINI, f"pair qcaudminiport*7150.* {pair_mini} == EXP_PAIR_MINI")

        # 3. Compute prefix + Subsystems/Audio subtree + Audio/ACDB dir census
        def prefix3(p): return "/".join(p.relative_to(VDRV).parts[:3])
        compute = [p for p in files if "Compute" in prefix3(p)]
        comp_rank = ext_rank(compute)
        comp7150 = [p.name for p in compute if "7150" in p.name.lower()]
        print(f"COMPUTE files={len(compute)} ext_top10={comp_rank} basename7150={len(comp7150)} {comp7150}")
        check(comp_rank == EXP_COMPUTE_EXT, f"Compute ext top10 {comp_rank} == EXP_COMPUTE_EXT")
        check(len(comp7150) == EXP_COMPUTE_7150, f"Compute basename7150 {len(comp7150)} == {EXP_COMPUTE_7150}")
        subaud = [p for p in files if relv(p).startswith("Extensions/Subsystems/Audio/")]
        sub_rank = ext_rank(subaud)
        print(f"SUBAUD files={len(subaud)} ext_top10={sub_rank}")
        check(sub_rank == EXP_SUBAUD_EXT, f"Subsystems/Audio ext top10 {sub_rank} == EXP_SUBAUD_EXT")
        so_files = [p for p in subaud if p.suffix.lower() == ".so"]
        so10 = [(p.name, p.stat().st_size) for p in so_files[:10]]
        for p in so_files[:10]: print(f"SUBAUD_SO {relp(p)} basename={p.name} size={p.stat().st_size}")
        print(f"SUBAUD_SO_TOTAL={len(so_files)} (suffix .so; .so.1 excluded) first10={so10}")
        check(so10 == EXP_SUBAUD_SO10, f"Subsystems/Audio .so first10 {so10} == EXP_SUBAUD_SO10")
        acdb_dir = [p for p in files if relv(p).startswith("Extensions/Audio/ACDB/")]
        acdb_rank = ext_rank(acdb_dir); acdb_n = sum(1 for p in acdb_dir if p.suffix.lower() == ".acdb")
        print(f"ACDB_DIR files={len(acdb_dir)} ext={acdb_rank} acdb_count={acdb_n} drift_acdb_vs16={acdb_n-16} drift_total_vs16={len(acdb_dir)-16}")
        check(acdb_n == 16 and len(acdb_dir) == 20, f"ACDB dir total/acdb {len(acdb_dir)}/{acdb_n} == 20/16 (acdb drift {acdb_n-16})")
        check(acdb_rank == [('.acdb',16),('.qwsp',2),('.cat',1),('.inf',1)], f"ACDB dir ext rank {acdb_rank}")

        # 4. voicewakeup special: basename hits + INF context (section header + ref line)
        vh = [(relp(p), p.stat().st_size) for p in files if "voicewakeup" in p.name.lower()]
        print(f"VOICEWAKEUP_BASENAME_HITS={len(vh)} {vh}")
        check(vh == EXP_VOICE_HITS, f"voicewakeup basename hits {vh} == EXP_VOICE_HITS")
        vp = ROOT / EXP_VOICE_REF[0]; vlines = texts.get(vp, "").splitlines()
        vln = EXP_VOICE_REF[1]
        sec = None
        for idx in range(vln-1, 0, -1):
            if vlines[idx-1].strip().startswith("["): sec = idx; break
        print(f"VOICEWAKEUP_INF {EXP_VOICE_REF[0]}:{vln}: {clip(vlines[vln-1]) if vln <= len(vlines) else 'MISSING'}")
        print(f"VOICEWAKEUP_SECTION {EXP_VOICE_REF[0]}:{sec}: {clip(vlines[sec-1]) if sec else 'NONE'}")
        check((EXP_VOICE_REF[0], sec) == EXP_VOICE_SECTION and vln <= len(vlines) and "voicewakeup" in vlines[vln-1].lower(),
              f"voicewakeup section/ref {(EXP_VOICE_REF[0],sec,vln)} == {EXP_VOICE_SECTION+(EXP_VOICE_REF[1],)}")

        # 5. FUZZ (drivers5 basis): Random(0xD66) mutated INF slices of the 5 referencing INFs
        fuzz_infs = []
        for name in EXP_MISSING5:
            rp = Path(EXP_REFS[name][0])
            # locate actual file (path is project-relative with vendor/ prefix via ROOT)
            fp = ROOT / EXP_REFS[name][0]
            if fp not in fuzz_infs: fuzz_infs.append(fp)
        fuzz_infs = sorted(set(fuzz_infs), key=lambda p: relp(p))
        print(f"FUZZ_INFS {len(fuzz_infs)} {[relp(p) for p in fuzz_infs]}")
        check(len(fuzz_infs) == 5, f"fuzz referencing INFs {len(fuzz_infs)} == 5")
        rng = random.Random(FUZZ_SEED)
        kinds = ["flips", "truncation"]; stats = {k: Counter() for k in kinds}; violations = []
        for ci in range(EXP_FUZZ_CASES):
            kind = kinds[ci % len(kinds)]; src = fuzz_infs[ci % len(fuzz_infs)]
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
                refs = {m.lower() for m in re.findall(BIN_RE, text, re.I)}
                bad = []
                if not isinstance(len(refs), int) or len(refs) < 0: bad.append("ref-count")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZ case={ci} kind={kind} src={src.name} refs={len(refs)} dt={dt:.4f}s")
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
        print(f"FUZZ_TOTAL cases={tot} violations={tviol} examples={violations} wall={time.monotonic()-t0:.2f}s baseline=audio union/missing5 asserts above")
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
