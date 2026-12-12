#!/usr/bin/env python3
"""BLUETOOTHLANE33 harness: ProcessHciEvent x3 + HandleBluetoothHciEvent x2 (substring) + tail cluster + fuzz (stdlib).

Basis quoted from lane32 (scripts/test-bluetoothlane32.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; middle-token regex
\\[coex\\]\\*+([A-Za-z_][A-Za-z0-9_]*) (lane30 basis) — token counts differ from CS-substring
counts (enter-rows embed later tokens as substrings). Methods: CS substring containment whole
sys; gaps = consecutive start-offset diffs. Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane33/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane33"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE33-SYSOK-COEX19-PROC3-GAP48-64-TAIL4-FUZZ12"
PROC3 = [(0x59430, 44, "[coex]************enter fun ProcessHciEvent "),
         (0x59460, 53, "[coex]*****ProcessHciEvent pdata = null return false "),
         (0x594A0, 78, "[coex]************enter fun ProcessHciEvent pEvent->length <= 0 return false  ")]
HANDLE2 = [(0x590A8, 53, "[coex]*************enter fun HandleBluetoothHciEvent "),
           (0x59110, 69, "[coex]*************HandleBluetoothHciEvent cmd._oid = 0 return false ")]
TAIL4_OFFS = [0x593E0, 0x59430, 0x59460, 0x594A0]
TAIL4_GAPS = [80, 48, 64]
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
TOK_RE = re.compile(r"\[coex\]\*+([A-Za-z_][A-Za-z0-9_]*)")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def coex_runs(data):
    return [(s, e - s, t) for s, e, t in aruns(data) if "[coex]" in t]
def find(data, sub):
    return [(s, e - s, t) for s, e, t in aruns(data) if sub in t]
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
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane32 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets MATCH lane32 (no drift)")
    # Task 2: Process3
    print("TASK2 ProcessHciEvent x3 CS whole sys: ALL FULL verbatim + start-gaps + max-row recheck vs lane31:")
    proc = find(sd, "ProcessHciEvent")
    assert proc == PROC3, "Process3 table exact"
    gaps = [proc[i + 1][0] - proc[i][0] for i in range(2)]
    assert gaps == [48, 64], "Process start-gaps 48/64 exact"
    assert proc[2][2] == "[coex]************enter fun ProcessHciEvent pEvent->length <= 0 return false  ", "@0x594a0 vs lane31 max-row AGREE exact"
    for s, ln, t in proc:
        print(f"  PROC @{hex(s)} len={ln} token={token_of(t)!r} {t!r}")
    print(f"  PROC gaps={gaps} (0x59460-0x59430=48, 0x594a0-0x59460=64); @0x594a0 vs lane31 max-row AGREE plainly")
    # Task 3: Handle2
    print("TASK3 HandleBluetoothHciEvent x2 CS: FULL verbatim + middle-token per row + start gap arithmetic:")
    handle = find(sd, "HandleBluetoothHciEvent")
    assert handle == HANDLE2, "Handle2 table exact"
    toks = [token_of(t) for _, _, t in handle]
    assert toks == ["enter", "HandleBluetoothHciEvent"], "tokens enter-row='enter', token-row='HandleBluetoothHciEvent' exact"
    gap = handle[1][0] - handle[0][0]
    assert gap == 104, "gap 0x59110-0x590a8=104 exact"
    for (s, ln, t), tk in zip(handle, toks):
        print(f"  HANDLE @{hex(s)} len={ln} token={tk!r} {t!r}")
    print(f"  HANDLE tokens enter-row token='enter' token-row token='HandleBluetoothHciEvent' plainly; gap token-enter start = 0x59110-0x590a8 = {gap}B")
    # Task 4: tail cluster
    print(f"TASK4 tail cluster: [coex] rows start >= {hex(0x593E0)} (from task1 table): count/offsets/gaps/'%'-rows:")
    tail = [r for r in coex if r[0] >= 0x593E0]
    assert [s for s, _, _ in tail] == TAIL4_OFFS, "tail4 offsets exact"
    tgaps = [tail[i + 1][0] - tail[i][0] for i in range(len(tail) - 1)]
    assert tgaps == TAIL4_GAPS, "tail gaps exact"
    pct_rows = [(s, t) for s, _, t in tail if "%" in t]
    assert pct_rows == [], "tail '%' rows x0 exact"
    for s, ln, t in tail:
        print(f"  TAIL @{hex(s)} len={ln} pct={'Y' if '%' in t else 'n'} {t!r}")
    print(f"  TAIL count={len(tail)} offsets {[hex(x) for x in TAIL4_OFFS]} gaps={tgaps}; '%' rows x0 (statement: none contain '%')")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB3D) mutated big-slice copies x12 (6 trunc + 6 flip in [coex] bytes) -> extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xB3D); cases = []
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
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; proc gaps48/64, handle gap104, tail4 pct0")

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
