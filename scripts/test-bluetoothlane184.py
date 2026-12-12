#!/usr/bin/env python3
"""BLUETOOTHLANE184 harness: row@0x4a3f0 FULL + prev@0x47448 neighbors + WdfControlDeviceInitAllocate recheck + UnregLTE census + fuzz (stdlib).

Basis quoted from lane183 (scripts/test-bluetoothlane183.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; [coex] exact-substring census x19 whole sys; leading-star regex \\[coex\\](\\*+)
(lane36 basis). Methods: CS substring containment whole sys; neighbors = adjacent maximal A-runs
in file order; gaps = start-offset arithmetic.
Seed: --seed flips coex-count 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane184/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane184"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE184-SYSOK-COEX19-UNREGLTE1-ROW4A3F0-FUZZ12"
STARS_LANE183 = [10, 10, 5, 11, 13, 14, 9, 9, 8, 10, 8, 10, 10, 13, 13, 12, 12, 5, 12]
ROW4A3F0 = (0x4A3F0, 49, "Unregister LTE Coex pnp Call back fail, error:%X.")
NEXT4A3F0 = (0x4A428, 26, "FdoDevSelfManagedIoCleanup")
PREV474D0 = (0x47448, 44, "[coex]**********CoexIoWdmIrpPreprocess Exit:")
WDFCTRLALLOC = (0x474D0, 43, "WdfControlDeviceInitAllocate fail, error=%X")
COEX19_OFFS = [0x47410, 0x47448, 0x586E8, 0x58730, 0x58E98, 0x58ED0, 0x58F08, 0x58F48, 0x58FA0,
               0x58FD0, 0x59018, 0x59048, 0x59080, 0x590A8, 0x59110, 0x593E0, 0x59430, 0x59460, 0x594A0]
SL_LO, SL_HI = 0x47400, 0x59500
STAR_RE = re.compile(r"\[coex\](\*+)")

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

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    print("TASK1 re-derive [coex]x19 whole sys (drift headline count):")
    coex = coex_runs(sd)
    exp_n = 20 if flip_first else 19
    assert len(coex) == exp_n, f"[coex] runs x{exp_n} (baseline x19 expect; seed flips to 20; drift headline if !=19)"
    assert [s for s, _, _ in coex] == COEX19_OFFS, "coex19 offsets exact MATCH lane183 (no drift)"
    stars = [stars_of(t) for _, _, t in coex]
    assert stars == STARS_LANE183 and sum(stars) == 194, "star list/sum MATCH lane183 (no drift)"
    print(f"  COEX19 count={len(coex)} offsets+star-list MATCH lane183 (no drift); star-sum=194")
    print("TASK2 row@0x4a3f0 FULL vs lane183 next-token (agree plainly) + prev==row@4a3d0 plainly + '%X' count + next-A (<=60c log+brief) + gap:")
    idx2 = [j for j, r in enumerate(ar) if r[0] == 0x4A3F0]
    assert len(idx2) == 1, "row@0x4a3f0 x1 exact"
    i2 = idx2[0]
    assert (ar[i2][0], ar[i2][1] - ar[i2][0], ar[i2][2]) == ROW4A3F0, "row@0x4a3f0 offset/len49/text AGREE lane183 plainly (no drift)"
    assert ar[i2 - 1][0] == 0x4A3D0, "prev==row@0x4a3d0 recheck YES plainly"
    t2 = ar[i2][2]
    assert t2.count("%X") == 1, "'%X' count x1 exact plainly (derived actuals)"
    nxt2 = (ar[i2 + 1][0], ar[i2 + 1][1] - ar[i2 + 1][0], ar[i2 + 1][2])
    assert nxt2 == NEXT4A3F0, "next-A @0x4a428 len26 text exact (derived actuals)"
    gap2 = nxt2[0] - 0x4A3F0
    assert gap2 == 56, "gap next-start minus 0x4a3f0 = 56B exact plainly"
    print(f"  ROW4A3F0 @{hex(ar[i2][0])} len={ROW4A3F0[1]} pctX-count={t2.count('%X')} {t2!r} (<=80c) AGREE plainly; prev@{hex(ar[i2-1][0])} YES plainly")
    print(f"  NEXT4A3F0 @{hex(nxt2[0])} {nxt2[2][:60]!r} (<=60c); gap=0x4a428-0x4a3f0={gap2}B plainly")
    print("TASK3 prev-of-474d0: maximal A-run>=6 immediately before @0x474d0 offset/len + FULL (<=80c log; brief <=60c) + gap + next==WdfControlDeviceInitAllocate recheck:")
    idx3 = [j for j, r in enumerate(ar) if r[0] == 0x474D0]
    assert len(idx3) == 1, "row@0x474d0 x1 exact"
    j3 = idx3[0]
    prev3 = (ar[j3 - 1][0], ar[j3 - 1][1] - ar[j3 - 1][0], ar[j3 - 1][2])
    assert prev3 == PREV474D0, "prev-of-474d0 @0x47448 len44 text exact (derived actuals)"
    gap3 = 0x474D0 - prev3[0]
    assert gap3 == 136, "gap 0x474d0-prev-start=136B exact plainly"
    assert ar[j3][0] == 0x474D0, "next==WdfControlDeviceInitAllocate@0x474d0 recheck YES plainly"
    print(f"  PREV474D0 @{hex(prev3[0])} len={prev3[1]} gap={gap3}B {prev3[2]!r} (<=80c log; <=60c brief); next==WdfControlDeviceInitAllocate@0x474d0 YES plainly")
    print("TASK4 WdfControlDeviceInitAllocate row recheck len43 (numbers only) + next==CreateCoexControlDevObject@47500 recheck + gap (0x47500 basis):")
    assert (ar[j3][0], ar[j3][1] - ar[j3][0], ar[j3][2]) == WDFCTRLALLOC, "WdfControlDeviceInitAllocate @0x474d0 len43/text exact MATCH lane183 plainly (no drift)"
    assert ar[j3 + 1][0] == 0x47500, "next==CreateCoexControlDevObject@0x47500 recheck YES plainly"
    gap4 = ar[j3 + 1][0] - 0x474D0
    assert gap4 == 48, "gap 0x47500-0x474d0=48B exact plainly (lane183 basis CONFIRMED)"
    print(f"  WDFCTRLALLOC @{hex(WDFCTRLALLOC[0])} len={WDFCTRLALLOC[1]} (numbers only; lane183 token actuals stated); next@{hex(ar[j3+1][0])} YES plainly; gap=0x47500-0x474d0={gap4}B plainly")
    print("TASK5 Unregister LTE Coex pnp Call back fail CS run-census whole sys (derive actuals only) + @0x4a3f0 membership:")
    ul = find(sd, "Unregister LTE Coex pnp Call back fail")
    assert [s for s, _, _ in ul] == [0x4A3F0] and len(ul) == 1, "UnregLTE x1 exact plainly (derive actuals only)"
    memb = any(s == 0x4A3F0 for s, _, _ in ul)
    assert memb, "@0x4a3f0 membership YES plainly"
    print(f"  UNREGLTE count={len(ul)} offsets {[hex(s) for s, _, _ in ul]}; @0x4a3f0 membership=YES plainly")
    print("TASK6 FUZZ rng=random.Random(0xBC38) mutated big-slice copies x12 (6 trunc + 6 flip, hot rows incl 0x474b0-0x474d0 + 0x4a3d0-0x4a420) -> coex extractor, bounded <=25:")
    buf = sd[SL_LO:SL_HI]
    base = len(coex_runs(buf))
    assert base == 19, f"slice baseline [coex] x19 verbatim {base}"
    rng = random.Random(0xBC38); cases = []
    hot = [o - SL_LO for o in (0x47448, 0x474D0, 0x47500, 0x4A3D0, 0x4A3F0, 0x4A428)]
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
    for idx6, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx6:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(coex_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 25, f"fuzz {nm} bounded coex={c}<=25"
        print(f"  FUZZ {nm} len={len(data)} coex->{c} (base19) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces coex19 x19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; row4a3f0 agree pctX1 next gap56, prev474d0 gap136, wdfctrlalloc next gap48, unreglte1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: coex-count expectation 19->20\n")
            check_live(flip_first=True)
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
