#!/usr/bin/env python3
"""BLUETOOTHLANE31 harness: [coex] outside13 + enter7 + palSend3 + fuzz (stdlib).

Basis quoted from lane30 (scripts/test-bluetoothlane30.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; middle-token regex
\\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (None where a space follows the star run); window
[0x58b00,0x59000) START-IN (lane19 basis); placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis).
Enter rule (stated plainly): row counts as enter iff the lane30 regex token == 'enter' exactly;
the None-token space-variant row (@0x58ed0, token None) is NOT an enter row.
Seed: --seed flips coex-count expectation 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane31/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane31"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE31-SYSOK-COEX19-OUT13-ENTER7-PAL3-FUZZ12"
LO, HI = 0x58B00, 0x59000
COEX19 = [
    (0x47410, 45, "[coex]**********CoexIoWdmIrpPreprocess Enter:"),
    (0x47448, 44, "[coex]**********CoexIoWdmIrpPreprocess Exit:"),
    (0x586E8, 39, "[coex]*****enter fun HciFltInsertEvent "),
    (0x58730, 63, "[coex]***********enter fun HciFltInsertEvent Evt = null return "),
    (0x58E98, 48, "[coex]*************enter fun CoexSendDataToWifi "),
    (0x58ED0, 51, "[coex]************** palSendCoexPacket return = %d "),
    (0x58F08, 56, "[coex]*********palSendCoexPacket send condition is wrong"),
    (0x58F48, 42, "[coex]*********RestoreCoexSendData********"),
    (0x58FA0, 42, "[coex]********ATH_PAL_IOCTL_DEVICE_START ,"),
    (0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,"),
    (0x59018, 41, "[coex]********ATH_PAL_IOCTL_DEVICE_STOP ,"),
    (0x59048, 49, "[coex]**********ATH_PAL_IOCTL_DEVICE_CHANNEL = %d"),
    (0x59080, 36, "[coex]**********RestoreCoexSendData."),
    (0x590A8, 53, "[coex]*************enter fun HandleBluetoothHciEvent "),
    (0x59110, 69, "[coex]*************HandleBluetoothHciEvent cmd._oid = 0 return false "),
    (0x593E0, 72, "[coex]************enter fun PrepareVSEHeader Event default return false "),
    (0x59430, 44, "[coex]************enter fun ProcessHciEvent "),
    (0x59460, 53, "[coex]*****ProcessHciEvent pdata = null return false "),
    (0x594A0, 78, "[coex]************enter fun ProcessHciEvent pEvent->length <= 0 return false  ")]
ENTER7_OFFS = [0x586E8, 0x58730, 0x58E98, 0x590A8, 0x593E0, 0x59430, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
def token_of(t):
    m = TOK_RE.search(t)
    return m.group(1) if m else None

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: re-derive 19 + geography drift headline
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count/geography min/max/in-window):")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert coex == COEX19, "[coex]19 table exact MATCH lane30 (no drift)"
    offs = [s for s, _, _ in coex]
    n_in = sum(1 for s in offs if LO <= s < HI)
    assert (min(offs), max(offs), n_in) == (0x47410, 0x594A0, 6), "geo min/max/in6 exact MATCH lane30 (no drift)"
    print(f"  COEX19 count={len(coex)} min={hex(min(offs))} max={hex(max(offs))} in-window x{n_in} MATCH lane30 (no drift)")
    # Task 2: outside13
    print(f"TASK2 outside13: rows starting outside [{hex(LO)},{hex(HI)}) — ALL 13 verbatim + per-row middle tokens:")
    out = [r for r in coex if not (LO <= r[0] < HI)]
    assert len(out) == 13 and out == [r for r in COEX19 if not (LO <= r[0] < HI)], "outside13 subset exact"
    out_toks = sorted({token_of(t) for _, _, t in out}, key=str)
    assert out_toks == ["ATH_PAL_IOCTL_DEVICE_CHANNEL", "ATH_PAL_IOCTL_DEVICE_STOP", "CoexIoWdmIrpPreprocess",
                        "HandleBluetoothHciEvent", "ProcessHciEvent", "RestoreCoexSendData", "enter"], "outside token distinct x7 exact"
    for s, ln, t in out:
        print(f"  OUT @{hex(s)} len={ln} token={token_of(t)!r} {t!r}")
    print(f"  OUT count={len(out)} token-distinct x{len(out_toks)} {out_toks}")
    print(f"  OUT min-row @{hex(out[0][0])} {out[0][2]!r} (<=120c); max-row @{hex(out[-1][0])} {out[-1][2]!r} (<=120c)")
    # Task 3: enter7
    print("TASK3 enter7: middle token == 'enter' (lane30 regex rule; None-token space-variant @0x58ed0 NOT counted):")
    ent = [r for r in coex if token_of(r[2]) == "enter"]
    assert [s for s, _, _ in ent] == ENTER7_OFFS, "enter7 offsets sorted exact"
    n_in_ent = sum(1 for s, _, _ in ent if LO <= s < HI)
    assert n_in_ent == 1 and ent[2][0] == 0x58E98, "enter in-window x1 (@0x58e98) exact"
    shortest2 = sorted(ent, key=lambda r: (r[1], r[0]))[:2]
    assert shortest2 == [(0x586E8, 39, "[coex]*****enter fun HciFltInsertEvent "),
                          (0x59430, 44, "[coex]************enter fun ProcessHciEvent ")], "2 shortest enter exact"
    for s, ln, t in shortest2:
        print(f"  ENTER-SHORT @{hex(s)} len={ln} {t!r} (<=100c)")
    print(f"  ENTER count={len(ent)} offsets {[hex(x) for x in ENTER7_OFFS]} in-window x{n_in_ent}; None-token row excluded plainly")
    # Task 4: palSend3
    print("TASK4 palSend3: texts containing CS 'palSendCoexPacket' — ALL verbatim + placeholders (lane23 wide regex):")
    pal = [(s, ln, t) for s, ln, t in coex if "palSendCoexPacket" in t]
    exp_ph = [["%d"], [], []]
    assert len(pal) == 3, "palSend x3 exact"
    for (s, ln, t), ph in zip(pal, exp_ph):
        got = PH_RE.findall(t)
        assert got == ph, f"pal placeholders exact @{hex(s)}"
        print(f"  PAL @{hex(s)} len={ln} placeholders={got} {t!r}")
    print(f"  PAL count={len(pal)} placeholders [%d] / [] / [] (return-run only)")
    # Task 5: fuzz (big-slice copies; baseline coex19 verbatim)
    print("TASK5 FUZZ rng=random.Random(0xB3B) mutated big-slice copies x12 (6 trunc + 6 flip in [coex] bytes) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB3B); cases = []
    hot = [o - SL_LO for o, _, _ in COEX19]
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
    print(f"live OK: {VERDICT}; outside tokens x7, enter in-win1, pal PH [%d]/[]/[]")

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
