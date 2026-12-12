#!/usr/bin/env python3
"""BLUETOOTHLANE18 harness: diag single +/- pairs + IOCTL stem mismatch + ShowRecList/SaveCoex + fuzz (stdlib).

Basis quoted from lane17 (scripts/test-bluetoothlane17.py): maximal A-runs>=6 in qcbtfmuart7150.sys;
single-+ = endswith('+') and not '++' (resp single--minus); stem for single = text[:-1] (1 char
removed); ++/-- stems = text[:-2]. First-diff index = first 0-based index where stems differ, or
len(shorter) when shorter is a prefix of longer (char reported as END on shorter side).
Substring searches are exact-case on decoded A-run texts. Seed: --seed flips diag-plus count 2->3.
Scratch tmp/phase-bluetoothlane18/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane18"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE18-SYSOK-DIAG22-WRITEDIFF21-READ1-SAVE2-FUZZ12"
DIAG_P = [(0x4E398, 24, "diagDataListenerRoutine+"), (0x4E5C8, 29, "notificationDiagRouterChange+")]
DIAG_M = [(0x4E5A8, 24, "diagDataListenerRoutine-"), (0x4E718, 29, "notificationDiagRouterChange-")]
WRITE_PP = (0x4C9A8, "IOCTL_BTFTM_HCI_WRITE:++")
WRITE_MM = (0x4C9E0, "IOCTL_BTFTM_HCI_WRITE--")
READ1 = [(0x4CAC0, 22, "IOCTL_BTFTM_HCI_READ++")]
SHOW2 = [(0x58C00, 19, "ShowRecList: dump++"), (0x58D20, 18, "ShowRecList:dump--")]
SAVE2 = [(0x58E68, 18, "SaveCoexSendData++"), (0x58E80, 18, "SaveCoexSendData--")]
SL_LO, SL_HI = 0x4C000, 0x4F000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def first_diff(a, b):
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]: return i
    return n  # shorter is prefix of longer
def suf_counts(data):
    rs = [t for _, _, t in aruns(data)]
    return (sum(1 for t in rs if t.endswith("+") and not t.endswith("++")),
            sum(1 for t in rs if t.endswith("-") and not t.endswith("--")),
            sum(1 for t in rs if t.endswith("++")),
            sum(1 for t in rs if t.endswith("--")))

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: diag pairs
    print("TASK1 diag pairs: A-runs ending single '+' / single '-' (lane17 method); stem=text[:-1], gaps=minus_off-plus_off:")
    dp = [(s, e - s, t) for s, e, t in ar if t.endswith("+") and not t.endswith("++")]
    dm = [(s, e - s, t) for s, e, t in ar if t.endswith("-") and not t.endswith("--")]
    exp_p = 3 if flip_first else 2
    assert len(dp) == exp_p, f"diag-plus runs x{exp_p} (baseline x2; seed flips to 3; drift headline if !=2)"
    assert dp == DIAG_P and dm == DIAG_M, "diag +/- tables exact"
    for s, ln, t in dp: print(f"  DIAGP @{hex(s)} len={ln} {t!r}")
    for s, ln, t in dm: print(f"  DIAGM @{hex(s)} len={ln} {t!r}")
    rows = []
    for s, _, t in dp:
        stem = t[:-1]
        m = [(s2, s2 - s) for s2, _, t2 in dm if t2[:-1] == stem]
        assert len(m) == 1, f"stem {stem!r} exactly one minus partner"
        rows.append((stem, s, m[0][0], m[0][1]))
    assert rows == [("diagDataListenerRoutine", 0x4E398, 0x4E5A8, 528),
                    ("notificationDiagRouterChange", 0x4E5C8, 0x4E718, 336)], "diag stem pairings+gaps exact"
    for stem, po, mo, gap in rows:
        print(f"  PAIR stem={stem!r} plus@{hex(po)} minus@{hex(mo)} gap={gap}B (stem equality exact)")
    # Task 2: IOCTL WRITE mismatch + READ
    print("TASK2 IOCTL mismatch: re-extract WRITE ++/-- full texts; first-diff between stems (0-based); READ counterpart search:")
    wpp = [r for r in ar if r[2] == WRITE_PP[1]]
    wmm = [r for r in ar if r[2] == WRITE_MM[1]]
    assert len(wpp) == 1 and wpp[0][0] == WRITE_PP[0] and len(wmm) == 1 and wmm[0][0] == WRITE_MM[0], "WRITE runs exact"
    spa, smm = WRITE_PP[1][:-2], WRITE_MM[1][:-2]
    assert (spa, smm) == ("IOCTL_BTFTM_HCI_WRITE:", "IOCTL_BTFTM_HCI_WRITE"), "WRITE stems exact (colon vs none)"
    i = first_diff(spa, smm)
    assert i == 21 and spa.startswith(smm) and spa[21] == ":" and len(smm) == 21, "WRITE first-diff idx21 ':'-vs-END exact"
    print(f"  WRITE pp@{hex(wpp[0][0])} {WRITE_PP[1]!r} stem={spa!r} len={len(spa)}")
    print(f"  WRITE mm@{hex(wmm[0][0])} {WRITE_MM[1]!r} stem={smm!r} len={len(smm)}")
    print(f"  WRITE first-diff index={i} (0-based): ++-stem char=':' --stem char=END (shorter stem is prefix of longer)")
    read_runs = [(s, e - s, t) for s, e, t in ar if "IOCTL_BTFTM_HCI_READ" in t]
    assert read_runs == READ1, "READ-containing runs x1 exact (++/-- counterpart search)"
    for s, ln, t in read_runs: print(f"  READ @{hex(s)} len={ln} {t!r}")
    print("  READ counterpart statement: NO '--' and NO bare IOCTL_BTFTM_HCI_READ run exists (only the ++ run above)")
    # Task 3: ShowRecList pair
    print("TASK3 ShowRecList runs (A-runs containing exact substring): ALL verbatim + suffix class + stem first-diff:")
    show = [(s, e - s, t) for s, e, t in ar if "ShowRecList" in t]
    assert show == SHOW2, "ShowRecList runs x2 exact"
    for s, ln, t in show:
        suf = "++" if t.endswith("++") else ("--" if t.endswith("--") else "bare")
        print(f"  SHOW @{hex(s)} len={ln} suffix={suf} {t!r}")
    s_pre, s_mmm = SHOW2[0][2][:-2], SHOW2[1][2][:-2]
    j = first_diff(s_pre, s_mmm)
    assert (s_pre, s_mmm, j) == ("ShowRecList: dump", "ShowRecList:dump", 12) and s_pre[12] == " " and s_mmm[12] == "d", "ShowRecList stem diff idx12 space-vs-d exact"
    print(f"  SHOW stems pp={s_pre!r} mm={s_mmm!r} first-diff index={j}: ' ' (space, ++ stem) vs 'd' (-- stem), plainly a single-space insertion diff")
    # Task 4: SaveCoex triple check
    print("TASK4 SaveCoexSendData runs (containing exact substring): ALL verbatim offset-sorted; bare-form exists?")
    save = [(s, e - s, t) for s, e, t in ar if "SaveCoexSendData" in t]
    assert save == SAVE2, "SaveCoex runs x2 exact (++-- pair)"
    for s, ln, t in save: print(f"  SAVE @{hex(s)} len={ln} {t!r}")
    bare_save = [r for r in ar if r[2] == "SaveCoexSendData"]
    assert bare_save == [], "SaveCoex bare form x0 exact"
    print(f"  SAVE x{len(save)} ++/-- pair only; bare-form exists=NO (x0)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB28) mutated sys-slice copies x12 (6 trunc + 6 flip in diag/IOCTL bytes) -> suffix/stem, bounded <=10:")
    buf = sd[SL_LO:SL_HI]
    base = suf_counts(buf)
    assert base == (2, 2, 2, 1), f"slice baseline (single+,single-,++,--) verbatim {base} incl diag-plus x2"
    rng = random.Random(0xB28); cases = []
    hot = [o - SL_LO for o, _, _ in DIAG_P + DIAG_M] + [WRITE_PP[0] - SL_LO, WRITE_MM[0] - SL_LO, READ1[0][0] - SL_LO]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 30)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}indiag", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = suf_counts(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and all(v <= 10 for v in c), f"fuzz {nm} bounded {c}<=10"
        print(f"  FUZZ {nm} len={len(data)} (+,-,++,--)->{c} (base(2,2,2,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces diag-plus count x2 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; diag gaps 528/336, WRITE diff@21, READ ++-only")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: diag-plus expectation 2->3\n")
            check_live(flip_first=True)  # must FAIL at Task1 diag-plus assert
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
