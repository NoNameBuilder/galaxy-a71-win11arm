#!/usr/bin/env python3
"""BLUETOOTHLANE30 harness: [coex]x19 whole-sys table + middle tokens/star lengths + IOCTL + geography + fuzz (stdlib).

Basis quoted from lane29 (scripts/test-bluetoothlane29.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 (full table asserted lane29); window
[0x58b00,0x59000) START-IN (lane19 basis). Methods: middle token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_*)
per text (None where a space follows the star run, e.g. ' palSendCoexPacket'); star-run length =
count of '*' immediately after '[coex]'; IOCTL counts CS substrings. Seed: --seed flips coex 19->20.
Scratch tmp/phase-bluetoothlane30/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane30"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE30-SYSOK-COEX19-TOK9-GEO6IN-FUZZ12"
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
TOKENS19 = ["CoexIoWdmIrpPreprocess", "CoexIoWdmIrpPreprocess", "enter", "enter", "enter", None,
            "palSendCoexPacket", "RestoreCoexSendData", "ATH_PAL_IOCTL_DEVICE_START",
            "ATH_PAL_IOCTL_DEVICE_START", "ATH_PAL_IOCTL_DEVICE_STOP", "ATH_PAL_IOCTL_DEVICE_CHANNEL",
            "RestoreCoexSendData", "enter", "HandleBluetoothHciEvent", "enter", "enter",
            "ProcessHciEvent", "enter"]
STARS19 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
SL_LO, SL_HI = 0x47400, 0x59500
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")
STAR_RE = re.compile(r"\[coex\](\**)")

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
    # Task 1: full19 table
    print("TASK1 [coex]x19 re-derive: maximal A-runs>=6 containing exact '[coex]' whole sys — ALL 19 rows verbatim:")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert coex == COEX19, "[coex]19 table exact MATCH lane29 (no drift)"
    for i, (s, ln, t) in enumerate(coex, 1):
        print(f"  COEX[{i}] @{hex(s)} len={ln} {t!r}")
    print(f"  COEX count={len(coex)} (rows6-10 quoted in brief; full19 in log)")
    # Task 2: middle tokens + star lengths
    print(r"TASK2 middle tokens: regex \[coex\]\*+([A-Za-z_][A-Za-z0-9_]*) per text (None if space after stars); star-run lengths after '[coex]':")
    toks, stars = [], []
    for (s, ln, t), exp_tok, exp_st in zip(coex, TOKENS19, STARS19):
        m = TOK_RE.search(t)
        tok = m.group(1) if m else None
        sm = STAR_RE.search(t)
        st = len(sm.group(1)) if sm else -1
        assert (tok, st) == (exp_tok, exp_st), f"token/stars exact @{hex(s)}"
        toks.append(tok); stars.append(st)
        print(f"  TOK @{hex(s)} stars={st} token={tok!r} {t[:60]!r}")
    cnt = Counter(toks)
    assert cnt["enter"] == 7 and cnt[None] == 1 and sum(v for k, v in cnt.items() if k is None or True) == 19, "token counts sanity"
    distinct = sorted(k for k in cnt if k is not None)
    assert len(distinct) == 9, "distinct matched tokens x9 exact"
    print(f"  TOK distinct x{len(distinct)} {distinct}; counts enter x{cnt['enter']} None(space-after-stars) x{cnt[None]} CoexIoWdmIrpPreprocess x{cnt['CoexIoWdmIrpPreprocess']}")
    print(f"  STARS offset-order list={stars}")
    # Task 3: IOCTL groups
    print("TASK3 IOCTL groups (CS substrings): ATH_PAL_IOCTL_DEVICE_START / _STOP / palSendCoexPacket + START∩palSend overlap:")
    c_start = sum(1 for _, _, t in coex if "ATH_PAL_IOCTL_DEVICE_START" in t)
    c_stop = sum(1 for _, _, t in coex if "ATH_PAL_IOCTL_DEVICE_STOP" in t)
    c_pal = sum(1 for _, _, t in coex if "palSendCoexPacket" in t)
    c_both = [s for s, _, t in coex if "ATH_PAL_IOCTL_DEVICE_START" in t and "palSendCoexPacket" in t]
    assert (c_start, c_stop, c_pal, c_both) == (2, 1, 3, [0x58FD0]), "IOCTL counts START2/STOP1/pal3, overlap @0x58fd0 exact"
    print(f"  IOCTL START x{c_start} STOP x{c_stop} palSendCoexPacket x{c_pal}; START∩palSend x{len(c_both)} @0x58fd0 (candidate CONFIRMED)")
    # Task 4: geography
    print(f"TASK4 geography: min/max; in-window [{hex(LO)},{hex(HI)}) vs outside (list); largest in-window consecutive gap:")
    offs = [s for s, _, _ in coex]
    inw = [s for s in offs if LO <= s < HI]
    outw = [s for s in offs if not (LO <= s < HI)]
    assert (min(offs), max(offs)) == (0x47410, 0x594A0) and len(inw) == 6 and len(outw) == 13, "geo min/max + in6/out13 exact"
    gaps = [(inw[i + 1] - inw[i], inw[i], inw[i + 1]) for i in range(len(inw) - 1)]
    gmax, ga, gb = max(gaps, key=lambda g: g[0])
    assert (gmax, ga, gb) == (88, 0x58F48, 0x58FA0), "largest in-window gap 88 @0x58f48->0x58fa0 exact"
    print(f"  GEO min={hex(min(offs))} max={hex(max(offs))} in-window x{len(inw)} outside x{len(outw)}")
    print(f"  GEO outside offsets {[hex(x) for x in outw]}")
    print(f"  GEO largest-in-window-gap={gmax}B between starts {hex(ga)} -> {hex(gb)}")
    # Task 5: fuzz (big-slice copies [0x47400,0x59500); baseline coex19 on slice verbatim)
    print("TASK5 FUZZ rng=random.Random(0xB3A) mutated big-slice copies x12 (6 trunc + 6 flip in [coex] bytes) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB3A); cases = []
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
    print(f"live OK: {VERDICT}; tokens distinct9 enter7, IOCTL 2/1/3 overlap1")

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
