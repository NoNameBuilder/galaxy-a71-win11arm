#!/usr/bin/env python3
"""FINGERPRINTLANE27 harness: BL devcfg fingerprint SPI keys numeric-value probe.
Live evidence logs/phase-fingerprintlane27-devcfg.log (decompressed devcfg.mbn
47696B sha9003bcf0, ELF64 class2 machine183 ET_EXEC2, phdr seg2 off12288
vaddr0x1c1f3000 filesz29064). Pins key offsets verbatim (oem_config_enable29785,
qsee_spidev_id29815, qsee_spidev_speed29842, oem_str29872), neighbor keys,
LE32-fileoff and LE64-vaddr pointer hits x0 all -> hashed-entry format.
Numeric id/speed values NOT recoverable by pointer/string scan: UNKNOWN
host-side plainly, spec updated to say so (no guessed values).
Fuzz Random(0xF127) mutated scratch spec copies <=2s/case, baseline verbatim.
Seed --seed flips pointer-hit expectation 0->1 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane27/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane27"
LOG = ROOT / "logs/phase-fingerprintlane27-devcfg.log"
SPEC = ROOT / "vendor/drivers/Drivers/SOC/TrEE/ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE27-DEVCFG-KEYS-HASHED-VALUES-UNKNOWN-NOGUESS"
KEYS = [("fingerprint_oem_config_enable", 29785), ("fingerprint_qsee_spidev_id", 29815),
        ("fingerprint_qsee_spidev_speed", 29842), ("fingerprint_oem_str", 29872)]

def check_live(flip=False):
    t = LOG.read_text(errors="ignore")
    assert "decompressed=47696 sha256=9003bcf08fafdf07ccc76d4dcbe3857c84f3b9469bee1dea5c21c07c8110797a" in t
    assert "ELF b'\\x7fELF' 2 1 (2, 183)" in t
    exp_hit = 1 if flip else 0
    for name, off in KEYS:
        m = re.search(rf"KEY {re.escape(name)} off=(\d+) vaddr=(0x[0-9a-f]+) le32fileoff_hits=(\d+) le64vaddr_hits=(\d+)", t)
        assert m, name
        assert int(m.group(1)) == off and int(m.group(3)) == exp_hit and int(m.group(4)) == exp_hit, (name, m.groups(), "seed flips hit expectation to 1")
    print(f"TASK1 devcfg verbatim: 47696B sha9003bcf0 ELF64/183/EXEC; key offsets {[o for _,o in KEYS]}; neighbors chamomile_ips_hdcp2p2/hdcp1_storage_type/kernel_version in string table")
    assert "chamomile_ips_hdcp2p2" in t and "kernel_version_str_length" in t
    print("TASK1 pointer scan verbatim: LE32 file-offset hits x0 and LE64 vaddr hits x0 for all 4 keys -> entries hashed/not pointer-linked in blob plainly")
    spec = SPEC.read_text()
    assert "Numeric id/speed values are NOT in the devcfg string table" in spec and "hashed config entries" in spec
    print("TASK1 verdict plainly: spidev id/speed numeric values UNKNOWN host-side (need devcfg hashed-entry parser, out of scope/no guessing); ET713 spec states this; stock DT 50MHz (lane24) is the only pinned speed token")
    print("TASK2 FUZZ rng=random.Random(0xF127) mutated scratch spec copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    spec_b = SPEC.read_bytes(); (TMP/"base.spec.txt").write_bytes(spec_b)
    def cnt(txt): return txt.count("fingerprint_qsee_spidev_id"), txt.count("Numeric id/speed")
    assert cnt(spec) == (2, 1), cnt(spec)
    print(f"  BASELINE verbatim spec spidev_id x{cnt(spec)[0]} numeric-note x{cnt(spec)[1]}")
    rng = random.Random(0xF127); cases = []
    for i in range(6): cases.append((f"trunc{i}", spec_b[:rng.randrange(300, len(spec_b))]))
    for i in range(6):
        mm = bytearray(spec_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes().decode(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 4 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} spidev_id->{c[0]} note->{c[1]} (base{cnt(spec)}) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: pointer-hit expectation 0->1\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
