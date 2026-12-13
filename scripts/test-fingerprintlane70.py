#!/usr/bin/env python3
"""FINGERPRINTLANE70 harness: SP07 vs current merged9 text drift recheck.
Pins verbatim: merged9 DefinitionBlock L21 == surya header (QCOMM/SDM7150/rev3);
SP07 block L703 tokens exact (HID/UID/DEP/CCA/Memory/IRQ385/STA0x0F, no child);
merged9 sha c7941fae unchanged since lane67; proposal target node matches.
Fuzz Random(0xF170) mutated scratch SP07-block copies <=2s/case, baseline verbatim.
Seed --seed flips IRQ expectation 385->386 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane70/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane70"
SIL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
PROP = SIL/"Platforms/Samsung/a71/FP-PROPOSAL.txt"
HDR = 'DefinitionBlock ("", "DSDT", 2, "QCOMM ", "SDM7150 ", 0x00000003)'
VERDICT = "FINGERPRINTLANE70-SP07-MERGED9-NODRIFT-RECENT"

def check_live(flip=False):
    m9t = (ROOT/"acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    lines = m9t.splitlines()
    assert lines[20] == HDR, lines[20]
    sur = (SIL/"Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="ignore")
    assert HDR in sur.splitlines()[:30]
    print(f"TASK1 DefinitionBlock verbatim both: {HDR} (merged9 L21 == surya stock header) plainly")
    blk = "\n".join(lines[702:722])
    exp_irq = 386 if flip else 385
    for tok in ['Name (_HID, "QCOM140F")', "Name (_UID, 0x07)",
                r"Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })",
                "Name (_CCA, Zero)",
                "Memory32Fixed (ReadWrite, 0x00A80000, 0x00004000)",
                f"{{ {exp_irq} }}" if flip else "{ 385 }",
                "Method (_STA, 0, NotSerialized) { Return (0x0F) }"]:
        assert tok in blk, (tok, "seed flips IRQ 385->386")
    assert "SpiSerialBus" not in blk and "Device (" not in blk.split("SP07", 1)[1]
    print("TASK1 SP07 block verbatim current: HID140F UID7 DEP{PEP0,MMU0} CCA0 memA80000/4000 IRQ{385} STA0x0F; no nested Device child plainly")
    sha = hashlib.sha256((ROOT/"acpi/merged9/a71-merged9.dsl").read_bytes()).hexdigest()
    assert sha.startswith("c7941fae"), sha[:8]
    print(f"TASK1 merged9 sha verbatim {sha[:8]}... unchanged lanes67-69 (no drift) plainly")
    prop = PROP.read_text()
    for tok in ['Device (SP07) { _HID "QCOM140F", _UID 0x07, _DEP {PEP0, MMU0},',
                "Memory32Fixed 0x00A80000/0x4000", "Interrupt 385 (385 == 0x181), _STA 0x0F"]:
        assert tok in prop, tok
    print("TASK1 proposal target node matches current merged9 SP07 verbatim plainly")
    print("TASK2 FUZZ rng=random.Random(0xF170) mutated scratch SP07-block copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    bb = blk.encode(); (TMP/"base.frag").write_bytes(bb)
    def cnt(x): return x.count(b"QCOM140F"), x.count(b"385")
    assert cnt(bb) == (1, 1), cnt(bb)
    print("  BASELINE verbatim SP07 block 140F x1 IRQ385 x1")
    rng = random.Random(0xF170); cases = []
    for i in range(6): cases.append((f"trunc{i}", bb[:rng.randrange(50, len(bb))]))
    for i in range(6):
        mm = bytearray(bb)
        for _ in range(rng.randrange(1, 5)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.frag"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} 140F->{c[0]} irq385->{c[1]} (base(1,1)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: SP07 IRQ expectation 385->386\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
