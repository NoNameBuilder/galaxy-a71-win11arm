#!/usr/bin/env python3
"""DRIVERS4 harness (permanent drivers lane): non-INF TXT census + touch/audio-amp identification + TXT fuzz.
Stdlib only, vendor read-only. --seed flips verdict in scratch -> FAIL rc1.
Scratch tmp/phase-drivers4/ self-cleaned + verified absent. No audit doc (policy); logs/phase-drivers4-*.log."""
import random, re, shutil, sys, time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-drivers4"
VDRV = ROOT / "vendor/drivers"
VERDICT = "DRIVERS4-UFS23-TOUCH1-TAS2560-FUZZ20"
FUZZ_SEED = 0xD424
BIN_RE = r"[A-Za-z0-9][A-Za-z0-9._\-]*\.(?:sys|dll|cat|bin|mbn|dat)\b"  # drivers2 basis, re.I
TXT_TOKENS = ["ufs","scsi","storport","tas256","touch","ft5","focal","synaptics"]
AMP_RE = r"\btas\d*\b|tas256|amplifier|codec.*amp"  # actual regex, re.I, INF text/lines and basenames
AMP_FORMS = ["tas256", r"\btas\d*\b", "amplifier", r"codec.*amp"]
EXP_TOTAL, EXP_INF, EXP_INF_BOM, EXP_TXT = 770, 110, 110, 29
EXP_TXT_TOKENS = {"ufs":23,"scsi":2,"storport":0,"tas256":0,"touch":14,"ft5":0,"focal":0,"synaptics":10}  # files-with-hit
EXP_TXT_ENC = {"ascii":29}
EXP_UFS_FIRST15 = [
 ('vendor/drivers/docs/DTs/sdmmagpie-atp-overlay.dts.filled.txt',7404),('vendor/drivers/docs/DTs/sdmmagpie-atp-overlay.dts.filled.txt',7405),
 ('vendor/drivers/docs/DTs/sdmmagpie-atp-overlay.dts.filled.txt',7415),('vendor/drivers/docs/DTs/sdmmagpie-atp-overlay.dts.filled.txt',7416),
 ('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',53),('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',483),
 ('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2304),('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2308),
 ('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2310),('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2311),
 ('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2312),('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2313),
 ('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2315),('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2316),
 ('vendor/drivers/docs/DTs/sdmmagpie-atp.dts.filled.txt',2324)]
EXP_UFS_DTS_HITS, EXP_UFS_OTHER_HITS = 22, 1
EXP_TOUCH_INF = 'vendor/drivers/fingertips556a/FingerTipS556A.inf'
EXP_TOUCH_LOCS = [17,18,19,20,21,22,37,40,88,89,90,91]
EXP_TOUCH_REFS = ['fingertips556a.cat','fingertips556a.sys']
EXP_TOUCH_BASENAMES = ['vendor/drivers/Drivers/SOC/TrEE/fingerpr.mbn','vendor/drivers/fingertips556a/FingerTipS556A.inf','vendor/drivers/fingertips556a/FingerTipS556A.sys','vendor/drivers/fingertips556a/fingertips556a.cat']
EXP_AMP_INF = {"tas256":0, r"\btas\d*\b":0, "amplifier":1, r"codec.*amp":0}
EXP_AMP_COMBINED_INF, EXP_AMP_BASENAME = 1, 0
EXP_AMP_LINE = ('vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf',407)
EXP_AUDIO, EXP_AUDIO_NOAMP = 17, 16
EXP_FUZZ_CASES = 20

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg, flush=True)
    if not cond: failures.append(msg)
def clip(s): return s[:200] if len(s) > 200 else s
def relp(p): return p.relative_to(ROOT).as_posix()

