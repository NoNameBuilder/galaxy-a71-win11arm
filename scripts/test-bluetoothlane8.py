#!/usr/bin/env python3
"""BLUETOOTHLANE8 harness: absent-13 table + SoC sentence + contexts + version sets + fuzz (stdlib).

Basis quoted from lane7 (scripts/test-bluetoothlane7.py): lane6-basis runs A>=6/U>=4 containing
.bin|.tlv (CI) in qcbtfmuart7150.sys x36, distinct19 case-sensitive, present6 crnv11/20/21.bin+
crbtfw11/20/21.tlv, absent13; context class lane2/5 basis (window A>=6/U>=4 runs, format%-tokens >
path-sep > plain) here capped first-4 window runs/name-form (lane6 used first-6: crbtfw30-U class
differs plain-vs-format by cap, stated). Version suffix: stem (before '.') minus family prefix crnv/crbtfw.
SoC tokens: per-token CI substring counts re.findall(tok, run, re.I) non-overlapping.
Seed: --seed flips distinct19 expectation 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane8/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane8"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE8-SYSOK-DIST19-ABSENT13-SOC72-FMTBOTH3-FUZZ15"
SOC = "SoC_INIT. Can't find the board id's nvm file, Open the dafault .bin file"
PRESENT6 = {"crnv11.bin", "crnv20.bin", "crnv21.bin", "crbtfw11.tlv", "crbtfw20.tlv", "crbtfw21.tlv"}
# absent name -> [(form,offset,ctxclass)]; contexts first-4 window runs (A>=6/U>=4, start-in +-64)
ABSENT_TABLE = [
    (SOC, [("A", 0x4b0c0, "format")]),
    ("crbtfw10.tlv", [("U", 0x4b4c8, "format"), ("A", 0x4b5a0, "format")]),
    ("crbtfw30.tlv", [("U", 0x4b548, "plain"), ("A", 0x4b5e0, "plain")]),
    ("crbtfw32.tlv", [("U", 0x4b568, "format"), ("A", 0x4b5f0, "plain")]),
    ("crbtnv10.bin", [("U", 0x4af68, "plain"), ("A", 0x4b120, "plain")]),
    ("crnv30.bin", [("U", 0x4b078, "plain"), ("A", 0x4b160, "plain")]),
    ("crnv32.bin", [("U", 0x4b090, "format"), ("A", 0x4b170, "plain")]),
    ("crnv32u.bin", [("U", 0x4af50, "format"), ("A", 0x4b110, "plain")]),
    ("nvm_tlv_3.0.bin", [("U", 0x4a9e0, "format"), ("A", 0x4ad58, "format")]),
    ("nvm_tlv_3.2.bin", [("U", 0x4acf0, "plain"), ("A", 0x4ad10, "format")]),
    ("qcromebtfw_21.bin", [("U", 0x51300, "plain")]),
    ("rampatch_tlv_3.0.tlv", [("U", 0x4a848, "format"), ("A", 0x4ac70, "format")]),
    ("rampatch_tlv_3.2.tlv", [("U", 0x4b268, "plain"), ("A", 0x4b298, "format")]),
]
BOTH_FORMAT = ["crbtfw10.tlv", "nvm_tlv_3.0.bin", "rampatch_tlv_3.0.tlv"]
SL_LO, SL_HI = 0x4a000, 0x52000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def extractor(data):
    return [r for r in allruns(data) if re.search(r"\.bin|\.tlv", r[3], re.I)]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); runs = allruns(sd); sel = [r for r in runs if re.search(r"\.bin|\.tlv", r[3], re.I)]
    assert len(sel) == 36, "lane6/7-basis runs x36 reproduced"
    distinct = sorted({t for _, _, _, t in sel})
    exp_d = 20 if flip_first else 19
    assert len(distinct) == exp_d, f"distinct x{exp_d} (baseline x19; seed flips to 20)"
    absent = [t for t in distinct if t not in PRESENT6]
    assert len(absent) == 13, "absent13 exact"
    print(f"TASK1 distinct x{len(distinct)} MATCH lane7 (no drift); full set {distinct}")
    # Task 1/3: absent13 table + contexts <=4
    print("TASK1/3 absent13 per-name offsets/forms + first-hit +-64B context (first4 runs) class format(%toks)>path>plain:")
    fmt_re = re.compile(r"%[-+0-9.]*[A-Za-z%]")
    both_fmt = []
    for nm, hits in ABSENT_TABLE:
        assert nm in absent, f"absent row {nm[:40]}"
        got = [(enc, s) for s, _, enc, t in sel if t == nm]
        assert sorted(got) == sorted((f, o) for f, o, _ in hits), f"{nm} offsets/forms exact"
        classes = {}
        for form, off, want_cls in hits:
            win = [r for r in runs if off - 64 <= r[0] <= off + 64][:4]
            toks = [tok for r in win for tok in fmt_re.findall(r[3])]
            cls = "format" if any(fmt_re.search(r[3]) for r in win) else (
                "path" if any("/" in r[3] or "\\" in r[3] for r in win) else "plain")
            assert cls == want_cls, f"{nm} {form}@{hex(off)} ctx class {want_cls} (cap4)"
            classes[form] = cls
            print(f"  ABSENT {nm!r} {form}@{hex(off)} class={cls} pct-tokens={toks} windowx{len(win)}")
        forms = sorted(classes)
        pairing = "both" if forms == ["A", "U"] else ("A-only" if forms == ["A"] else "U-only")
        if pairing == "both" and set(classes.values()) == {"format"}:
            both_fmt.append(nm); print(f"    -> pairing=both BOTH-FORMAT")
        else:
            print(f"    -> pairing={pairing} classes={classes}")
    assert sorted(both_fmt) == sorted(BOTH_FORMAT), "both-forms-format names x3 exact"
    print(f"  BOTH-FORMS-FORMAT names x{len(both_fmt)}: {sorted(both_fmt)}")
    # Task 2: SoC sentence
    print("TASK2 SoC sentence maximal ASCII run (full verbatim <=300c stated):")
    soc_runs = [r for r in sel if r[3].startswith("SoC_INIT")]
    assert len(soc_runs) == 1 and soc_runs[0][2] == "A" and soc_runs[0][3] == SOC
    s, e, _, txt = soc_runs[0]
    assert e - s == len(txt) == 72 and s == 0x4b0c0, "SoC run offset/length exact"
    print(f"  SOC A@{hex(s)}..{hex(e)} len={len(txt)} text={txt!r}")
    toks = {}
    for tok in ["SM7150", "Snapdragon", "Qualcomm", "WCN", "Adreno", "SoC"]:
        toks[tok] = len(re.findall(tok, txt, re.I))
    assert toks == {"SM7150": 0, "Snapdragon": 0, "Qualcomm": 0, "WCN": 0, "Adreno": 0, "SoC": 1}, "SoC token counts exact"
    print(f"  SOC tokens CI-substring counts (regex re.findall(tok,text,re.I)): {toks}")
    # Task 4: version sets
    print("TASK4 version sets: suffix = stem(before '.') minus family prefix crnv/crbtfw")
    def suffixes(fam, names):
        out = []
        for n in names:
            stem = n.split(".")[0]
            if stem.startswith(fam): out.append(stem[len(fam):])
        return sorted(out)
    crnv_d = [t for t in distinct if t.startswith("crnv")]
    crbtfw_d = [t for t in distinct if t.startswith("crbtfw")]
    crnv_pres, crnv_abs = suffixes("crnv", [t for t in crnv_d if t in PRESENT6]), suffixes("crnv", [t for t in crnv_d if t not in PRESENT6])
    crb_pres, crb_abs = suffixes("crbtfw", [t for t in crbtfw_d if t in PRESENT6]), suffixes("crbtfw", [t for t in crbtfw_d if t not in PRESENT6])
    assert crnv_pres == ["11", "20", "21"] and crnv_abs == ["30", "32", "32u"], "crnv suffix sets exact"
    assert crb_pres == ["11", "20", "21"] and crb_abs == ["10", "30", "32"], "crbtfw suffix sets exact"
    print(f"  VER crnv present={crnv_pres} absent={crnv_abs}; crbtfw present={crb_pres} absent={crb_abs} (crbtnv10.bin separate family, not in crnv set)")
    pat = [t for t in distinct if re.search(r"3\.[02]", t)]
    assert pat == ["nvm_tlv_3.0.bin", "nvm_tlv_3.2.bin", "rampatch_tlv_3.0.tlv", "rampatch_tlv_3.2.tlv"], "3.[02] names x4 exact"
    print(f"  VER names matching regex 3\\.[02] x{len(pat)}: {pat}")
    # Task 5: fuzz near absent offsets on sys slice
    print(f"TASK5 FUZZ rng=random.Random(0xB18) sys slice[{hex(SL_LO)}:{hex(SL_HI)}] flips/trunc near absent offsets x15 -> lane6 extractor")
    sl = sd[SL_LO:SL_HI]
    base_sel = extractor(sl)
    assert len({t for _, _, _, t in base_sel}) == 19 and len(base_sel) == 36, "slice baseline distinct19/occ36 verbatim"
    rng = random.Random(0xB18); cases = []
    absent_offs = [o for _, hits in ABSENT_TABLE for _, o, _ in hits]
    for i in range(15):
        center = rng.choice(absent_offs)
        if i % 2 == 0:  # truncation near absent offset (within slice coords)
            cut = max(100, min(len(sl) - 100, (center - SL_LO) + rng.randrange(-512, 513)))
            cases.append((f"slice-trunc{i}@{hex(SL_LO+cut)}", sl[:cut]))
        else:
            m = bytearray(sl)
            for _ in range(rng.randrange(1, 5)):
                pos = max(0, min(len(m) - 1, (center - SL_LO) + rng.randrange(-512, 513)))
                m[pos] ^= rng.randrange(1, 256)
            cases.append((f"slice-flip{i}near@{hex(center)}", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        r = extractor(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and len(r) <= 36 + 5 and len({x[3] for x in r}) <= 19 + 5, f"fuzz {nm} bounded<=base+5"
        print(f"  FUZZ {nm} len={len(data)} occ->{len(r)}(base36) distinct->{len({x[3] for x in r})}(base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline slice reproduces distinct19/occ36 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; absent13 both-fmt3 (crbtfw10,nvm_tlv_3.0,rampatch3.0)")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: distinct19 expectation 19->20\n")
            check_live(flip_first=True)  # must FAIL at Task1 distinct assert
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
