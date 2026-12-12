#!/usr/bin/env python3
"""BLUETOOTHLANE17 harness: ++ x9 / -- x7 full lists + stem families + single +/- + fuzz (stdlib).

Basis quoted from lane16 (scripts/test-bluetoothlane16.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
suffix by full-text endswith('++')/endswith('--'); ++ x9 distinct9, -- x7, SlimBusCI subsets 5/4.
Stem method: stem = text minus trailing '++' (resp '--') — exactly 2 chars removed, so
'Cherokee_SlimBusAudioStart ++' stem keeps its trailing space ('...Start '); stems compared exact.
Bare co-present: an A-run whose full text == stem exists (exact string). Single +/-: endswith
'+' and not '++' (resp '-' not '--'). Seed: --seed flips ++-count expectation 9->10 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane17/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane17"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE17-SYSOK-PP9MM7-OVERLAP5-BARE1-SINGLE22-FUZZ12"
PP9 = [(0x4C9A8, "IOCTL_BTFTM_HCI_WRITE:++"), (0x4CAC0, "IOCTL_BTFTM_HCI_READ++"),
       (0x51808, "Cherokee_SlimBusQueryInterface ++"), (0x51F48, "Cherokee_SlimBusAudioStart ++"),
       (0x52248, "Cherokee_SlimBusAudioStop ++"), (0x52FC8, "EnableSlimbus++"),
       (0x53018, "DisableSlimbus++"), (0x58C00, "ShowRecList: dump++"),
       (0x58E68, "SaveCoexSendData++")]
MM7 = [(0x4C9E0, "IOCTL_BTFTM_HCI_WRITE--"), (0x52228, "Cherokee_SlimBusAudioStart --"),
       (0x52860, "Cherokee_SlimBusAudioStop --"), (0x53008, "EnableSlimbus--"),
       (0x53030, "DisableSlimbus--"), (0x58D20, "ShowRecList:dump--"),
       (0x58E80, "SaveCoexSendData--")]
OVERLAP5 = ["Cherokee_SlimBusAudioStart ", "Cherokee_SlimBusAudioStop ", "DisableSlimbus",
            "EnableSlimbus", "SaveCoexSendData"]  # exact stems (Audio stems keep trailing space)
SINGLE_P = [(0x4E398, "diagDataListenerRoutine+"), (0x4E5C8, "notificationDiagRouterChange+")]
SINGLE_M = [(0x4E5A8, "diagDataListenerRoutine-"), (0x4E718, "notificationDiagRouterChange-")]
SL_LO, SL_HI = 0x4C000, 0x59000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: ++ list + stems
    print("TASK1 ++ list: maximal A-runs>=6 ending '++' (endswith); stem = text[:-2] (trailing 2 chars removed):")
    pp = [(s, t) for s, _, t in ar if t.endswith("++")]
    exp_pp = 10 if flip_first else 9
    assert len(pp) == exp_pp, f"++ runs x{exp_pp} (baseline x9; seed flips to 10)"
    assert pp == PP9, "++9 table exact"
    pstems = [t[:-2] for _, t in pp]
    assert len(set(pstems)) == 9, "++ stems distinct x9 exact (no drift)"
    for s, t in pp:
        print(f"  PP @{hex(s)} stem={t[:-2]!r} {t!r}")
    print(f"  PP stems distinct x{len(set(pstems))}: {sorted(set(pstems))}")
    # Task 2: -- list + overlap
    print("TASK2 -- list: maximal A-runs>=6 ending '--'; stems distinct; exact stem overlap ++stems & --stems:")
    mm = [(s, t) for s, _, t in ar if t.endswith("--")]
    assert mm == MM7, "--7 table exact"
    mstems = [t[:-2] for _, t in mm]
    assert len(set(mstems)) == 7, "-- stems distinct x7 exact"
    for s, t in mm:
        print(f"  MM @{hex(s)} stem={t[:-2]!r} {t!r}")
    overlap = sorted(set(pstems) & set(mstems))
    assert overlap == sorted(OVERLAP5), "stem overlap x5 exact (Audio stems carry trailing space; SaveCoexSendData beyond candidates)"
    print(f"  OVERLAP ++stems∩--stems x{len(overlap)}: {overlap}")
    print(f"  PP-only stems x{len(set(pstems)-set(mstems))}: {sorted(set(pstems)-set(mstems))}")
    print(f"  MM-only stems x{len(set(mstems)-set(pstems))}: {sorted(set(mstems)-set(pstems))} (WRITE colon / ShowRecList space diffs break equality)")
    # Task 3: stem families
    print("TASK3 stem families: stems with BOTH ++ and -- forms (=overlap) + bare co-presence (run text == stem exact):")
    both = overlap
    assert len(both) == 5, "both-forms stems x5 exact"
    texts = {t for _, _, t in ar}
    bare = {st: [s for s, _, t in ar if t == st] for st in set(pstems) | set(mstems)}
    bare_present = sorted(st for st, offs in bare.items() if offs)
    assert bare_present == ["EnableSlimbus"] and bare["EnableSlimbus"] == [0x52FF8], "bare co-present stems x1 EnableSlimbus @0x52ff8 exact"
    print(f"  FAM both-++-and---forms stems x{len(both)}: {both}")
    print(f"  FAM bare-co-present stems x{len(bare_present)}: {bare_present} (Audio stems' bare runs lack trailing space, so stem!=bare-text: not counted)")
    # Task 4: single +/- endings
    print("TASK4 other suffix forms: A-runs>=6 ending '+' single (not '++') / '-' single (not '--') counts:")
    sp1 = [(s, t) for s, _, t in ar if t.endswith("+") and not t.endswith("++")]
    sm1 = [(s, t) for s, _, t in ar if t.endswith("-") and not t.endswith("--")]
    assert sp1 == SINGLE_P and sm1 == SINGLE_M, "single+/- tables x2/x2 exact"
    for s, t in sp1: print(f"  SINGP @{hex(s)} {t!r}")
    for s, t in sm1: print(f"  SINGM @{hex(s)} {t!r}")
    print(f"  SING counts single-+ x{len(sp1)} single--(minus) x{len(sm1)} (++/-- endings excluded explicitly)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB27) mutated sys-slice copies x12 (6 trunc + 6 flip in suffix-run bytes) -> suffix extractor, bounded <=20:")
    buf = sd[SL_LO:SL_HI]
    def suf_counts(data):
        rs = [t for _, _, t in aruns(data)]
        return (sum(1 for t in rs if t.endswith("++")), sum(1 for t in rs if t.endswith("--")))
    base = suf_counts(buf)
    assert base == (9, 7), f"slice baseline ++9/--7 verbatim {base}"
    rng = random.Random(0xB27); cases = []
    hot = [o - SL_LO for o, _ in PP9 + MM7]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}insuffix", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = suf_counts(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 20 and c[1] <= 20, f"fuzz {nm} bounded {c}<=20"
        print(f"  FUZZ {nm} len={len(data)} (++-,--)->{c} (base(9,7)) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces ++9 count verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; overlap5 incl SaveCoexSendData, bare EnableSlimbus only")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: ++-count expectation 9->10\n")
            check_live(flip_first=True)  # must FAIL at Task1 ++ assert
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
