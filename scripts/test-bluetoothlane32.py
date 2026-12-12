#!/usr/bin/env python3
"""BLUETOOTHLANE32 harness: CoexIoWdmIrpPreprocess x2 + HCI-event rows + DEVICE_STOP + fuzz (stdlib).

Basis quoted from lane31 (scripts/test-bluetoothlane31.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys (full table asserted lane29-31);
middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30 basis); window [0x58b00,0x59000)
START-IN (lane19 basis). Methods: CS substring containment on decoded A-run texts (whole sys);
common-prefix length = count of leading equal chars (first-diff index). NOTE substring counts
differ from token counts: 'HandleBluetoothHciEvent' CS-substring x2 (enter-row + token-row).
Seed: --seed flips coex-count expectation 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane32/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane32"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE32-SYSOK-COEX19-PRE2-HANDLECS2-STOP1-FUZZ12"
LO, HI = 0x58B00, 0x59000
PRE2 = [(0x47410, 45, "[coex]**********CoexIoWdmIrpPreprocess Enter:"),
        (0x47448, 44, "[coex]**********CoexIoWdmIrpPreprocess Exit:")]
HANDLE_CS2 = [(0x590A8, 53, "[coex]*************enter fun HandleBluetoothHciEvent "),
              (0x59110, 69, "[coex]*************HandleBluetoothHciEvent cmd._oid = 0 return false ")]
PROCESS_CS3_OFFS = [0x59430, 0x59460, 0x594A0]
STOP1 = [(0x59018, 41, "[coex]********ATH_PAL_IOCTL_DEVICE_STOP ,")]
START2_OFFS = [0x58FA0, 0x58FD0]
SL_LO, SL_HI = 0x47400, 0x59500
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
def find(data, sub):
    return [(s, e - s, t) for s, e, t in aruns(data) if sub in t]
def common_prefix(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y: break
        n += 1
    return n

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: re-derive 19
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count):")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane31 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets MATCH lane31 (no drift)")
    # Task 2: Preprocess x2
    print("TASK2 CoexIoWdmIrpPreprocess CS texts: BOTH FULL verbatim + common-prefix length + geography:")
    pre = find(sd, "CoexIoWdmIrpPreprocess")
    assert pre == PRE2, "Preprocess x2 table exact"
    cp = common_prefix(pre[0][2], pre[1][2])
    assert cp == 40 and pre[0][2][40] == "n" and pre[1][2][40] == "x", "common-prefix 40 ('n' Enter vs 'x' Exit) exact"
    geo = ["in-window" if LO <= s < HI else "outside" for s, _, _ in pre]
    assert geo == ["outside", "outside"], "both Preprocess rows outside window exact"
    for s, ln, t in pre:
        print(f"  PRE @{hex(s)} len={ln} geo={'in' if LO<=s<HI else 'out'} {t!r}")
    print(f"  PRE common-prefix-length={cp} (first diff @40 'n' vs 'x'); both outside [{hex(LO)},{hex(HI)}): plainly x0 in-window")
    # Task 3: HCI rows
    print("TASK3 HCI-event rows CS substrings (whole sys; token-row vs enter-row plainly):")
    handle = find(sd, "HandleBluetoothHciEvent")
    assert handle == HANDLE_CS2, "Handle CS x2 exact (DRIFT vs expect1 candidate: enter-row @0x590a8 also contains substring)"
    proc = find(sd, "ProcessHciEvent")
    assert [s for s, _, _ in proc] == PROCESS_CS3_OFFS, "Process CS offsets x3 exact"
    for s, ln, t in handle:
        print(f"  HANDLE @{hex(s)} len={ln} {t!r}")
    for s, ln, t in proc:
        print(f"  PROCESS @{hex(s)} len={ln} {t!r}")
    print(f"  HCI HandleCS x{len(handle)} (DRIFT headline vs expect1: +enter-row @0x590a8; token-row@0x59110 FULL above) ProcessCS x{len(proc)} offsets {[hex(x) for x in PROCESS_CS3_OFFS]}")
    # Task 4: STOP + START recheck
    print("TASK4 DEVICE_STOP CS recheck vs lane29 next@0x59018 (drift headline) + START x2 recheck:")
    stop = find(sd, "ATH_PAL_IOCTL_DEVICE_STOP")
    assert stop == STOP1, "STOP x1 exact MATCH lane29 @0x59018 len41 (no drift)"
    start = find(sd, "ATH_PAL_IOCTL_DEVICE_START")
    assert [s for s, _, _ in start] == START2_OFFS and len(start) == 2, "START x2 recheck exact"
    for s, ln, t in stop:
        print(f"  STOP @{hex(s)} len={ln} {t!r}")
    print(f"  STOP count={len(stop)} @{hex(stop[0][0])} len={stop[0][1]} MATCH lane29 token (no drift); START recheck x{len(start)} offsets {[hex(x) for x in START2_OFFS]}")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB3C) mutated big-slice copies x12 (6 trunc + 6 flip in [coex] bytes incl 0x47410 region) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB3C); cases = []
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
        cp_ = TMP / f"case{idx:02d}.bin"; cp_.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp_.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; Pre CP40 out/out, HandleCS2 drift, STOP1")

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
