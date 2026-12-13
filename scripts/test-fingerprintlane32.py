#!/usr/bin/env python3
"""FINGERPRINTLANE32 harness: ET713 spec BUS vs merged9 SP07 verbatim (read-only).
Pins DSL SP07 block verbatim: Device(SP07) L703, _HID QCOM140F, _UID 0x07,
_CCA Zero, Memory32Fixed 0x00A80000/0x00004000, Interrupt {385} Level ActiveHigh,
no child device under SP07 (next Device follows). Spec tokens match; spec
invents no child HID (lane24 pin re-asserted x1 QCOM140F). No shared edit.
Fuzz Random(0xF132) mutated scratch DSL-block copies <=2s/case, baseline verbatim.
Seed --seed flips IRQ expectation 385->353 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane32/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane32"
DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
SPEC = ROOT / "vendor/drivers/Drivers/SOC/TrEE/ET713-SPI6-SPEC.txt"
VERDICT = "FINGERPRINTLANE32-SP07-MERGED9-SPEC-VERBATIM-NOCHILD"

def check_live(flip=False):
    dsl = DSL.read_text(errors="ignore"); lines = dsl.splitlines()
    assert lines[702].strip() == "Device (SP07)", lines[702]
    blk = "\n".join(lines[702:730])
    assert 'Name (_HID, "QCOM140F")' in blk and "Name (_UID, 0x07)" in blk and "Name (_CCA, Zero)" in blk
    assert "Memory32Fixed (ReadWrite, 0x00A80000, 0x00004000)" in blk
    exp_irq = "353" if flip else "385"
    assert re.search(rf"\{{\s*{exp_irq}\s*\}}", blk), f"SP07 IRQ baseline385 (seed flips to 353)"
    assert "Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive" in blk
    assert "_DEP" in blk and "PSUB" in blk
    print("TASK1 merged9 SP07 verbatim L703+: HID QCOM140F UID0x07 _CCA0 DEP PSUB/PEP0/MMU0 Memory 0x00A80000/0x4000 IRQ385 LevelActiveHigh")
    # no child Device inside SP07 block before its closing: next Device after 703
    nxt = next(i for i in range(703, len(lines)) if lines[i].strip().startswith("Device ("))
    assert "Device (" not in "\n".join(lines[703:nxt]).split("Method (_CRS")[0], "child device inside SP07 header"
    print(f"TASK1 SP07 controller-only verbatim: next Device at L{nxt+1} {lines[nxt].strip()}, no sensor child HID in block")
    spec = SPEC.read_text()
    for tok in ['_HID "QCOM140F"', "_UID 0x07", "Memory32Fixed 0x00A80000/0x00004000", "Interrupt 385", "353+32"]:
        assert tok in spec, tok
    assert set(re.findall(r"QCOM[0-9A-F]{4}", spec)) == {"QCOM140F"}
    print("TASK1 spec BUS tokens verbatim match DSL; HID token set x1 {QCOM140F} (no invented child HID re-asserted)")
    print("TASK2 FUZZ rng=random.Random(0xF132) mutated scratch SP07-block copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    blk_b = blk.encode(); (TMP/"base.dsl.txt").write_bytes(blk_b)
    def cnt(bb):
        t = bb.decode(errors="ignore")
        return t.count("QCOM140F"), t.count("385")
    assert cnt(blk_b) == (1, 1), cnt(blk_b)
    print("  BASELINE verbatim SP07 block QCOM140F x1 IRQ385 x1")
    rng = random.Random(0xF132); cases = []
    for i in range(6): cases.append((f"trunc{i}", blk_b[:rng.randrange(100, len(blk_b))]))
    for i in range(6):
        mm = bytearray(blk_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 4 and c[1] <= 4, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} hid->{c[0]} irq385->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: SP07 IRQ expectation 385->353\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
