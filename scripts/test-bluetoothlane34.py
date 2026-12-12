#!/usr/bin/env python3
"""BLUETOOTHLANE34 harness: [coex] mid-tail [0x59000,0x593e0) rows + STOP->tail gaps + fuzz (stdlib).

Basis quoted from lane33 (scripts/test-bluetoothlane33.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys (offsets asserted lane29-33);
placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis). Methods: mid-tail = [coex] row START in
[0x59000,0x593e0) half-open; STOP->tail sequence = [coex] starts in [0x59018,0x593e0] inclusive
endpoints; gaps = consecutive start diffs. Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane34/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane34"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE34-SYSOK-COEX19-MID5-GAP720-FUZZ12"
MID5 = [
    (0x59018, 41, "[coex]********ATH_PAL_IOCTL_DEVICE_STOP ,"),
    (0x59048, 49, "[coex]**********ATH_PAL_IOCTL_DEVICE_CHANNEL = %d"),
    (0x59080, 36, "[coex]**********RestoreCoexSendData."),
    (0x590A8, 53, "[coex]*************enter fun HandleBluetoothHciEvent "),
    (0x59110, 69, "[coex]*************HandleBluetoothHciEvent cmd._oid = 0 return false ")]
SEQ6_GAPS = [48, 56, 40, 104, 720]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: re-derive 19 offsets
    print("TASK1 re-derive [coex]x19 offsets whole sys (drift headline count/offsets):")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane33 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets MATCH lane33 (no drift)")
    # Task 2: mid-tail set
    print("TASK2 mid-tail set: [coex] rows START in [0x59000,0x593e0) — ALL FULL verbatim + Handle membership:")
    mid = [r for r in coex if 0x59000 <= r[0] < 0x593E0]
    assert mid == MID5, "mid5 table exact"
    memb = {s: ("HandleBluetoothHciEvent" in t) for s, _, t in mid}
    assert memb.get(0x590A8) and memb.get(0x59110), "Handle enter/token rows membership YES/YES plainly"
    for s, ln, t in mid:
        print(f"  MID @{hex(s)} len={ln} handleCS={'Y' if 'HandleBluetoothHciEvent' in t else 'n'} {t!r}")
    print(f"  MID count={len(mid)} offsets {[hex(s) for s, _, _ in mid]}; Handle rows membership enter=YES token=YES plainly")
    # Task 3: STOP->tail gaps
    print("TASK3 gaps STOP->tail: [coex] starts in [0x59018,0x593e0] incl endpoints — consecutive diffs + largest pair:")
    seq = [s for s, _, _ in coex if 0x59018 <= s <= 0x593E0]
    assert seq == [0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0], "seq6 starts exact (STOP + mid5-tailpart + tail-first)"
    gaps = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
    assert gaps == SEQ6_GAPS, "seq gaps exact"
    mi = gaps.index(max(gaps))
    assert max(gaps) == 720 and (seq[mi], seq[mi + 1]) == (0x59110, 0x593E0), "largest gap 720 @0x59110->0x593e0 exact"
    print(f"  GAPS seq={[hex(x) for x in seq]} diffs={gaps}; largest={max(gaps)}B between {hex(seq[mi])} -> {hex(seq[mi+1])}")
    # Task 4: mid-tail % rows
    print("TASK4 mid-tail '%' rows: count + texts verbatim (<=3) + placeholder tokens (lane23 wide regex):")
    pct = [(s, ln, t) for s, ln, t in mid if "%" in t]
    assert len(pct) == 1 and pct[0][0] == 0x59048, "mid-tail % rows x1 (@0x59048 CHANNEL) exact"
    ph = PH_RE.findall(pct[0][2])
    assert ph == ["%d"], "placeholders [%d] exact"
    for s, ln, t in pct:
        print(f"  PCT @{hex(s)} len={ln} placeholders={ph} {t!r}")
    print(f"  PCT count={len(pct)} (CHANNEL row only); placeholders={ph}")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB3E) mutated big-slice copies x12 (6 trunc + 6 flip in [coex] bytes) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base} (task5 baseline coex19)"
    rng = random.Random(0xB3E); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}incoex", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; mid5, gaps largest720, pct x1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: coex-count expectation 19->20\n")
            check_live(flip_first=True)  # must FAIL at Task1 coex assert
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