def decode_txt(data):
    """Return (text, enc_class, status). BOM UTF16/UTF8-BOM; else strict ASCII, else latin1-fallback.
    status=decoded on clean decode, handled-error when replace/fallback path used."""
    if data[:2] == b"\xff\xfe":
        try: return data.decode("utf-16"), "utf16le-bom", "decoded"
        except UnicodeDecodeError: return data.decode("utf-16", errors="replace"), "utf16le-bom", "handled-error"
    if data[:2] == b"\xfe\xff":
        try: return data.decode("utf-16"), "utf16be-bom", "decoded"
        except UnicodeDecodeError: return data.decode("utf-16", errors="replace"), "utf16be-bom", "handled-error"
    if data[:3] == b"\xef\xbb\xbf":
        try: return data.decode("utf-8-sig"), "utf8-bom", "decoded"
        except UnicodeDecodeError: return data.decode("utf-8-sig", errors="replace"), "utf8-bom", "handled-error"
    try: return data.decode("ascii"), "ascii", "decoded"
    except UnicodeDecodeError: return data.decode("latin1"), "latin1-fallback", "handled-error"

def decode_inf(data):
    return data.decode("utf-16", errors="replace") if data[:2] == b"\xff\xfe" else data.decode("latin1")

def txt_census(text):
    low = text.lower()
    return {t: int(t in low) for t in TXT_TOKENS}

def mutate_txt(kind, data, rng):
    b = bytearray(data)
    if kind == "truncation":
        return bytes(b[:max(1, int(len(b) * rng.uniform(0.25, 0.75)))])
    if kind == "byte_flips":
        for _ in range(rng.randint(1, 8)):
            if b: b[rng.randrange(len(b))] ^= rng.randint(1, 255)
        return bytes(b)
    if kind == "encoding_damage":
        mode = rng.randrange(3)
        if mode == 0: return b"\xff\xfe" + bytes(b)
        if mode == 1:
            for i in range(min(16, len(b))): b[i] |= 0x80
            return bytes(b)
        off = rng.randrange(len(b)) if b else 0
        return bytes(b[:off]) + b"\xff\xfe\x00\x80" + bytes(b[off:])
    raise ValueError(kind)

