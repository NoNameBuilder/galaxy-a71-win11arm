#!/usr/bin/env python3
"""BLUETOOTHLANE35 harness: RestoreCoexSendData census + CHANNEL row/neighbors + fuzz (stdlib).

Basis quoted from lane34 (scripts/test-bluetoothlane34.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] census x19; mid-tail CHANNEL @0x59048 len49 placeholders [%d];
RestoreCoexSendData middle-token x2 (lane30 basis); token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_*)
(lane30 quoted); placeholders regex %[0-9a-zA-Z%]* wide (lane23 basis).
Seed: --seed flips Restore-count expectation 2->3 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane35/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane35"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE35-SYSOK-CHAN49-RESTORE2-NEIGHBORS-FUZZ12"
CHAN = (0x59048, 49, "[coex]**********ATH_PAL_IOCTL_DEVICE_CHANNEL = %d")
RESTORE2 = [(0x58F48, 42, "[coex]*********RestoreCoexSendData********"),
            (0x59080, 36, "[coex]**********RestoreCoexSendData.")]
STOP_ROW = (0x59018, "[coex]********ATH_PAL_IOCTL_DEVICE_STOP ,")
SL_LO, SL_HI = 0x58F00, 0x59150
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")
PH_RE = re.compile(r"%[0-9a-zA-Z%]*")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def find(data, sub):
    return [(s, e - s, t) for s, e, t in aruns(data) if sub in t]
def token_of(t):
    m = TOK_RE.search(t)
    return m.group(1) if m else None
def restore_count(data):
    return sum(1 for _, _, t in aruns(data) if "RestoreCoexSendData" in t)

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: CHANNEL recheck
    print("TASK1 CHANNEL row re-derive: offset/len/FULL text recheck (@0x59048/49 drift headline) + placeholders:")
    sel = [r for r in ar if r[0] == 0x59048]
    assert len(sel) == 1, "CHANNEL start @0x59048 x1 (drift headline if !=0x59048)"
    s, e, t = sel[0]
    assert (s, e - s, t) == CHAN, "CHANNEL offset/len/text exact MATCH lane34 (no drift)"
    ph = PH_RE.findall(t)
    assert ph == ["%d"], "CHANNEL placeholders [%d] exact"
    print(f"  CHAN @{hex(s)} len={e-s} placeholders={ph} {t!r}")
    # Task 2: Restore census (seed flips here)
    print("TASK2 RestoreCoexSendData CS census whole sys: count actual + ALL verbatim + token-after-stars per row:")
    rest = find(sd, "RestoreCoexSendData")
    exp_n = 3 if flip_first else 2
    assert len(rest) == exp_n, f"Restore runs x{exp_n} (baseline x2 expect; seed flips to 3; actuals plainly)"
    assert rest == RESTORE2, "Restore2 table exact"
    toks = [token_of(t) for _, _, t in rest]
    assert toks == ["RestoreCoexSendData", "RestoreCoexSendData"], "token-after-stars == RestoreCoexSendData both rows exact"
    for (s, ln, t), tk in zip(rest, toks):
        print(f"  RESTORE @{hex(s)} len={ln} token={tk!r} {t!r}")
    print(f"  RESTORE count={len(rest)} (expect2 candidate CONFIRMED); in-window row @0x58f48 text above <=120c")
    # Task 3: CHANNEL neighbors
    print("TASK3 CHANNEL neighbors (prev/next A-runs>=6 file-order, <=80c): prev==STOP? next==Restore?")
    i = ar.index(sel[0])
    prev_r, next_r = ar[i - 1], ar[i + 1]
    assert (prev_r[0], prev_r[2]) == STOP_ROW, "prev == STOP-row @0x59018 exact"
    assert (next_r[0], next_r[2]) == (0x59080, "[coex]**********RestoreCoexSendData."), "next == Restore-row @0x59080 exact"
    print(f"  NB prev-A @{hex(prev_r[0])} {prev_r[2][:80]!r} (<=80c) prev==STOP@0x59018-row YES plainly")
    print(f"  NB next-A @{hex(next_r[0])} {next_r[2][:80]!r} (<=80c) next==Restore@0x59080-row YES plainly")
    # Task 4: DEVICE_CHANNEL census
    print("TASK4 DEVICE_CHANNEL CS census whole sys: count + texts (<=3) + CHANNEL membership + _CHANNEL token rows:")
    dc = find(sd, "DEVICE_CHANNEL")
    assert dc == [CHAN], "DEVICE_CHANNEL x1 exact (CHANNEL row only)"
    coex = [(s, e - s, t) for s, e, t in ar if "[coex]" in t]
    chan_toks = [s for s, _, t in coex if token_of(t) == "ATH_PAL_IOCTL_DEVICE_CHANNEL"]
    assert chan_toks == [0x59048], "_CHANNEL-token rows in coex19 x1 (@0x59048) exact (candidate CONFIRMED)"
    for s, ln, t in dc:
        print(f"  DEVCHAN @{hex(s)} len={ln} {t!r}")
    print(f"  DEVCHAN count={len(dc)} CHANNEL-row membership YES; _CHANNEL token rows x{len(chan_toks)} @0x59048")
    # Task 5: fuzz (slice [0x58f00,0x59150) contains both Restore rows; baseline Restore x2)
    print("TASK5 FUZZ rng=random.Random(0xB3F) mutated slice copies x12 (6 trunc + 6 flip in 0x58f00-0x59150 bytes) -> extractor, bounded <=10:")
    buf = sd[SL_LO:SL_HI]
    base = restore_count(buf)
    assert base == 2, f"slice baseline Restore-count x2 verbatim (task2 number) {base}"
    rng = random.Random(0xB3F); cases = []
    hot = [o - SL_LO for o, _, _ in RESTORE2] + [CHAN[0] - SL_LO]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}inrestore", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = restore_count(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 10, f"fuzz {nm} bounded Restore={c}<=10"
        print(f"  FUZZ {nm} len={len(data)} Restore->{c} (base2) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces Restore-count x2 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; neighbors STOP/Restore YES, DEVCHAN x1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: Restore-count expectation 2->3\n")
            check_live(flip_first=True)  # must FAIL at Task2 Restore assert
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
