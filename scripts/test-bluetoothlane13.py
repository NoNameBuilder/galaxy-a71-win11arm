#!/usr/bin/env python3
"""BLUETOOTHLANE13 harness: cherokee Download-8 full texts + remaining-14 + length census + fuzz (stdlib).

Basis quoted from lane12 (scripts/test-bluetoothlane12.py): cherokee maximal A>=6/U>=4 runs containing
'cherokee' CI x39 (U x0), distinct39 singleton, Download-class x8 ('download' in lower over cherokee
runs), first25 offset-order logged lane12. Ordering basis here: offset-sorted cherokee runs;
remaining-14 = positions 26-39 (1-based) in that order. Prefix method: prefix-string = text before
first CI 'cherokee' occurrence (lower().find); coarse class empty->cherokee-initial, startswith
'write '->write, startswith 'slimbus_'->slimbus, else other. Length ties ordered (len,offset).
Seed: --seed flips cherokee-total expectation 39->40 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane13/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane13"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE13-SYSOK-CHER39-DL8-REM14-LENCEN-FUZZ12"
CHER39 = [  # (offset, len, text) offset-sorted cherokee A-runs x39
    (0x44A90, 77, "Cherokee Pin Connectivity command complete, status = 0x%x, intefaceID = 0x%x."),
    (0x49328, 72, "GPIO Connection, For 10.5.1, don't store the GPIO resource for cherokee."),
    (0x4AB78, 34, "+FdoDevConfigHighBaudRate_cherokee"),
    (0x4ABC0, 33, "FdoDevConfigHighBaudRate_cherokee"),
    (0x4ABE8, 34, "-FdoDevConfigHighBaudRate_cherokee"),
    (0x4AEF8, 27, "+FdoDevDownLoadNVM_cherokee"),
    (0x4AF30, 26, "FdoDevDownLoadNVM_cherokee"),
    (0x4B470, 29, "+FdoDevDownLoadPatch_cherokee"),
    (0x4B4A8, 28, "FdoDevDownLoadPatch_cherokee"),
    (0x4B600, 45, "Do not skip events in cherokee patch download"),
    (0x4B630, 38, "Skip events in cherokee patch download"),
    (0x4B658, 41, "Skip one event in cherokee patch download"),
    (0x4B688, 29, "-FdoDevDownLoadPatch_cherokee"),
    (0x4B6C8, 17, "PowerDownCherokee"),
    (0x4B728, 13, "ResetCherokee"),
    (0x4B878, 38, "Reset cherokee: count=%d status=0x%x ."),
    (0x4BA38, 18, "It is cherokee 1.0"), (0x4BA50, 18, "It is cherokee 1.1"),
    (0x4BA68, 18, "It is cherokee 2.0"), (0x4BA80, 18, "It is cherokee 2.1"),
    (0x4BA98, 18, "It is cherokee 3.0"), (0x4BAB0, 18, "It is cherokee 3.2"),
    (0x51808, 33, "Cherokee_SlimBusQueryInterface ++"),
    (0x51858, 30, "Cherokee_SlimBusQueryInterface"),
    (0x51A90, 67, "write cherokee register multiple channel setting failed, status=%x "),
    (0x51B38, 59, "write cherokee register hw auto recovery failed, status=%x "),
    (0x51BC0, 54, "write cherokee register enable port failed, status=%x "),
    (0x51F48, 29, "Cherokee_SlimBusAudioStart ++"),
    (0x51F90, 26, "Cherokee_SlimBusAudioStart"),
    (0x52228, 29, "Cherokee_SlimBusAudioStart --"),
    (0x52248, 28, "Cherokee_SlimBusAudioStop ++"),
    (0x52298, 25, "Cherokee_SlimBusAudioStop"),
    (0x52860, 28, "Cherokee_SlimBusAudioStop --"),
    (0x528B0, 34, "Cherokee_SlimBusGetSlavePortHandle"),
    (0x52998, 26, "Cherokee_SlimBusOpenDevice"),
    (0x529B8, 27, "Cherokee_SlimBusCloseDevice"),
    (0x52A20, 29, "Cherokee_SlimBusGetLogicalAdd"),
    (0x52B00, 31, "slimbus_slave_read_cherokee_reg"),
    (0x52B78, 32, "slimbus_slave_write_cherokee_reg")]
SL_LO, SL_HI = 0x44000, 0x53000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def cher_runs(data):
    return [r for r in allruns(data) if "cherokee" in r[3].lower()]
def dl8(data):
    return [r for r in cher_runs(data) if "download" in r[3].lower()]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes()
    # Task 1: full 39 set
    print("TASK1 cherokee39 re-derive (offset-sorted full list, texts <=120c truncate-stated; max len77 so none truncated):")
    ch = cher_runs(sd)
    exp_n = 40 if flip_first else 39
    assert len(ch) == exp_n, f"cherokee runs x{exp_n} (baseline x39; seed flips to 40; drift headline if !=39)"
    assert ch == [(o, o + ln, "A", t) for o, ln, t in CHER39], "cherokee39 full table exact (offset/len/form/text)"
    for i, (s, e, enc, t) in enumerate(ch, 1):
        print(f"  CHER[{i}] @{hex(s)} {enc} len={e-s} {t[:120]!r}")
    print(f"  CHER39 set MATCH lane12 (no drift): x{len(ch)} rows logged")
    # Task 2: Download-8
    print("TASK2 Download-8 subset ('download' CI in cherokee runs): ALL 8 verbatim + also-NVM/also-% flags:")
    d8 = [r for r in ch if "download" in r[3].lower()]
    assert len(d8) == 8, "Download-class x8 exact (drift headline if !=8)"
    flags = [("nvm" in t.lower(), "%" in t) for _, _, _, t in d8]
    assert flags == [(True, False), (True, False)] + [(False, False)] * 6, "Download8 flags NVM2-only-first2, pct-none exact"
    for s, e, enc, t in d8:
        print(f"  DL @{hex(s)} {enc} len={e-s} also-NVM={'YES' if 'nvm' in t.lower() else 'no'} also-%={'YES' if '%' in t else 'no'} {t!r}")
    print(f"  DL offsets {[hex(s) for s, _, _, _ in d8]}; also-NVM x2 (DownLoadNVM pair), also-% x0")
    # Task 3: remaining-14 + prefixes
    print("TASK3 remaining-14 = offset-order positions 26-39 (lane12 first25 = positions 1-25); prefix = text[:first CI cherokee idx]:")
    rem = ch[25:]
    assert len(rem) == 14 and rem == ch[25:], "remaining14 count exact"
    assert [(s, t) for s, _, _, t in rem] == [(o, t) for o, _, t in CHER39[25:]], "remaining14 exact vs embedded tail"
    pfx_counter = Counter()
    for pos, (s, e, enc, t) in enumerate(rem, 26):
        pfx = t[:t.lower().find("cherokee")]
        cls = ("cherokee-initial" if pfx == "" else "write" if pfx.startswith("write ")
               else "slimbus" if pfx.startswith("slimbus_") else "other")
        pfx_counter[cls] += 1
        print(f"  REM[{pos}] @{hex(s)} prefix={pfx!r} class={cls} {t!r}")
    assert dict(pfx_counter) == {"cherokee-initial": 10, "write": 2, "slimbus": 2}, "remaining14 prefix classes exact"
    exact_pfx = Counter(t[:t.lower().find("cherokee")] for _, _, _, t in rem)
    assert exact_pfx == {"": 10, "write ": 2, "slimbus_slave_read_": 1, "slimbus_slave_write_": 1}, "exact prefix-strings exact"
    short_rem = min(rem, key=lambda r: (r[1] - r[0], r[0]))
    assert short_rem[3] == "Cherokee_SlimBusAudioStop" and short_rem[1] - short_rem[0] == 25, "remaining14 shortest exact"
    print(f"  REM prefix classes {dict(pfx_counter)}; exact prefixes {dict(exact_pfx)} (none Pin/GPIO/FdoDev-prefixed in remaining14)")
    print(f"  REM shortest len25 {short_rem[3]!r} @{hex(short_rem[0])}")
    # Task 4: length census
    print("TASK4 length census over 39 cherokee runs (ties by (len,offset) asc / (-len,offset) desc):")
    lens = [e - s for s, e, _, _ in ch]
    tot = sum(lens); med = sorted(lens)[len(lens) // 2]
    assert (min(lens), max(lens), tot, tot // 39, tot % 39, med) == (13, 77, 1276, 32, 28, 29), "len census min13/max77/sum1276/mean32rem28/median29 exact"
    short3 = sorted(ch, key=lambda r: (r[1] - r[0], r[0]))[:3]
    long3 = sorted(ch, key=lambda r: (-(r[1] - r[0]), r[0]))[:3]
    assert [(s, t) for s, _, _, t in short3] == [(0x4B728, "ResetCherokee"), (0x4B6C8, "PowerDownCherokee"), (0x4BA38, "It is cherokee 1.0")], "shortest3 exact"
    assert [(s, t) for s, _, _, t in long3] == [(0x44A90, CHER39[0][2]), (0x49328, CHER39[1][2]), (0x51A90, CHER39[24][2])], "longest3 exact"
    print(f"  LEN min={min(lens)} max={max(lens)} sum={tot} mean={tot//39} rem={tot%39} (sum//n + rem stated) median={med}")
    for s, e, _, t in short3: print(f"  LEN shortest @{hex(s)} len={e-s} {t!r}")
    for s, e, _, t in long3: print(f"  LEN longest @{hex(s)} len={e-s} {t[:120]!r}")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB23) mutated sys-slice copies x12 (6 trunc + 6 flip in cherokee bytes) -> run/classify, bounded <=42:")
    buf = sd[SL_LO:SL_HI]
    assert (len(cher_runs(buf)), len(dl8(buf))) == (39, 8), "slice baseline cher39/Download8 verbatim"
    rng = random.Random(0xB23); cases = []
    hot = [o - SL_LO for o, _, _ in CHER39]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}incherokee", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c, d = len(cher_runs(cp.read_bytes())), len(dl8(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 42 and 0 <= d <= 42, f"fuzz {nm} bounded cher={c} dl={d} <=42"
        print(f"  FUZZ {nm} len={len(data)} cherokee->{c}(base39) Download->{d}(base8) ({el:.4f}s)")
    tot_t = time.monotonic() - t0
    assert tot_t < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot_t:.3f}s; baseline reproduces Download-class count x8 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; DL8 NVM2/pct0, rem14 init10/write2/slimbus2")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: cherokee-total expectation 39->40\n")
            check_live(flip_first=True)  # must FAIL at Task1 total assert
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