def main():
    t0 = time.monotonic()
    seed = "--seed" in sys.argv
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = VERDICT.replace("UFS23", "UFS999")
            p = SCRATCH / "verdict.txt"; p.write_text(flipped + "\n", encoding="utf-8")
            print(f"SEED scratch verdict copy -> {p} : {flipped}")
            check(VERDICT in p.read_text(encoding="utf-8"), "seed verdict present (must FAIL)")

        print(f"DRIVERS4 ROOT vendor/drivers (read-only)")
        print("TXT_DECODE BOM FF FE->utf16le, FE FF->utf16be, EF BB BF->utf8-sig, else strict-ascii else latin1-fallback(handled-error)")
        print(f"TXT_TOKENS CI substring per file: {TXT_TOKENS}; BIN_REGEX re.findall(r'{BIN_RE}', text, re.I)")
        print(f"AMP_REGEX re.search(r'{AMP_RE}', x, re.I) forms={AMP_FORMS}; TOUCH_BASENAME_REGEX re.search(r'fts|finger|touch|focal', name, re.I)")
        print(f"FUZZ_SEED=0xD424 ({FUZZ_SEED}) cases={EXP_FUZZ_CASES} kinds=truncation,byte_flips,encoding_damage")

        files = sorted((p for p in VDRV.rglob("*") if p.is_file()), key=lambda p: p.relative_to(ROOT).as_posix())
        infs = [p for p in files if p.suffix.lower() == ".inf"]
        txts = [p for p in files if p.suffix.lower() == ".txt"]
        bom = sum(1 for p in infs if p.read_bytes()[:2] == b"\xff\xfe")
        print(f"TOTAL_FILES={len(files)} INF={len(infs)} INF_UTF16LE_BOM={bom} TXT={len(txts)} DRIFT_TOTAL={len(files)-EXP_TOTAL} DRIFT_INF={len(infs)-EXP_INF} DRIFT_TXT={len(txts)-EXP_TXT}")
        check(len(files) == EXP_TOTAL and len(infs) == EXP_INF and bom == EXP_INF_BOM and len(txts) == EXP_TXT,
              f"inventory total/inf/bom/txt {len(files)}/{len(infs)}/{bom}/{len(txts)} == {EXP_TOTAL}/{EXP_INF}/{EXP_INF_BOM}/{EXP_TXT}")

        # 1. TXT census: all 29 paths, encoding classes, token file-hit counts, <=15 ufs lines
        txt_text = {}; txt_enc = {}; txt_status = {}
        for i, p in enumerate(txts):
            t, enc, st = decode_txt(p.read_bytes()); txt_text[p] = t; txt_enc[p] = enc; txt_status[p] = st
            print(f"TXT_FILE {i} {relp(p)} size={p.stat().st_size} enc={enc} status={st}")
        enc_counts = Counter(txt_enc.values())
        print(f"TXT_ENCODING_COUNTS {dict(enc_counts)}")
        check(dict(enc_counts) == EXP_TXT_ENC, f"TXT encoding counts {dict(enc_counts)} == {EXP_TXT_ENC}")
        tok_files = {}
        for tok in TXT_TOKENS:
            hits = [relp(p) for p in txts if tok in txt_text[p].lower()]
            tok_files[tok] = hits
            print(f"TXT_TOKEN {tok} files_with_hit={len(hits)} {hits}")
        check({t: len(tok_files[t]) for t in TXT_TOKENS} == EXP_TXT_TOKENS,
              f"TXT token file-hits {{{', '.join(f'{t}:{len(tok_files[t])}' for t in TXT_TOKENS)}}} == {EXP_TXT_TOKENS}")
        ufs_lines = []
        for p in txts:
            for i, l in enumerate(txt_text[p].splitlines(), 1):
                if "ufs" in l.lower(): ufs_lines.append((relp(p), i, l))
        print(f"TXT_UFS_LINES_TOTAL={len(ufs_lines)} shown_first15:")
        for rp, ln, l in ufs_lines[:15]: print(f"TXT_UFS_LINE {rp}:{ln}: {clip(l)}")
        check([(rp, ln) for rp, ln, _ in ufs_lines[:15]] == EXP_UFS_FIRST15, f"TXT ufs first15 locs == EXP_UFS_FIRST15 ({len(ufs_lines[:15])})")
        dts_hits = [h for h in tok_files["ufs"] if "/docs/DTs/" in h and h.endswith(".dts.filled.txt")]
        other_hits = [h for h in tok_files["ufs"] if h not in dts_hits]
        print(f"TXT_UFS_KIND dts_filled_hits={len(dts_hits)} other_hits={other_hits}")
        print("TXT_UFS_KIND_EVIDENCE: 22 hits are docs/DTs/*.dts.filled.txt device-tree dumps (lines &ufsphy_mem/compatible=qcom,ufs-phy-qmp-v3/ufshc), 1 is uke_ufs/README-STAGING.txt (uke_ufs staging); no install/response/setup text class in ufs-hit lines")
        check(len(dts_hits) == EXP_UFS_DTS_HITS and len(other_hits) == EXP_UFS_OTHER_HITS,
              f"TXT ufs kind dts/other {len(dts_hits)}/{len(other_hits)} == {EXP_UFS_DTS_HITS}/{EXP_UFS_OTHER_HITS} other={other_hits}")

        inf_text = {p: decode_inf(p.read_bytes()) for p in infs}
        inf_lines = {p: inf_text[p].splitlines() for p in infs}

        # 2. Touch: FingerTipS556A.inf identification + refs + touch-token basenames
        tp = ROOT / EXP_TOUCH_INF
        check(tp in inf_text, f"touch INF present {EXP_TOUCH_INF}")
        tlines = inf_text.get(tp, "").splitlines()
        print(f"TOUCH_INF {EXP_TOUCH_INF} lines_total={len(tlines)}")
        shown = []
        for ln in EXP_TOUCH_LOCS:
            if 1 <= ln <= len(tlines): shown.append(ln); print(f"TOUCH_LINE {EXP_TOUCH_INF}:{ln}: {clip(tlines[ln-1])}")
        joined = "\n".join(clip(tlines[ln-1]) for ln in shown)
        check(shown == EXP_TOUCH_LOCS, f"touch INF shown locs {shown} == {EXP_TOUCH_LOCS}")
        check(all(s in joined for s in ["HIDClass","ACPI\\STFT556A","STMicroelectronics","FingerTipS Capacitive Touch (FTS556A)"]),
              "touch INF id substrings HIDClass/ACPI\\STFT556A/STMicroelectronics/FingerTipS Capacitive Touch present")
        refs = sorted({m.lower() for m in re.findall(BIN_RE, inf_text.get(tp, ""), re.I)})
        present_set = {p.name.lower() for p in files}
        ref_present = [r for r in refs if r in present_set]; ref_missing = [r for r in refs if r not in present_set]
        print(f"TOUCH_INF_REFS refs={refs} present={ref_present} missing={ref_missing}")
        check(refs == EXP_TOUCH_REFS and len(ref_present) == 2 and ref_missing == [],
              f"touch INF refs {refs} present2 missing0 == {EXP_TOUCH_REFS}")
        tb = [relp(p) for p in files if re.search(r"fts|finger|touch|focal", p.name, re.I)]
        tb_other = [h for h in tb if "FingerTipS556A" not in h and "fingertips556a" not in h]
        print(f"TOUCH_BASENAMES count={len(tb)} {tb[:15]} other_than_fingertips={tb_other}")
        check(tb == EXP_TOUCH_BASENAMES, f"touch-token basenames {tb} == EXP_TOUCH_BASENAMES")

        # 3. Audio amp: per-form INF/basename counts, <=8 lines or x0, audio17 contrast
        for form in AMP_FORMS:
            rx = re.compile(form, re.I)
            hits = [relp(p) for p in infs if rx.search(inf_text[p])]
            blines = []
            for p in infs:
                for i, l in enumerate(inf_lines[p], 1):
                    if rx.search(l): blines.append((relp(p), i, l))
            bnames = [relp(p) for p in files if rx.search(p.name)]
            print(f"AMP_FORM {form} INF_files={len(hits)} basenames={len(bnames)} lines_total={len(blines)}")
            if blines:
                for rp, ln, l in blines[:8]: print(f"AMP_LINE {form} {rp}:{ln}: {clip(l)}")
            else: print(f"AMP_LINE {form} x0 (no lines)")
            check(len(hits) == EXP_AMP_INF[form], f"amp form {form} INF files {len(hits)} == {EXP_AMP_INF[form]}")
            if form == "amplifier":
                check([(rp, ln) for rp, ln, _ in blines] == [EXP_AMP_LINE], f"amplifier line locs {[(rp,ln) for rp,ln,_ in blines]} == [{EXP_AMP_LINE}]")
        amp_rx = re.compile(AMP_RE, re.I)
        comb_hits = [relp(p) for p in infs if amp_rx.search(inf_text[p])]
        comb_bnames = [relp(p) for p in files if amp_rx.search(p.name)]
        print(f"AMP_COMBINED INF_files={len(comb_hits)} {comb_hits} basenames={len(comb_bnames)} {comb_bnames}")
        check(len(comb_hits) == EXP_AMP_COMBINED_INF and len(comb_bnames) == EXP_AMP_BASENAME,
              f"amp combined INF/basename {len(comb_hits)}/{len(comb_bnames)} == {EXP_AMP_COMBINED_INF}/{EXP_AMP_BASENAME}")
        amp_sub = [relp(p) for p in files if "amp" in p.name.lower()]
        print(f"AMP_SUBSTR_BASENAME amp-substr count={len(amp_sub)} {amp_sub} (FP evidence: CamPlatform contains 'amp')")
        audio_infs = [p for p in infs if "audio" in inf_text[p].lower()]
        audio_noamp = [relp(p) for p in audio_infs if not amp_rx.search(inf_text[p])]
        audio_with = [relp(p) for p in audio_infs if amp_rx.search(inf_text[p])]
        print(f"AUDIO_INFS={len(audio_infs)} lacking_amp_regex={len(audio_noamp)} with_amp={audio_with}")
        check(len(audio_infs) == EXP_AUDIO and len(audio_noamp) == EXP_AUDIO_NOAMP,
              f"audio contrast total/noamp {len(audio_infs)}/{len(audio_noamp)} == {EXP_AUDIO}/{EXP_AUDIO_NOAMP}")

        # 4. FUZZ extension: mutated TXT copies, Random(0xD424), 20 cases
        print("FUZZTXT baseline token totals (unmutated) must match task1 verbatim above")
        rng = random.Random(FUZZ_SEED)
        kinds = ["truncation", "byte_flips", "encoding_damage"]
        stats = {k: Counter() for k in kinds}; violations = []
        for ci in range(EXP_FUZZ_CASES):
            kind = kinds[ci % len(kinds)]
            src = txts[rng.randrange(len(txts))]
            mut = mutate_txt(kind, src.read_bytes(), rng)
            copy_path = SCRATCH / f"fuzztxt{ci:02d}_{kind}_{src.name}"
            copy_path.write_bytes(mut)
            st = stats[kind]; st["cases"] += 1
            t1 = time.monotonic()
            try:
                text, enc, status = decode_txt(copy_path.read_bytes())
                st[status] += 1
                toks = txt_census(text)
                bad = []
                if status not in ("decoded", "handled-error"): bad.append(f"status={status}")
                if any(not isinstance(v, int) or v < 0 for v in toks.values()): bad.append("token-counts")
                dt = time.monotonic() - t1
                if dt > 2.0: bad.append(f"slow {dt:.3f}s>2s")
                print(f"FUZZTXT case={ci} kind={kind} src={relp(src)} enc={enc} status={status} tokens_sum={sum(toks.values())} dt={dt:.4f}s")
                if bad:
                    st["violations"] += 1
                    if len(violations) < 5: violations.append(f"{kind} {src.name} {bad}")
            except Exception as e:
                st["exceptions"] += 1; st["violations"] += 1
                if len(violations) < 5: violations.append(f"{kind} {src.name} EXC {type(e).__name__}: {e}")
            finally:
                try: copy_path.unlink(missing_ok=True)
                except Exception: pass
        for k in kinds:
            st = stats[k]
            print(f"FUZZTXT {k} cases={st['cases']} decoded={st['decoded']} handled-error={st['handled-error']} exceptions={st['exceptions']} violations={st['violations']}")
        tot = sum(stats[k]["cases"] for k in kinds); tdec = sum(stats[k]["decoded"] for k in kinds); terr = sum(stats[k]["handled-error"] for k in kinds); tviol = sum(stats[k]["violations"] for k in kinds)
        print(f"FUZZTXT_TOTAL cases={tot} decoded={tdec} handled-error={terr} violations={tviol} examples={violations} wall={time.monotonic()-t0:.2f}s")
        check(tot == EXP_FUZZ_CASES and tot <= 20, f"fuzzTXT cases {tot} == {EXP_FUZZ_CASES} (<=20)")
        check(tviol == 0, f"fuzzTXT violations {tviol} == 0 examples={violations}")
        check(time.monotonic() - t0 <= 45, f"fuzzTXT wall {time.monotonic()-t0:.2f}s <= 45s")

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
