#!/usr/bin/env python3
"""BLUETOOTHLANE7 harness: sys36 distinct set vs dir13/Files11 + lane2 reconcile + .dat + fuzz (stdlib).

Basis quoted: lane6 (scripts/test-bluetoothlane6.py) runs = maximal ASCII>=6 + UTF16>=4 runs containing
.bin|.tlv (CI) in qcbtfmuart7150.sys (36); lane2 (scripts/test-bluetoothlane2.py, quoted there from
lane1 basis) literals = A>=6/U>=6 runs matching \\.bin|\\.mbn|\\.dat|\\.elf|\\.fwf (24). Different bases:
lane6 adds .tlv + U>=4, lane2 adds .dat/.mbn/.elf/.fwf with U>=6 -- reconciled, not conflated.
Distinct = case-sensitive run-text set. Presence = exact CI basename vs dir/Files name sets.
Seed: --seed flips runs36 expectation 36->37 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane7/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane7"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE7-SYSOK-RUNS36DIST19-PRESENT6-DAT4A-PAIR17-FUZZ15"
SOC = "SoC_INIT. Can't find the board id's nvm file, Open the dafault .bin file"
RUNS36 = [
    (0x4a848, "U", "rampatch_tlv_3.0.tlv"), (0x4a9e0, "U", "nvm_tlv_3.0.bin"),
    (0x4ac70, "A", "rampatch_tlv_3.0.tlv"), (0x4acf0, "U", "nvm_tlv_3.2.bin"),
    (0x4ad10, "A", "nvm_tlv_3.2.bin"), (0x4ad58, "A", "nvm_tlv_3.0.bin"),
    (0x4af50, "U", "crnv32u.bin"), (0x4af68, "U", "crbtnv10.bin"),
    (0x4af88, "U", "crnv11.bin"), (0x4afa0, "U", "crnv20.bin"),
    (0x4b048, "U", "crnv21.bin"), (0x4b078, "U", "crnv30.bin"),
    (0x4b090, "U", "crnv32.bin"), (0x4b0c0, "A", SOC),
    (0x4b110, "A", "crnv32u.bin"), (0x4b120, "A", "crbtnv10.bin"),
    (0x4b130, "A", "crnv11.bin"), (0x4b140, "A", "crnv20.bin"),
    (0x4b150, "A", "crnv21.bin"), (0x4b160, "A", "crnv30.bin"),
    (0x4b170, "A", "crnv32.bin"), (0x4b268, "U", "rampatch_tlv_3.2.tlv"),
    (0x4b298, "A", "rampatch_tlv_3.2.tlv"), (0x4b4c8, "U", "crbtfw10.tlv"),
    (0x4b4e8, "U", "crbtfw11.tlv"), (0x4b508, "U", "crbtfw20.tlv"),
    (0x4b528, "U", "crbtfw21.tlv"), (0x4b548, "U", "crbtfw30.tlv"),
    (0x4b568, "U", "crbtfw32.tlv"), (0x4b5a0, "A", "crbtfw10.tlv"),
    (0x4b5b0, "A", "crbtfw11.tlv"), (0x4b5c0, "A", "crbtfw20.tlv"),
    (0x4b5d0, "A", "crbtfw21.tlv"), (0x4b5e0, "A", "crbtfw30.tlv"),
    (0x4b5f0, "A", "crbtfw32.tlv"), (0x51300, "U", "qcromebtfw_21.bin")]
FILES11 = ["crnv11.bin", "crnv20.bin", "crnv21.bin", "crbtfw11.tlv", "crbtfw20.tlv",
           "crbtfw21.tlv", "apnv10.bin", "apnv11.bin", "apbtfw10.tlv", "apbtfw11.tlv",
           "qcbtfmuart7150.sys"]
PRESENT6 = ["crbtfw11.tlv", "crbtfw20.tlv", "crbtfw21.tlv", "crnv11.bin", "crnv20.bin", "crnv21.bin"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def runs(data, amin=6, umin=4):
    out = [(m.start(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{%d,}" % amin, data)]
    out += [(m.start(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){%d,}" % umin, data)]
    return sorted(out)
def extractor(data):
    return [r for r in runs(data, 6, 4) if re.search(r"\.bin|\.tlv", r[2], re.I)]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes()
    sel = extractor(sd)
    expect_n = 37 if flip_first else 36
    assert len(sel) == expect_n, f"lane6-basis runs x{expect_n} (drift headline if !=36; seed flips to 37)"
    assert sel == RUNS36, "runs36 full table exact (offset/form/text)"
    print(f"TASK1 lane6-basis runs A>=6/U>=4 containing .bin|.tlv (CI) x{len(sel)} MATCH lane6 (no drift)")
    print("  FULL TABLE offset/form/run-text:")
    for o, e, t in sel: print(f"    @{hex(o)} {e} {t!r}")
    distinct = sorted({t for _, _, t in sel})
    assert len(distinct) == 19, "distinct run-texts x19 exact (case-sensitive)"
    print(f"  DISTINCT x{len(distinct)} (case-sensitive sorted): {distinct}")
    # Task 2: presence classify
    print("TASK2 presence: exact CI basename vs dir13 filenames / Files11 list / absent-in-dir")
    dirnames = sorted(p.name for p in BTDIR.iterdir() if p.is_file())
    assert len(dirnames) == 13, "dir13 exact"
    dirlower = {n.lower(): n for n in dirnames}
    fileslower = {n.lower(): n for n in FILES11}
    in_dir, in_files, absent = [], [], []
    for t in distinct:
        ind = t.lower() in dirlower; inf = t.lower() in fileslower
        (in_dir if ind else absent).append(t)
        if inf: in_files.append(t)
        print(f"  PRES {t!r} dir13={'YES '+dirlower[t.lower()] if ind else 'no'} Files11={'YES' if inf else 'no'}")
    assert sorted(in_dir) == sorted(PRESENT6) and sorted(in_files) == sorted(PRESENT6), "present-in-dir=in-Files x6 exact same set"
    assert len(absent) == 13, "absent-in-dir distinct x13 exact"
    pat = [t for t in distinct if re.search(r"3\.[0-9]", t)]
    assert pat == ["nvm_tlv_3.0.bin", "nvm_tlv_3.2.bin", "rampatch_tlv_3.0.tlv", "rampatch_tlv_3.2.tlv"], "3.x-pattern names x4 exact"
    print(f"  PRESENCE in-dir13 x{len(in_dir)} in-Files11 x{len(in_files)} absent x{len(absent)}")
    print(f"  ABSENT names verbatim x{len(absent)}: {absent}")
    print(f"  PATTERN 3.x-substring names x{len(pat)}: {pat}")
    # Task 3: reconcile lane2 vs lane6 + .dat census
    print("TASK3 reconcile: lane2 literals = A>=6/U>=6 runs matching \\.bin|\\.mbn|\\.dat|\\.elf|\\.fwf (CI) -- quoted lane2 basis")
    lit = [r for r in runs(sd, 6, 6) if re.search(r"\.bin|\.mbn|\.dat|\.elf|\.fwf", r[2], re.I)]
    assert len(lit) == 24, "lane2 literals x24 reproduced"
    litset = {t for _, _, t in lit}
    only36 = sorted(set(distinct) - litset); only24 = sorted(litset - set(distinct))
    assert only36 == ["crbtfw10.tlv", "crbtfw11.tlv", "crbtfw20.tlv", "crbtfw21.tlv",
                      "crbtfw30.tlv", "crbtfw32.tlv", "rampatch_tlv_3.0.tlv", "rampatch_tlv_3.2.tlv"], "runs36-not-literals24 x8 .tlv exact"
    assert only24 == ["H.data", "SSRDump_%4d%02d%02d_%02d-%02d-%02d-%03d.dat",
                      "\\DosDevices\\C:\\Data\\ProgramData\\SSRDump_%4d%02d%02d_%02d-%02d-%02d-%03d.dat",
                      "\\DosDevices\\C:\\athlog.dat"], "literals24-not-runs36 x4 .dat exact"
    print(f"  RECONCILE lane2x24 vs lane6x36: in-runs36-not-literals24 distinct x{len(only36)} {only36}")
    print(f"  RECONCILE in-literals24-not-runs36 distinct x{len(only24)} {only24}")
    print("  RECONCILE basis diff: .tlv-only-lane6 x8 explains +8; .dat-only-lane2 x4 explains -4; .bin identical x20 occ both bases")
    dat = [r for r in runs(sd, 6, 4) if ".dat" in r[2].lower()]
    assert [(o, e) for o, e, _ in dat] == [(0x24f, "A"), (0x436c0, "A"), (0x43710, "A"), (0x589f8, "A")], ".dat runs x4 A-only exact"
    print(f"  DAT runs (lane6-basis + .dat) x{len(dat)} per-form A={sum(1 for r in dat if r[1]=='A')} U={sum(1 for r in dat if r[1]=='U')} (<=8 verbatim):")
    for o, e, t in dat[:8]: print(f"    DAT @{hex(o)} {e} {t!r}")
    # Task 4: A/U pairing
    print("TASK4 A/U pairing over distinct19 (case-sensitive texts)")
    a_set = {t for _, e, t in sel if e == "A"}; u_set = {t for _, e, t in sel if e == "U"}
    both, aonly, uonly = sorted(a_set & u_set), sorted(a_set - u_set), sorted(u_set - a_set)
    assert len(both) == 17 and aonly == [SOC] and uonly == ["qcromebtfw_21.bin"], "pairing both17/Aonly1(SoC)/Uonly1(qcrome) exact"
    print(f"  PAIRING both-forms x{len(both)} A-only x{len(aonly)} {aonly} U-only x{len(uonly)} {uonly}")
    for nm, wo, wa in [("crnv11.bin", 0x4af88, 0x4b130), ("crbtfw11.tlv", 0x4b4e8, 0x4b5b0)]:
        uo = [o for o, e, t in sel if t == nm and e == "U"]; ao = [o for o, e, t in sel if t == nm and e == "A"]
        assert uo == [wo] and ao == [wa], f"{nm} pairing offsets cross-check lane5"
        print(f"  PAIR {nm} U@{hex(uo[0])} A@{hex(ao[0])} (lane5 sys-ref offsets MATCH)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB17) mutated sys copies (full-sys slices): 8 trunc + 7 flip = 15 -> lane6 extractor")
    rng = random.Random(0xB17); cases = []
    for i in range(8):
        off = rng.randrange(0x50000, len(sd) - 1000); cases.append((f"trunc{i}@{hex(off)}", sd[:off]))
    for i in range(7):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 5)):
            m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 15
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = len(extractor(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 46, f"fuzz {nm} bounded c={c}"
        print(f"  FUZZ {nm} len={len(data)} runs36-basis->{c} (base36) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline reproduces runs36 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; distinct19 present6 absent13 datA4 pairing17/1/1")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: runs36 expectation 36->37\n")
            check_live(flip_first=True)  # must FAIL at Task1 count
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
