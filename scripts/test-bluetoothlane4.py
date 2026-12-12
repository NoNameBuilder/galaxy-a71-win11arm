#!/usr/bin/env python3
"""BLUETOOTHLANE4 harness: BTFMUART Files list + crnv cross-compare + AddVSC/Ext keys + fuzz (stdlib).

Basis quoted from lane3 (scripts/test-bluetoothlane3.py): sys cf02bd6e7d3275b22f522f9470c16cda2e633
692a21bc75532096bc99d842f2b 406280B; present-3 crnv11 2798B 206deb65..., crnv20 3936B 6c96fe06...,
crnv21 4710B b803e666...; ASCII>=6 runs occ 16/17/19 (distinct 16/16/18), UTF16>=4 2/2/3;
INF UTF-16 decoded 1-based lines; demanded distinct13 (lane2 method: space-free fw runs basename).
All re-derived/asserted here. NOTE: INF ':17 BTUART.Files = 13' is DestinationDirs dir-id 13,
NOT entry count: [BTUART.Files] section carries 11 entries (drift vs '13 entries' wording).
Run-set = distinct ASCII>=6 run texts. Seed: --seed flips crnv11 occ expectation 16->17 FAIL rc1.
Scratch tmp/phase-bluetoothlane4/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane4"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE4-SYSOK-FILES11OF13DIR-PRESENT11-COMMON8-LIT∩FILES3-FUZZ15"
FILES11 = [  # (INF line, name, same-dir size)
    (55, "crnv11.bin", 2798), (56, "crnv20.bin", 3936), (57, "crnv21.bin", 4710),
    (58, "crbtfw11.tlv", 29368), (59, "crbtfw20.tlv", 56180), (60, "crbtfw21.tlv", 230260),
    (61, "apnv10.bin", 1243), (62, "apnv11.bin", 4875),
    (63, "apbtfw10.tlv", 56052), (64, "apbtfw11.tlv", 230260),
    (66, "qcbtfmuart7150.sys", 406280)]
CRNV = {  # name: (size, sha, occ, distinct, u>=4, first16hex)
    "crnv11.bin": (2798, "206deb651dcfd187d1fd39f1f064af20324d1b4e28dcd72f5ed23bb8ef605d00", 16, 16, 2, "04ea0a00022709000200060000000000"),
    "crnv20.bin": (3936, "6c96fe067860a79813b466a1d4644dc2748a4191b21a986a44d2cc0fe6ccaca7", 17, 16, 2, "045c0f0002a50b000200060000000000"),
    "crnv21.bin": (4710, "b803e66675b06e4a18ffa0c41611e4792ee62c362e6d12f23610e53b2b9be08a", 19, 18, 3, "04621200022b0e000200060000000000"),
}
COMMON8 = sorted(["  0ffffffffff", "''7777g", "++DJGEEECDXWUTZY%@((9=9:::89DDCBEE$6",
                  "-.5*+01", "WWWwgggg", "f" * 10, "f" * 80, "gfVUEDEDED"])
PAIR_ONLY = {("crnv11.bin", "crnv20.bin"): 1, ("crnv11.bin", "crnv21.bin"): 0, ("crnv20.bin", "crnv21.bin"): 4}
UNIQUE_N = {"crnv11.bin": 7, "crnv20.bin": 3, "crnv21.bin": 6}
DEMANDED13 = ["H.data", "SSRDump_%4d%02d%02d_%02d-%02d-%02d-%03d.dat", "nvm_tlv_3.0.bin",
              "nvm_tlv_3.2.bin", "crnv32u.bin", "crbtnv10.bin", "crnv11.bin", "crnv20.bin",
              "crnv21.bin", "crnv30.bin", "crnv32.bin", "qcromebtfw_21.bin", "athlog.dat"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def uruns4(data):
    return [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    # Task 1: Files=13 destination + section entries + same-dir presence
    lines = (BTDIR / "qcbtfmuart7150.inf").read_bytes().decode("utf-16").splitlines()
    assert lines[16].strip() == "BTUART.Files = 13", ":17 DestinationDirs dir-id 13"
    assert lines[50].strip() == "CopyFiles = BTUART.Files", ":51 CopyFiles"
    assert lines[53].strip() == "[BTUART.Files]", ":54 section header"
    sec = [(i + 1, l.strip()) for i, l in enumerate(lines) if 54 < i + 1 < 67 and l.strip() and not l.strip().startswith("[")]
    parsed = [(n, t) for n, t in sec]
    assert [(n, t) for n, t in parsed] == [(n, nm) for n, nm, _ in FILES11], "Files section entries exact x11 (13=dir-id, DRIFT headline)"
    dirfiles = sorted(p.name for p in BTDIR.iterdir() if p.is_file())
    assert len(dirfiles) == 13, "same-dir file count x13 (11 listed + .cat/.inf)"
    print(f"  INF :17 {lines[16].strip()} :51 {lines[50].strip()} :54 {lines[53].strip()}")
    print(f"  DRIFT: '13' is DestinationDirs dir-id; [BTUART.Files] entries x{len(parsed)} (dir also holds x13 files incl .cat/.inf)")
    print(f"  CopyFiles destination section verbatim (header+lines, <=20):")
    for n in range(54, 67):
        print(f"    qcbtfmuart7150.inf:{n}: {lines[n-1]}")
    print(f"  same-dir files x{len(dirfiles)}: {dirfiles}")
    for n, nm, sz in FILES11:
        p = BTDIR / nm
        assert p.exists() and p.stat().st_size == sz, f"{nm} present same-dir size exact"
        if nm in CRNV:
            assert sha(p) == CRNV[nm][1], f"{nm} sha cross-check lane3 MATCH (drift if FAIL)"
        print(f"    FILES {nm} inf:{n} PRESENT same-dir size={sz}" + (f" sha256={CRNV[nm][1]}" if nm in CRNV else ""))
    print("  FILES table present x11/11 absent x0")
    # Task 2: crnv cross-compare
    print("TASK2 crnv ASCII>=6 run-sets (distinct texts); first16B hex = data[:16].hex() (32 chars)")
    seqs, sets = {}, {}
    for nm, (size, want, occ_n, dist_n, u_n, hex16) in CRNV.items():
        p = BTDIR / nm; d = p.read_bytes()
        assert p.stat().st_size == size and sha(p) == want, f"{nm} lane3 sha/size MATCH"
        a, u = aruns(d), uruns4(d)
        exp_occ = occ_n + 1 if (flip_first and nm == "crnv11.bin") else occ_n
        assert len(a) == exp_occ, f"{nm} ASCII occ x{exp_occ} (baseline x{occ_n}; seed flips crnv11)"
        assert len({t for _, t in a}) == dist_n and len(u) == u_n, f"{nm} distinct/U counts exact"
        assert d[:16].hex() == hex16, f"{nm} first16B hex exact"
        seqs[nm], sets[nm] = a, {t for _, t in a}
        print(f"  CRNV {nm} size={size} occ={len(a)} distinct={dist_n} utf16>=4 x{len(u)} first16Bhex={hex16}")
    print(f"  SIZE-DIFF crnv20-crnv11={3936-2798}B crnv21-crnv20={4710-3936}B crnv21-crnv11={4710-2798}B (2798/3936/4710)")
    inter = sorted(set.intersection(*sets.values()))
    assert inter == COMMON8, "common-to-all3 distinct runs x8 exact"
    print(f"  COMMON-ALL3 distinct runs x{len(inter)} (<=15 quoted, sorted):")
    for t in inter: print(f"    COMMON {t!r}")
    names = list(CRNV)
    for i, a_nm in enumerate(names):
        for b_nm in names[i + 1:]:
            third = [x for x in names if x not in (a_nm, b_nm)][0]
            po = (sets[a_nm] & sets[b_nm]) - sets[third]
            assert len(po) == PAIR_ONLY[(a_nm, b_nm)], f"pair-only {a_nm}/{b_nm} x{PAIR_ONLY[(a_nm,b_nm)]}"
            print(f"  PAIR {a_nm}&{b_nm} inter-distinct={len(sets[a_nm]&sets[b_nm])} pair-only={len(po)} {sorted(po) if po else []}")
    for nm in names:
        others = set().union(*[sets[x] for x in names if x != nm]); uniq = sets[nm] - others
        assert len(uniq) == UNIQUE_N[nm], f"{nm} unique distinct x{UNIQUE_N[nm]}"
        first5 = [t for _, t in seqs[nm] if t in uniq][:5]
        print(f"  UNIQUE {nm} distinct={len(uniq)} first5(offset-order):")
        for t in first5: print(f"    UNIQUE {t!r}")
    # Task 3: AddVSC regex keys + Ext HWIDs
    print("TASK3 AddVSC regex (actual): HKR|HKLM|HKCU|Parameters|UART|SMD (case-sensitive as given); Ext regex DEV_1471 CI")
    vl = (VD / "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf").read_bytes().decode("utf-16").splitlines()
    vpat = re.compile(r"HKR|HKLM|HKCU|Parameters|UART|SMD")
    vhits = [(i + 1, l.strip()) for i, l in enumerate(vl) if vpat.search(l)]
    assert [n for n, _ in vhits] == [10, 34, 35, 52], "AddVSC regex hits :10,34,35,52 exact x4 <=12"
    for n, l in vhits: print(f"    qcbtaddvscregistry7150.inf:{n}: {l}")
    el = (VD / "Extensions/Bluetooth/qcbtfmuart_ext7150.inf").read_bytes().decode("utf-16").splitlines()
    ehits = [(i + 1, l.strip()) for i, l in enumerate(el) if re.search(r"DEV_1471", l, re.I)]
    assert [n for n, _ in ehits] == [20, 21, 22, 23, 24], "Ext DEV_1471 hits x5 exact"
    for n, l in ehits[:6]: print(f"    qcbtfmuart_ext7150.inf:{n}: {l}")
    # Task 4: literal distinct13 vs Files11
    print("TASK4 literal distinct13 (lane2 method from sys) vs Files11 names, exact string name compare (case-sensitive)")
    fw = [t for _, _, t in [(o, e, t) for o, e in [(x[0], x[1]) for x in aruns(sp.read_bytes())] for t in [e] if re.search(r"\.bin|\.mbn|\.dat|\.elf|\.fwf", t, re.I)]]
    # add UTF16 fw runs for completeness (lane2 set includes both forms)
    fw2 = [m.group().decode("utf-16le") for m in re.finditer(rb"(?:[\x20-\x7e]\x00){6,}", sp.read_bytes())
           if re.search(r"\.bin|\.mbn|\.dat|\.elf|\.fwf", m.group().decode("utf-16le"), re.I)]
    demanded = []
    for t in fw + fw2:  # A-then-U order differs from lane2 offset order; sort by lane2 expected below via assert on set+count
        if " " in t: continue
        b = re.split(r"[\\/]", t)[-1]
        if b not in demanded: demanded.append(b)
    assert set(demanded) == set(DEMANDED13) and len(demanded) == 13, "distinct demanded x13 set exact (lane2)"
    fileset = {nm for _, nm, _ in FILES11}
    inter2 = sorted(set(DEMANDED13) & fileset)
    notin = [b for b in DEMANDED13 if b not in fileset]
    assert inter2 == ["crnv11.bin", "crnv20.bin", "crnv21.bin"], "literal∩Files x3 exact crnv11/20/21"
    assert len(notin) == 10, "demanded-not-in-Files x10 exact"
    print(f"  LIT∩FILES x{len(inter2)}: {inter2}")
    print(f"  DEMANDED-NOT-IN-FILES x{len(notin)}: {notin}")
    # Task 5: fuzz present-3 into run-set functions
    print("TASK5 FUZZ rng=random.Random(0xB14) present-3 mutated copies: per file 2 trunc + 3 flip = 15 cases -> ASCII run-set census")
    rng = random.Random(0xB14); cases = []
    for nm in CRNV:
        d = (BTDIR / nm).read_bytes()
        for i in range(2):
            off = rng.randrange(100, len(d) - 100); cases.append((f"{nm}-trunc{i}@{off}", d[:off], nm))
        for i in range(3):
            m = bytearray(d)
            for _ in range(rng.randrange(1, 5)):
                m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
            cases.append((f"{nm}-flip{i}", bytes(m), nm))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data, src) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        a = aruns(cp.read_bytes()); el = time.monotonic() - ts
        base_occ = CRNV[src][2]
        assert el < 2.0 and len(a) <= base_occ + 10 and len({t for _, t in a}) <= base_occ + 10, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} occ->{len(a)}(base{base_occ}) distinct->{len({t for _,t in a})} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45 and len(cases) == 15, "fuzz x15 <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline reproduces lane3 occ 16/17/19 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; files11 present11, common8, lit∩files3 crnv11/20/21")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: crnv11 ASCII occ expectation 16->17\n")
            check_live(flip_first=True)  # must FAIL at Task2 census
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
