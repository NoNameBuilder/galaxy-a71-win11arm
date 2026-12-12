#!/usr/bin/env python3
"""BLUETOOTHLANE5 harness: present-8 non-crnv BTFMUART census + sys name refs + overlap + fuzz (stdlib).

Basis quoted from lane4 (scripts/test-bluetoothlane4.py): Files11 present11 (crnv3 + crbtfw3.tlv +
apnv2.bin + apbtfw2.tlv + qcbtfmuart7150.sys); present-8 here = Files11 minus crnv3 (x8 incl sys;
7 non-sys detailed here, sys counts re-derived). Sys cf02bd6e...406280B fc lane1-4.
Runs lane3/4 method: ASCII [\\x20-\\x7e]{6,}, UTF16LE (?:[\\x20-\\x7e]\\x00){4,} for present-8 U counts;
tokens = CI byte-substring data.lower().count(stem.lower().encode()), stem=name before first '.'.
Prefix = data[:32].hex() (64 chars, <=66c). Sys refs: overlapping exact byte find step1, A=raw bytes,
U=UTF16LE bytes, case-sensitive (lane2 byte-find basis).
Seed: --seed flips crbtfw11 ASCII occ expectation 76->77 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane5/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane5"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE5-SYSOK-DIR13-PRESENT8-SYSREF3X2U2A-OVERLAP0COMMON-FUZZ15"
# name,size,sha256,Aocc,Adistinct,U>=4,first3A[(off,text)],first32hex,stemtok
PRESENT8 = [
    ("crbtfw11.tlv", 29368, "d6532b99875890fb7969874ff6e904939ca0d6f2d2bd1e1fd3ae86470bebc9f5", 76, 73, 0,
     [(60, "aI`HHaaHaIbJA"), (388, "Rome Patch... rom_version(0x%04x), build_version(0x%04x)"), (1483, "!AbAcI")],
     "01b47200b47100009c710000010200000a000101020000805cb10100f8b55748"),
    ("crbtfw20.tlv", 56180, "d9afa5d9facd528f437e83bcc8147681afd432296ebbba5e77904c13fab28209", 197, 194, 0,
     [(58, "iJiIjH"), (68, "jIiHHajHjIkJA"), (412, "Rome Patch... rom_version(0x%04x), build_version(0x%04x)")],
     "0170db0070da000058da0000010203000a00000202000080e0b00100f8b55e48"),
    ("crbtfw21.tlv", 230260, "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35", 820, 758, 2,
     [(745, "JQ\\H@pG"), (1517, "/)/// &#,"), (1689, "G I(F5")],
     "017083037082030058820300010203000a00010202000080e4090200f8b59e48"),
    ("apnv10.bin", 1243, "4cb35fec741a3294f5c64d41aefba45cf899c42cc4c00800bba7029cca5919d9", 1, 1, 0,
     [(771, "&/8CO\\ix")], "04d7040002200100020006000000000000000000200000108039110009000000"),
    ("apnv11.bin", 4875, "9224718007bcc203b6e8b505f6bb178284776d7d47d72b7d155f4ea1e2597e36", 19, 19, 3,
     [(795, "!!1246f"), (807, "QQQqcdej"), (1307, ' "$(.248:<>@BD{JLNPZ`fnprtvxz')],
     "0407130002e30d000200060000000000000000000008741280390a0005000000"),
    ("apbtfw10.tlv", 56052, "07f0f45cff57347a73ada68bf2bd564e17998383388ef27bd2e9de5269c1986f", 195, 192, 0,
     [(58, "iJiIjH"), (68, "jIiHHajHjIkJA"), (412, "Rome Patch... rom_version(0x%04x), build_version(0x%04x)")],
     "01f0da00f0d90000d8d90000010203000a00000202000080e0b00100f8b55e48"),
    ("apbtfw11.tlv", 230260, "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35", 820, 758, 2,
     [(745, "JQ\\H@pG"), (1517, "/)/// &#,"), (1689, "G I(F5")],
     "017083037082030058820300010203000a00010202000080e4090200f8b59e48"),
    ("qcbtfmuart7150.sys", 406280, SYS_SHA, 2368, 2291, 172,
     [(77, "!This program cannot be run in DOS mode."), (551, "h.rdata"), (591, "H.data")],
     "4d5a90000300000004000000ffff0000b8000000000000004000000000000000"),
]
SYS_REFS = {  # exact A offsets, U offsets (case-sensitive overlapping byte find in sys bytes)
    "crbtfw11.tlv": ([0x4b5b0], [0x4b4e8]), "crbtfw20.tlv": ([0x4b5c0], [0x4b508]),
    "crbtfw21.tlv": ([0x4b5d0], [0x4b528]), "apnv10.bin": ([], []), "apnv11.bin": ([], []),
    "apbtfw10.tlv": ([], []), "apbtfw11.tlv": ([], []), "qcbtfmuart7150.sys": ([], []),
}
PAIR_INTER = [  # combinations order of PRESENT8 names: distinct-run intersection counts
    3, 5, 0, 0, 3, 5, 0, 14, 0, 1, 188, 14, 0, 0, 1, 13, 758, 0, 1, 0, 0, 0, 1, 1, 0, 13, 0, 0]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data): return [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def uruns4(data): return [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
def find_all(data, pat):
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    # Task 1: INF dir listing
    print(f"TASK1 INF directory: vendor/drivers/Drivers/Bluetooth/BTFMUART (qcbtfmuart7150.inf dir)")
    dirfiles = sorted([p for p in BTDIR.iterdir() if p.is_file()], key=lambda p: p.name)
    assert len(dirfiles) == 13, "INF dir files x13 exact (no drift vs expected 13)"
    extc = Counter(p.suffix.lower() for p in dirfiles)
    assert dict(extc) == {".bin": 5, ".tlv": 5, ".cat": 1, ".inf": 1, ".sys": 1}, "ext census exact"
    for p in dirfiles:
        print(f"  DIR {p.name} size={p.stat().st_size} ext={p.suffix.lower()}")
    print(f"  DIR13 ext-counts {dict(extc)} (.cat/.inf named only, excluded from present-8 detail)")
    # Task 2: present-8 detail
    print("TASK2 present-8 (=Files11 minus crnv3): runs A>=6/U>=4, token=stem CI byte count in own bytes, prefix=data[:32].hex()")
    base = {}
    for nm, size, want, ac_n, ad_n, uc_n, first3, hex32 in PRESENT8:
        p = BTDIR / nm; d = p.read_bytes()
        assert p.stat().st_size == size and sha(p) == want, f"{nm} size/sha MATCH"
        a, u = aruns(d), uruns4(d)
        exp_a = ac_n + 1 if (flip_first and nm == "crbtfw11.tlv") else ac_n
        assert len(a) == exp_a, f"{nm} ASCII occ x{exp_a} (baseline x{ac_n}; seed flips crbtfw11)"
        assert len({t for _, t in a}) == ad_n and len(u) == uc_n, f"{nm} distinct/U counts exact"
        assert a[:len(first3)] == first3, f"{nm} first3 runs exact"
        assert d[:32].hex() == hex32, f"{nm} first32B hex exact"
        stem = nm.split(".")[0].lower().encode()
        tok = d.lower().count(stem)
        assert tok == 0, f"{nm} stem token x0 exact"
        base[nm] = (len(a), len(u))
        print(f"  P8 {nm} size={size} sha256={want} A>=6occ={len(a)} distinct={ad_n} U>=4={len(u)} stemtok({nm.split('.')[0]!r})={tok}")
        print(f"    prefix32hex={hex32}")
        for o, t in a[:3]: print(f"    RUN @{hex(o)} A {t!r}")
    # Task 3: sys name references
    print("TASK3 sys refs: overlapping exact byte find in qcbtfmuart7150.sys bytes, A=ascii bytes U=utf16le bytes case-sensitive")
    sd = sp.read_bytes()
    for nm, _, _, _, _, _, _, _ in [(r[0],) + r[1:] for r in PRESENT8]:
        ea = find_all(sd, nm.encode()); eu = find_all(sd, nm.encode("utf-16le"))
        wa, wu = SYS_REFS[nm]
        assert ea == wa and eu == wu, f"{nm} sys exact refs exact"
        if not ea and not eu:
            stem = nm.rsplit(".", 1)[0]
            sa, su = find_all(sd, stem.encode()), find_all(sd, stem.encode("utf-16le"))
            assert sa == [] and su == [], f"{nm} stem-only refs x0"
            print(f"  REF {nm} exact A=[] U=[] stem-only A=[] U=[] (x0)")
        else:
            print(f"  REF {nm} exact A={[hex(x) for x in ea]} U={[hex(x) for x in eu]}")
    print("  REF table: crbtfw11/20/21.tlv exact A1+U1 each; apnv10/11,apbtfw10/11,sys exact x0 (stem x0 too)")
    # Task 4: overlap matrix
    print("TASK4 overlap: ASCII>=6 distinct run-set pairwise intersections among present-8 (counts matrix)")
    names = [r[0] for r in PRESENT8]
    sets = {nm: {t for _, t in aruns((BTDIR / nm).read_bytes())} for nm in names}
    pairs = [(names[i], names[j]) for i in range(len(names)) for j in range(i + 1, len(names))]
    assert len(pairs) == 28 and len(PAIR_INTER) == 28
    vals = []
    for (a_nm, b_nm), want in zip(pairs, PAIR_INTER):
        c = len(sets[a_nm] & sets[b_nm]); vals.append(c)
        assert c == want, f"pair {a_nm}/{b_nm} x{want}"
    assert vals == PAIR_INTER, "pairwise matrix exact"
    for r_i, a_nm in enumerate(names):
        row = []
        for c_i, b_nm in enumerate(names):
            row.append(len(sets[a_nm] & sets[b_nm]) if a_nm != b_nm else len(sets[a_nm]))
        print(f"  MATRIX {a_nm}: {row}")
    common = sorted(set.intersection(*sets.values()))
    assert common == [], "common-to-all-8 x0 exact"
    print("  COMMON-ALL8 x0 (apnv10.clash/sys intersections drive zero; max pair crbtfw21∩apbtfw11=self-identical sha 95630e0e x758)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB15) present-8 mutated copies: 7 non-sys x(1trunc+1flip) + sys x1flip = 15 cases -> runs/token")
    rng = random.Random(0xB15); cases = []
    for nm, size, want, ac_n, ad_n, uc_n, _, _ in PRESENT8:
        d = (BTDIR / nm).read_bytes()
        if nm != "qcbtfmuart7150.sys":
            off = rng.randrange(100, len(d) - 100) if len(d) > 300 else len(d) // 2
            cases.append((f"{nm}-trunc@{off}", d[:off], nm))
        m = bytearray(d)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"{nm}-flip", bytes(m), nm))
    assert len(cases) == 15
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data, src) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        a = aruns(cp.read_bytes()); tok = cp.read_bytes().lower().count(src.split(".")[0].lower().encode())
        el = time.monotonic() - ts
        ba, bu = base[src]
        assert el < 2.0 and len(a) <= ba + 10 and tok <= 64, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} Aocc->{len(a)}(base{ba}) stemtok->{tok} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline reproduces Task2 occ verbatim (76/197/820/1/19/195/820/2368)")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; dir13 .bin5/.tlv5/.cat1/.inf1/.sys1, crbtfw refs A1U1 in sys")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: crbtfw11 ASCII occ expectation 76->77\n")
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
