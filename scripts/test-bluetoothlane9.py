#!/usr/bin/env python3
"""BLUETOOTHLANE9 harness: +-512B window around SoC run + 6 format-name runs + dafault + fuzz (stdlib).

Basis quoted from lane8 (scripts/test-bluetoothlane8.py): lane6-basis runs A>=6/U>=4 containing
.bin|.tlv (CI) in qcbtfmuart7150.sys x36 distinct19; SoC run A@0x4b0c0 len72 `SoC_INIT...dafault...`;
context/format placeholder regex %[-+0-9.]*[A-Za-z%] (lane2/6 basis). Window method: maximal
A>=6/U>=4 runs OVERLAPPING [0x4b0c0-512,0x4b0c0+512) i.e. start<HI and end>LO, offset-sorted.
Neighbors: runs whose START lies in [SOC-128,SOC+128] or [SOCend-128,SOCend+128] (deduplicated).
dafault/default: CI byte-substring counts in lowered sys bytes (A=tok bytes, U=tok utf16le bytes),
offsets overlapping step-1 find. Seed: --seed flips window-total expectation 37->38 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane9/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane9"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE9-SYSOK-SOC72NODRIFT-WIN37-FMT6NAMEONLY-DAFAULT1-FUZZ15"
SOC_OFF = 0x4B0C0
SOC = "SoC_INIT. Can't find the board id's nvm file, Open the dafault .bin file"
LO, HI = SOC_OFF - 512, SOC_OFF + 512
PRESENT6 = {"crnv11.bin", "crnv20.bin", "crnv21.bin", "crbtfw11.tlv", "crbtfw20.tlv", "crbtfw21.tlv"}
WINDOW37 = [  # (start,end,form,text) maximal runs overlapping [LO,HI), offset-sorted
    (0x4AEB8, 0x4AEDF, "A", "use the default BT addr in the NVM file"),
    (0x4AEE8, 0x4AEF2, "A", "SetFTMMode"),
    (0x4AEF8, 0x4AF13, "A", "+FdoDevDownLoadNVM_cherokee"),
    (0x4AF18, 0x4AF2B, "A", "NVM file path = %ws"),
    (0x4AF30, 0x4AF4A, "A", "FdoDevDownLoadNVM_cherokee"),
    (0x4AF50, 0x4AF66, "U", "crnv32u.bin"),
    (0x4AF68, 0x4AF80, "U", "crbtnv10.bin"),
    (0x4AF88, 0x4AF9C, "U", "crnv11.bin"),
    (0x4AFA0, 0x4AFB4, "U", "crnv20.bin"),
    (0x4AFB8, 0x4AFCC, "U", "crnv21.b3c"),
    (0x4AFD0, 0x4AFE4, "U", "crnv21.b44"),
    (0x4AFE8, 0x4AFFC, "U", "crnv21.b45"),
    (0x4B000, 0x4B014, "U", "crnv21.b46"),
    (0x4B018, 0x4B02C, "U", "crnv21.b47"),
    (0x4B030, 0x4B044, "U", "crnv21.b71"),
    (0x4B048, 0x4B05C, "U", "crnv21.bin"),
    (0x4B060, 0x4B074, "U", "crnv21.104"),
    (0x4B078, 0x4B08C, "U", "crnv30.bin"),
    (0x4B090, 0x4B0A4, "U", "crnv32.bin"),
    (0x4B0A8, 0x4B0BC, "A", "Nvm file path is %wZ"),
    (0x4B0C0, 0x4B108, "A", SOC),
    (0x4B110, 0x4B11B, "A", "crnv32u.bin"),
    (0x4B120, 0x4B12C, "A", "crbtnv10.bin"),
    (0x4B130, 0x4B13A, "A", "crnv11.bin"),
    (0x4B140, 0x4B14A, "A", "crnv20.bin"),
    (0x4B150, 0x4B15A, "A", "crnv21.bin"),
    (0x4B160, 0x4B16A, "A", "crnv30.bin"),
    (0x4B170, 0x4B17A, "A", "crnv32.bin"),
    (0x4B180, 0x4B198, "A", "NVM TLV include BT TAG! "),
    (0x4B1A0, 0x4B1C3, "A", "NVM TLV include BT TAG and FM TAG! "),
    (0x4B1C8, 0x4B204, "A", "Registry/Randomly generate BT address 0x[%x %x %x %x %x %x]."),
    (0x4B208, 0x4B220, "A", "NVM TLV include FM TAG! "),
    (0x4B228, 0x4B242, "A", "Unknow TAG type and exit! "),
    (0x4B248, 0x4B266, "A", "+FdoDevDownLoadPatch_rome_0302"),
    (0x4B268, 0x4B290, "U", "rampatch_tlv_3.2.tlv"),
    (0x4B298, 0x4B2AC, "A", "rampatch_tlv_3.2.tlv"),
    (0x4B2B0, 0x4B2CA, "A", "The file is not patch file")]
FMT6 = [  # (name,form,offset) maximal run containing each hit
    ("crbtfw10.tlv", "U", 0x4B4C8), ("crbtfw10.tlv", "A", 0x4B5A0),
    ("nvm_tlv_3.0.bin", "U", 0x4A9E0), ("nvm_tlv_3.0.bin", "A", 0x4AD58),
    ("rampatch_tlv_3.0.tlv", "U", 0x4A848), ("rampatch_tlv_3.0.tlv", "A", 0x4AC70)]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def window_census(data):
    rs = allruns(data)
    return (len(rs), sum(1 for r in rs if r[2] == "A"), sum(1 for r in rs if r[2] == "U"),
            sum(1 for r in rs if re.search(r"\.bin|\.tlv", r[3], re.I)),
            sum(1 for r in rs if "%" in r[3]),
            sum(1 for r in rs if "nvm" in r[3].lower()))
def find_all(data, pat):
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); runs = allruns(sd)
    sel = [r for r in runs if re.search(r"\.bin|\.tlv", r[3], re.I)]
    distinct = sorted({t for _, _, _, t in sel})
    assert len(sel) == 36 and len(distinct) == 19, "distinct19/occ36 lane7-8 MATCH (drift headline if FAIL)"
    absent = [t for t in distinct if t not in PRESENT6]
    assert len(absent) == 13, "absent13 reproduced"
    print(f"TASK1 distinct x{len(distinct)} MATCH lane7-8 (no drift); absent13 reproduced")
    soc = [r for r in runs if r[0] == SOC_OFF and r[2] == "A"]
    assert len(soc) == 1, "maximal ASCII run at 0x4b0c0 x1"
    s, e, _, txt = soc[0]
    assert txt == SOC and e - s == 72, "SoC run verbatim/len72 MATCH lane8 token (NO drift incl 'dafault' spelling)"
    print(f"TASK1 SoC run A@{hex(s)} len={e-s} verbatim MATCH lane8 (no drift): {txt!r}")
    # Task 2: window census
    print(f"TASK2 window [{hex(LO)},{hex(HI)}) maximal A>=6/U>=4 runs overlapping window (start<HI,end>LO), offset-sorted:")
    win = [r for r in runs if r[0] < HI and r[1] > LO]
    exp_n = 38 if flip_first else 37
    assert len(win) == exp_n, f"window runs x{exp_n} (baseline x37; seed flips to 38)"
    assert win == WINDOW37, "window37 table exact (offset/end/form/text)"
    cnt = Counter(enc for _, _, enc, _ in win)
    assert dict(cnt) == {"A": 22, "U": 15}, "window per-form A22/U15 exact"
    c_bin = sum(1 for r in win if re.search(r"\.bin|\.tlv", r[3], re.I))
    c_pct = sum(1 for r in win if "%" in r[3])
    c_nvm = sum(1 for r in win if "nvm" in r[3].lower())
    assert (c_bin, c_pct, c_nvm) == (17, 3, 9), "window classes bin/tlv17 pct3 nvm9 exact"
    for idx, (s2, e2, enc, t) in enumerate(win[:20]):
        print(f"  WIN[{idx}] @{hex(s2)}..{hex(e2)} {enc} {t!r}")
    print(f"  WIN rows 20-36 (log full table asserted exact above): {win[20][2:]} ... total x{len(win)}")
    print(f"  WIN counts total={len(win)} A={cnt['A']} U={cnt['U']} contains-.bin|.tlv={c_bin} contains-%={c_pct} contains-nvm(CI)={c_nvm}")
    nb = [r for r in runs if (SOC_OFF - 128 <= r[0] <= SOC_OFF + 128) or (e - 128 <= r[0] <= e + 128)]
    assert len(nb) == 14, "neighbor runs x14 exact"
    print(f"  NEIGHBORS +-128B of sentence start/end (start-in windows, x{len(nb)}) first6 verbatim:")
    for s2, e2, enc, t in nb[:6]: print(f"    NB @{hex(s2)} {enc} {t!r}")
    print(f"  NB immediate each side of SoC: prev 'Nvm file path is %wZ' A@0x4b0a8; next 'crnv32u.bin' A@0x4b110")
    # Task 3: format-name full runs (6)
    print("TASK3 format-name maximal runs (<=160c stated; all <=40c): placeholders regex %[-+0-9.]*[A-Za-z%] per run")
    fmt_re = re.compile(r"%[-+0-9.]*[A-Za-z%]")
    for nm, form, off in FMT6:
        hits = [r for r in runs if r[0] == off and r[2] == form and nm in r[3]]
        assert len(hits) == 1, f"{nm} {form} hit@{hex(off)} x1"
        s2, e2, _, t = hits[0]
        ph = fmt_re.findall(t)
        assert t == nm and ph == [], f"{nm} {form} run==name-only placeholders[] exact"
        print(f"  FMT6 {nm} {form}@{hex(s2)}..{hex(e2)} run==name-only=YES placeholders={ph} text={t[:160]!r}")
    print("  FMT6 table: all 6 runs name-only (no placeholders in run text; lane8 format-class came from +-64B neighbors)")
    # Task 4: dafault/default
    print("TASK4 dafault/default CI byte-substring in lowered sys bytes (A=tok bytes, U=tok utf16le in lowered), overlapping offsets:")
    low = sd.lower()
    for tok, wa, wu in [("dafault", [0x4B0F7], []),
                        ("default", [0x455C0, 0x45603, 0x482C0, 0x4A570, 0x4A780, 0x4AEC0, 0x59413], [0x477B0])]:
        oa = find_all(low, tok.encode()); ou = find_all(low, tok.encode("utf-16le"))
        assert oa == wa and ou == wu, f"{tok} offsets exact A{wa} U{wu}"
        print(f"  TOK {tok} A-form count={len(oa)} offsets={[hex(x) for x in oa[:5]]} U-form count={len(ou)} offsets={[hex(x) for x in ou]}")
    print("  TOK contrast: typo 'dafault' x1 A-only @0x4b0f7 inside SoC run; 'default' x7 A + x1 U elsewhere")
    # Task 5: fuzz on window slice
    print("TASK5 FUZZ rng=random.Random(0xB19) mutated window-slice copies x15 (8 trunc + 7 flip) -> window run-census extractor")
    buf = sd[LO:HI]
    base = window_census(buf)
    assert base == (37, 22, 15, 17, 3, 9), f"slice baseline reproduces Task2 counts verbatim {base}"
    rng = random.Random(0xB19); cases = []
    for i in range(8):
        cut = rng.randrange(100, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(7):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}", bytes(m)))
    assert len(cases) == 15
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = window_census(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and all(c[k] <= base[k] + 5 for k in range(6)), f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} census->{c} (base{base}) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline slice reproduces Task2 window counts (37,A22,U15,bin17,pct3,nvm9) verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; window37 A22/U15 bin17 pct3 nvm9, fmt6 name-only")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: window-total expectation 37->38\n")
            check_live(flip_first=True)  # must FAIL at Task2 window assert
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
