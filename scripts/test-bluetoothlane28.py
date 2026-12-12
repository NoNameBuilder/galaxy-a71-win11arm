#!/usr/bin/env python3
"""BLUETOOTHLANE28 harness: window [0x58b00,0x59000) '!'-run census + levels + malloc-fail + fuzz (stdlib).

Basis quoted from lane27 (scripts/test-bluetoothlane27.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; window25 START-IN (lane19 basis); dump! oid x5, OID info! x4-in-window,
IsPair info!/error!, AddEntry malloc-fail @0x58e38. Methods: bang run = window start-in A-run
containing '!' CS; classes by substrings 'dump!'/'info!'/'error!' (overlaps counted per-class,
other = bang run in none); level token = between first ': ' and following '!' when ': ' precedes
first '!'; elif spaceless prefix before first '!' exists (dump runs) that prefix; else 'other'.
Seed: --seed flips bang-count expectation 14->15 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane28/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane28"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE28-SYSOK-BANG14-CL5-6-2-1-FUZZ12"
LO, HI = 0x58B00, 0x59000
BANG14 = [  # (offset, len, text, level-token)
    (0x58B18, 59, "IsSaveRestoreCoexData: info! OID_ATH_COEX_CONNECT_PROCEDURE", "info"),
    (0x58B58, 49, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE", "info"),
    (0x58B90, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_SCO_PKT_INFO", "info"),
    (0x58BC8, 54, "IsSaveRestoreCoexData: info! OID_ATH_COEX_PROFILE_INFO", "info"),
    (0x58C18, 31, "dump! oid =(0x%x) action = (%d)", "dump"),
    (0x58C40, 38, "dump! oid =(0x%x) connectAction = (%d)", "dump"),
    (0x58C70, 71, "dump! oid =(0x%x) link handle = (%d) _profileType = (%d) _action = (%d)", "dump"),
    (0x58CC0, 40, "dump! oid =(0x%x) SCO/ESCO handle = (%d)", "dump"),
    (0x58CF0, 44, "dump! oid =(0x%x) A2DP/PAN/HID handle = (%d)", "dump"),
    (0x58D38, 54, "IsPairEntryExistInList: info! pair count = PairCnt(%d)", "info"),
    (0x58D70, 80, "IsPairEntryExistInList: error! pair count greater than 1, oid(0x%x)  PairCnt(%d)", "error"),
    (0x58DC8, 56, "IsPairEntryExistInList: info! need not check match entry", "info"),
    (0x58E38, 42, "AddEntryToList: error! entry malloc fail! ", "error"),
    (0x58FD0, 70, "[coex]**********ATH_PAL_IOCTL_DEVICE_START palSendCoexPacket != NULL ,", "other")]
MALLOC1 = [(0x58E38, 42, "AddEntryToList: error! entry malloc fail! ")]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def bang_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if LO <= s < HI and "!" in t]
def level_token(t):
    bi, ci = t.find("!"), t.find(": ")
    if 0 <= ci < bi: return t[ci + 2:bi]
    pre = t[:bi] if bi >= 0 else ""
    return pre if pre and " " not in pre else "other"

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: bang census
    print(f"TASK1 bang census: maximal A-runs>=6 START-IN [{hex(LO)},{hex(HI)}) containing '!' — ALL rows verbatim:")
    bang = bang_runs(sd)
    exp_n = 15 if flip_first else 14
    assert len(bang) == exp_n, f"bang runs x{exp_n} (baseline x14; seed flips to 15)"
    assert bang == [(o, ln, t) for o, ln, t, _ in BANG14], "bang14 table exact"
    for s, ln, t in bang:
        print(f"  BANG @{hex(s)} len={ln} flags dump!={'Y' if 'dump!' in t else 'n'} info!={'Y' if 'info!' in t else 'n'} error!={'Y' if 'error!' in t else 'n'} {t!r}")
    print(f"  BANG count={len(bang)} (no run has both dump! and info!: overlap x{sum(1 for _,_,t in bang if 'dump!' in t and 'info!' in t)} plainly)")
    # Task 2: classes
    print("TASK2 classes: dump! / info! / error! / other-! (per-class substring counts, overlaps counted in each):")
    c_d = sum(1 for _, _, t in bang if "dump!" in t)
    c_i = sum(1 for _, _, t in bang if "info!" in t)
    c_e = sum(1 for _, _, t in bang if "error!" in t)
    other = [(s, t) for s, _, t in bang if "dump!" not in t and "info!" not in t and "error!" not in t]
    assert (c_d, c_i, c_e, len(other)) == (5, 6, 2, 1), "classes dump5/info6/error2/other1 exact"
    assert c_d + c_i + c_e + len(other) == len(bang) == 14, "class-sum 14 == total (disjoint here; overlap rule: multi-class runs would double-count, none occur)"
    for s, t in other:
        print(f"  OTHER @{hex(s)} {t!r} (only '!'-form, '!=' operator)")
    print(f"  CLS dump! x{c_d} info! x{c_i} error! x{c_e} other x{len(other)}; class-sum={c_d+c_i+c_e+len(other)} == total x{len(bang)} (overlap rule plain: per-class counts, sum==total iff disjoint)")
    # Task 3: level tokens
    print("TASK3 level tokens: segment between first ': ' and following '!' (dump runs: spaceless prefix; [coex] '!=': other):")
    toks = [level_token(t) for _, _, t in bang]
    assert toks == [lv for _, _, _, lv in BANG14], "level tokens per-run exact"
    distinct = sorted(set(toks))
    cnt = Counter(toks)
    assert distinct == ["dump", "error", "info", "other"] and cnt == {"info": 6, "dump": 5, "error": 2, "other": 1}, "distinct tokens + arithmetic exact"
    print(f"  LVL distinct x{len(distinct)} {distinct}; membership info x{cnt['info']} error x{cnt['error']} dump x{cnt['dump']} other x{cnt['other']} (sum14)")
    # Task 4: malloc fail whole-sys
    print("TASK4 whole-sys 'malloc fail' CI: maximal A-runs>=6 containing 'malloc fail' CI:")
    mf = [(s, e - s, t) for s, e, t in ar if "malloc fail" in t.lower()]
    assert mf == MALLOC1, "malloc-fail x1 exact (AddEntry @0x58e38 candidate CONFIRMED, no drift)"
    for s, ln, t in mf:
        print(f"  MALLOC @{hex(s)} len={ln} {t!r}")
    print(f"  MALLOC count={len(mf)} ==1 expectation exact")
    # Task 5: fuzz (full copies; mutations confined to window bytes; extractor=window bang census)
    print("TASK5 FUZZ rng=random.Random(0xB38) mutated sys copies x12 (6 trunc + 6 flip confined to window bytes) -> extractor, bounded <=30:")
    base = len(bang_runs(sd))
    assert base == 14, f"baseline bang-count x14 verbatim {base}"
    rng = random.Random(0xB38); cases = []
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
        c = len(bang_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 30, f"fuzz {nm} bounded bang={c}<=30"
        print(f"  FUZZ {nm} len={len(data)} bang->{c} (base14) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces bang-count x14 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; classes 5/6/2/1 sum14, malloc x1")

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
