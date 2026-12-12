#!/usr/bin/env python3
"""BLUETOOTHLANE19 harness: window [0x58b00,0x59000) maximal-run census (ShowRecList/SaveCoex) + fuzz (stdlib).

Basis quoted from lane18 (scripts/test-bluetoothlane18.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; ShowRecList: dump++@0x58c00 / ShowRecList:dump--@0x58d20;
SaveCoexSendData++@0x58e68 / --@0x58e80. Window membership method CHOSEN: START-IN
(LO <= run_start < HI); overlapping set (start<HI,end>LO) reported as cross-check (x26: one
run crosses LO boundary). Gaps: inter-run bytes = next_start - prev_end. U-runs: maximal
UTF16LE >=4 OVERLAPPING window (task4 basis). Seed: --seed flips window count 25->26.
Scratch tmp/phase-bluetoothlane19/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane19"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE19-SYSOK-WIN25-NODRIFT-U0-FUZZ12"
LO, HI = 0x58B00, 0x59000
WIN25 = [  # (offset, len, text) A-runs>=6 starting in [LO,HI), offset-sorted
    (0x58B18, 59, "IsSaveRestoreCoexData: info! OID_ATH_COEX_CONNECT_PROCEDURE"),
    (0x58B58, 49, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE"),
    (0x58B90, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_SCO_PKT_INFO"),
    (0x58BC8, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE_INFO"),
    (0x58C00, 19, "ShowRecList: dump++"),
    (0x58C18, 31, "dump! oid =(0x%x) action = (%d)"),
    (0x58C40, 38, "dump! oid =(0x%x) connectAction = (%d)"),
    (0x58C70, 71, "dump! oid =(0x%x) link handle = (%d) _profileType = (%d) _action = (%d)"),
    (0x58CC0, 40, "dump! oid =(0x%x) SCO/ESCO handle = (%d)"),
    (0x58CF0, 44, "dump! oid =(0x%x) A2DP/PAN/HID handle = (%d)"),
    (0x58D20, 18, "ShowRecList:dump--"),
    (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)"),
    (0x58D70, 80, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)"),
    (0x58DC8, 56, "IsPairEntryExistInList: info! need not check match entry"),
    (0x58E08, 45, "IsPairEntryExistInList: cur (0x%x) ret (0x%x)"),
    (0x58E38, 42, "AddEntryToList: error! entry malloc fail! "),
    (0x58E68, 18, "SaveCoexSendData++"),
    (0x58E80, 18, "SaveCoexSendData--"),
    (0x58E98, 48, "[coex]*************enter fun CoexSendDataToWifi "),
    (0x58ED0, 51, "[coex]************** palSendCoexPacket return = %d "),
    (0x58F08, 56, "[coex]*********palSendCoexPacket send condition is wrong"),
    (0x58F48, 42, "[coex]*********RestoreCoexSendData********"),
    (0x58F78, 36, "HandleCoexDeviceIoControl,%x[%x,%x],"),
    (0x58FA0, 42, "[coex]********ATH_PAL_IOCTL_DEVICE_START ,"),
    (0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,")]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def uruns(data):
    return [(m.start(), m.end(), m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
def win_count(data):
    return sum(1 for r in aruns(data) if LO <= r[0] < HI)

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: window start-in census
    print(f"TASK1 window [{hex(LO)},{hex(HI)}): maximal A-runs>=6 START-IN window (method chosen, stated); ALL texts verbatim (x25<=40):")
    win = [r for r in ar if LO <= r[0] < HI]
    exp_n = 26 if flip_first else 25
    assert len(win) == exp_n, f"window start-in runs x{exp_n} (baseline x25; seed flips to 26)"
    assert win == [(o, o + ln, t) for o, ln, t in WIN25], "window25 table exact"
    ov = [r for r in ar if r[0] < HI and r[1] > LO]
    assert len(ov) == 26, "overlapping cross-check x26 (one boundary-crossing run extra, stated)"
    extra = [r for r in ov if not (LO <= r[0] < HI)]
    print(f"  WIN start-in x{len(win)}; overlapping x{len(ov)}; boundary-crossing extra: {[(hex(s), t[:50]) for s, _, t in extra]}")
    for s, e, t in win:
        print(f"  WIN @{hex(s)} len={e-s} {t!r}")
    show = [(s, t) for s, _, t in win if "ShowRecList" in t]
    save = [(s, t) for s, _, t in win if "SaveCoexSendData" in t]
    assert show == [(0x58C00, "ShowRecList: dump++"), (0x58D20, "ShowRecList:dump--")], "ShowRecListx2 membership MATCH lane18 (no drift)"
    assert save == [(0x58E68, "SaveCoexSendData++"), (0x58E80, "SaveCoexSendData--")], "SaveCoexx2 membership MATCH lane18 (no drift)"
    print(f"  MEMBER ShowRecList x{len(show)} SaveCoexSendData x{len(save)} offsets/texts MATCH lane18 (no drift)")
    # Task 2: suffix classes + dump/Rec
    print("TASK2 window suffix classes (endswith ++/-- else bare) + dump-CI / Rec-CI counts:")
    c_pp = sum(1 for r in win if r[2].endswith("++"))
    c_mm = sum(1 for r in win if r[2].endswith("--"))
    c_bare = len(win) - c_pp - c_mm
    assert (c_pp, c_mm, c_bare) == (2, 2, 21), "window suffix ++2/--2/bare21 exact"
    dump = [(s, t) for s, _, t in win if "dump" in t.lower()]
    assert len(dump) == 7, "dump-CI runs x7 exact"
    for s, t in dump[:5]: print(f"  DUMP @{hex(s)} {t!r}")
    rec_offs = [s for s, _, t in win if "rec" in t.lower()]
    assert rec_offs == [0x58B18, 0x58B58, 0x58B90, 0x58BC8, 0x58C00, 0x58D20, 0x58F48], "Rec-CI offsets x7 exact"
    print(f"  SUF ++ x{c_pp} -- x{c_mm} bare x{c_bare}; dumpCI x{len(dump)} (first5 above); RecCI x{len(rec_offs)} {[hex(x) for x in rec_offs]}")
    # Task 3: gaps
    print("TASK3 gap geography: inter-run gap = next_start - prev_end (bytes between runs); Show++->Save++ span:")
    gaps = [(win[i + 1][0] - win[i][1], win[i], win[i + 1]) for i in range(len(win) - 1)]
    big = max(gaps, key=lambda g: g[0])
    assert big[0] == 10 and big[1][0] == 0x58C40 and big[2][0] == 0x58C70, "largest inter-run gap 10B @0x58c40->0x58c70 exact"
    span = 0x58E68 - 0x58C00
    assert span == 616, "Show++->Save++ span 616B exact"
    print(f"  GAP largest={big[0]}B between {big[1][2][:40]!r} @{hex(big[1][0])} (ends {hex(big[1][1])}) and {big[2][2][:40]!r} @{hex(big[2][0])}; method next_start-prev_end stated plain")
    print(f"  SPAN ShowRecList++@0x58c00 -> SaveCoex++@0x58e68 = 0x58e68-0x58c00 = {span}B (start-to-start arithmetic)")
    # Task 4: U-runs overlapping
    print("TASK4 UTF16 check: maximal U-runs>=4 OVERLAPPING same window (start<HI,end>LO):")
    uov = [r for r in uruns(sd) if r[0] < HI and r[1] > LO]
    assert uov == [], "U-runs overlapping window x0 exact"
    print("  UWIN x0 (no UTF16>=4 run overlaps window; no texts to quote)")
    # Task 5: fuzz (mutations confined to window bytes of full-sys copies; extractor=start-in census)
    print("TASK5 FUZZ rng=random.Random(0xB29) mutated full-sys copies x12 (flips/trunc confined to window bytes) -> start-in extractor, bounded <=base+5:")
    base = win_count(sd)
    assert base == 25, f"baseline window run-count x25 verbatim {base}"
    rng = random.Random(0xB29); cases = []
    for i in range(6):
        cut = rng.randrange(LO + 200, HI + 2000)
        cases.append((f"trunc{i}@{hex(cut)}", sd[:cut]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(LO, HI)] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}inwindow", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = win_count(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25 + 5, f"fuzz {nm} bounded win={c}<=30"
        print(f"  FUZZ {nm} len={len(data)} window-runs->{c} (base25) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces window run-count x25 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; suffix 2/2/21, dump7 Rec7, largest gap10B")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: window start-in count expectation 25->26\n")
            check_live(flip_first=True)  # must FAIL at Task1 window assert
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
