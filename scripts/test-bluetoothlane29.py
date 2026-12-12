#!/usr/bin/env python3
"""BLUETOOTHLANE29 harness: other-bang run @0x58fd0 + info!x6 + error!x2 + [coex] census + fuzz (stdlib).

Basis quoted from lane28 (scripts/test-bluetoothlane28.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; window [0x58b00,0x59000) START-IN bang14 classes dump5/info6/error2/other1;
placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis); OID in-window info x4 (lane21 geography).
Methods: prefix-before-': ' = text up to first ': ' (whole text if none); first-diff = first
0-based index prefixes differ (min len if prefix-of-other); [coex] census = exact substring.
Seed: --seed flips bang-count expectation 14->15 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane29/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane29"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE29-SYSOK-BANG14-OTHER70-COEX19-FUZZ12"
LO, HI = 0x58B00, 0x59000
OTHER = (0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,")
OTHER_PREV = (0x58FA0, "[coex]********ATH_PAL_IOCTL_DEVICE_START ,")
OTHER_NEXT = (0x59018, "[coex]********ATH_PAL_IOCTL_DEVICE_STOP ,")
INFO6 = [
    (0x58B18, 59, "IsSaveRestoreCoexData: info! OID_ATH_COEX_CONNECT_PROCEDURE"),
    (0x58B58, 49, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE"),
    (0x58B90, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_SCO_PKT_INFO"),
    (0x58BC8, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE_INFO"),
    (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)"),
    (0x58DC8, 56, "IsPairEntryExistInList: info! need not check match entry")]
ERROR2 = [
    (0x58D70, 80, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)"),
    (0x58E38, 42, "AddEntryToList: error! entry malloc fail! ")]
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
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def bang_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if LO <= s < HI and "!" in t]
def prefix_of(t): return t.split(": ", 1)[0]
def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y: return i
    return min(len(a), len(b))

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: re-derive bang14 + classes
    print(f"TASK1 re-derive window bang14 [{hex(LO)},{hex(HI)}) + classes (drift headline counts/classes):")
    bang = bang_runs(sd)
    exp_n = 15 if flip_first else 14
    assert len(bang) == exp_n, f"bang runs x{exp_n} (baseline x14; seed flips to 15; drift headline if !=14)"
    cls = (sum(1 for _, _, t in bang if "dump!" in t), sum(1 for _, _, t in bang if "info!" in t),
           sum(1 for _, _, t in bang if "error!" in t),
           sum(1 for _, _, t in bang if "dump!" not in t and "info!" not in t and "error!" not in t))
    assert cls == (5, 6, 2, 1) and sum(cls) == 14, "classes dump5/info6/error2/other1 MATCH lane28 (no drift)"
    print(f"  BANG14 count={len(bang)} classes dump/info/error/other={cls} MATCH lane28 (no drift)")
    # Task 2: other-run detail
    print("TASK2 other-run: maximal A-run @0x58fd0 containing 'Packet != NULL' — FULL text/len + placeholders + neighbors:")
    sel = [i for i, r in enumerate(ar) if r[0] == 0x58FD0 and "Packet != NULL" in r[2]]
    assert len(sel) == 1, "other-run @0x58fd0 x1 (drift headline if start/text differ)"
    s, e, t = ar[sel[0]]
    assert (s, e - s, t) == OTHER, "other-run FULL text/len exact MATCH lane28 head (no drift)"
    ph = PH_RE.findall(t)
    assert ph == [], "other-run placeholders [] exact"
    prev_r, next_r = ar[sel[0] - 1], ar[sel[0] + 1]
    assert (prev_r[0], prev_r[2]) == OTHER_PREV and (next_r[0], next_r[2]) == OTHER_NEXT, "other neighbors exact"
    print(f"  OTHER @{hex(s)} len={e-s} placeholders={ph} {t!r}")
    print(f"  NB prev-A @{hex(prev_r[0])} {prev_r[2][:80]!r} (<=80c)")
    print(f"  NB next-A @{hex(next_r[0])} {next_r[2][:80]!r} (<=80c; first run after window end)")
    # Task 3: info!x6
    print("TASK3 info!x6: ALL 6 window info! runs verbatim; prefix-before-': ' distinct; OID subset (expect4):")
    info6 = [(s, e - s, t) for s, e, t in ar if LO <= s < HI and "info!" in t]
    assert info6 == INFO6, "info6 table exact"
    prefs = sorted({prefix_of(t) for _, _, t in info6})
    assert prefs == ["IsPairEntryExistInList", "IsSaveRestoreCoexData"] and len(prefs) == 2, "prefix distinct x2 exact"
    oid_info = [s for s, _, t in info6 if "OID_ATH_COEX" in t]
    assert oid_info == [0x58B18, 0x58B58, 0x58B90, 0x58BC8], "OID-info subset x4 exact MATCH lane21 geography (no drift)"
    for s, ln, t in info6:
        print(f"  INFO @{hex(s)} len={ln} prefix={prefix_of(t)!r} {t!r}")
    print(f"  INFO prefixes distinct x{len(prefs)} {prefs}; OID-info subset x{len(oid_info)} offsets {[hex(x) for x in oid_info]}")
    # Task 4: error!x2
    print("TASK4 error!x2 recheck: both texts verbatim; prefix compare (equal/differ + first-diff index):")
    err2 = [(s, e - s, t) for s, e, t in ar if LO <= s < HI and "error!" in t]
    assert err2 == ERROR2, "error2 table exact MATCH lane28 (no drift)"
    pa, pb = prefix_of(err2[0][2]), prefix_of(err2[1][2])
    fd = first_diff(pa, pb)
    assert (pa, pb, fd) == ("IsPairEntryExistInList", "AddEntryToList", 0), "prefixes DIFFER at index0 exact"
    for s, ln, t in err2:
        print(f"  ERR @{hex(s)} len={ln} prefix={prefix_of(t)!r} {t[:100]!r}")
    print(f"  ERR prefixes {pa!r} vs {pb!r}: DIFFER, first-diff index={fd} ('I' vs 'A')")
    # Task 5: [coex] census
    print("TASK5 [coex] census: maximal A-runs>=6 containing exact '[coex]' whole sys (first5 verbatim logged):")
    coex = [(s, e - s, t) for s, e, t in ar if "[coex]" in t]
    assert coex == COEX19, "[coex]19 table exact (asserted full; first5 logged)"
    for s, ln, t in coex[:5]:
        print(f"  COEX @{hex(s)} len={ln} {t!r}")
    member = any(s == 0x58FD0 for s, _, _ in coex)
    assert member, "@0x58fd0 membership YES exact"
    print(f"  COEX count={len(coex)} (full19 asserted; first5 above); @0x58fd0 membership=YES")
    # Task 6: fuzz (full copies; flips confined 0x58f00-0x59000 + window; extractor=bang census)
    print("TASK6 FUZZ rng=random.Random(0xB39) mutated sys copies x12 (6 trunc + 6 flip in 0x58f00-0x59000/window bytes) -> extractor, bounded <=30:")
    base = len(bang_runs(sd))
    assert base == 14, f"baseline bang-count x14 verbatim {base}"
    rng = random.Random(0xB39); cases = []
    for i in range(6):
        cut = rng.randrange(0x58F00, HI + 2000)
        cases.append((f"trunc{i}@{hex(cut)}", sd[:cut]))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(LO, HI) if i % 2 else rng.randrange(0x58F00, HI)] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}intailwin", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(bang_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 30, f"fuzz {nm} bounded bang={c}<=30"
        print(f"  FUZZ {nm} len={len(data)} bang->{c} (base14) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces bang14 x14 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; other70 PH0, info6 OID4, err prefixes differ@0")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: bang-count expectation 14->15\n")
            check_live(flip_first=True)  # must FAIL at Task1 bang assert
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
