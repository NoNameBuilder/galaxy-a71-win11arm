#!/usr/bin/env python3
"""BLUETOOTHLANE45 harness: row@0x590a8 full/stars/token + gap to next@0x59110 + HandleBluetoothHciEvent census + fuzz (stdlib).

Basis quoted from lane44 (scripts/test-bluetoothlane44.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis); middle-token regex \\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30/32 basis).
Methods: CS substring containment whole sys; gaps/intervening = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane45/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane45"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE45-SYSOK-COEX19-ROW590A8ST13-GAP104-FUZZ12"
STARS_LANE44 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW590A8 = (0x590A8, 53, 13, "enter", "[coex]*************enter fun HandleBluetoothHciEvent ")
NEXT_ROW = (0x59110, 69, 13, "HandleBluetoothHciEvent", "[coex]*************HandleBluetoothHciEvent cmd._oid = 0 return false ")
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
def find(data, sub):
    return [(s, e - s, t) for s, e, t in aruns(data) if sub in t]
def stars_of(t):
    m = STAR_RE.search(t)
    return len(m.group(1)) if m else -1
def token_of(t):
    m = TOK_RE.search(t)
    return m.group(1) if m else None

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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane44 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE44 and sum(stars) == 194, "star list/sum MATCH lane44 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane44 (no drift); star-sum=194")
    # Task 2: row@0x590a8 recheck
    print(r"TASK2 row@0x590a8 FULL recheck vs lane44 head (agree/differ plainly) + len/stars (regex \[coex\](\*+))/token:")
    sel = [i for i, r in enumerate(coex) if r[0] == 0x590A8]
    assert len(sel) == 1, "row@0x590a8 x1 (drift headline)"
    i = sel[0]; s, ln, t = coex[i]
    assert (s, ln, stars[i], token_of(t), t) == ROW590A8, "row@0x590a8 offset/len53/stars13/token-enter/text AGREE lane44 plainly (no drift)"
    print(f"  ROW @{hex(s)} len={ln} stars={stars[i]} token={token_of(t)!r} {t!r} AGREE plainly")
    # Task 3: next-row gap
    print("TASK3 next-row gap: next offset (0x59110 candidate) + start-diff (104 candidate) + intervening (51 candidate):")
    nxt = coex[i + 1]
    assert nxt[0] == 0x59110, "next offset 0x59110 exact (candidate CONFIRMED)"
    gap = nxt[0] - s
    intervening = nxt[0] - (s + ln)
    assert (gap, intervening) == (104, 51), "gap104 + intervening51 exact (candidates CONFIRMED)"
    print(f"  GAP next@{hex(nxt[0])} start-diff=0x59110-0x590a8={gap}B plainly; intervening=0x59110-(0x590a8+53)={intervening}B plainly")
    # Task 4: next row detail
    print("TASK4 next-row detail: offset/len/FULL verbatim + token (HandleBluetoothHciEvent candidate) + stars:")
    ns, nln, nt = nxt
    assert (ns, nln, stars[i + 1], token_of(nt), nt) == NEXT_ROW, "next-row (offset,len69,stars13,token,text) exact (candidate CONFIRMED)"
    print(f"  NEXT @{hex(ns)} len={nln} stars={stars[i+1]} token={token_of(nt)!r} {nt!r} (<=80c)")
    # Task 5: Handle census
    print("TASK5 HandleBluetoothHciEvent CS census whole sys (expect2 candidate plainly): offsets + memberships ea:")
    handle = find(sd, "HandleBluetoothHciEvent")
    assert [s for s, _, _ in handle] == [0x590A8, 0x59110] and len(handle) == 2, "Handle CS x2 offsets exact (expect2 CONFIRMED)"
    m_a = any(s == 0x590A8 for s, _, _ in handle)
    m_b = any(s == 0x59110 for s, _, _ in handle)
    assert m_a and m_b, "memberships @0x590a8=YES @next=YES plainly ea"
    for s, ln, t in handle:
        print(f"  HANDLE @{hex(s)} len={ln} token={token_of(t)!r} {t!r}")
    print(f"  HANDLE count={len(handle)} offsets {[hex(s) for s, _, _ in handle]}; @0x590a8=YES @0x59110=YES plainly")
    # Task 6: fuzz
    print("TASK6 FUZZ rng=random.Random(0xB49) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x59000-0x59180) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB49); cases = []
    hot = [o - SL_LO for o in COEX19_OFFS if 0x59000 <= o < 0x59180]
    assert len(hot) == 5, "fuzz hot rows in named region x5 exact"
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}inhot", bytes(m)))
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
    print(f"live OK: {VERDICT}; row590a8 stars13, gap104/51, handle2")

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
