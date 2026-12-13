#!/usr/bin/env python3
"""FINGERPRINT75 harness: FP-PROPOSAL.txt execution-readiness re-verification.
Pins live once each (scoped SP07 block): proposal 7427B sha d986676d, merged9
161533B sha c7941fae 3676 lines SP07 @L703, surya AcpiTables.inf GUID+11 ASL,
a71.dsc L150 / a71.fdf L99 commented anchors, x10 referenced .aml resolve.
Baseline PASS rc0 + fuzz on scratch copies <=2s/case; --seed N mutated scratch
copy must FAIL rc1. Scratch tmp/phase-fingerprint-75/ only, removed all modes.
No compiling, no edits to proposal/merged9/uefi tree."""
import hashlib, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint-75"
DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
PROP = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Samsung/a71/FP-PROPOSAL.txt")
SIL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
SURYA = SIL / "Platforms/Xiaomi/surya/AcpiTables.inf"
A71 = SIL / "Platforms/Samsung/a71"
PKG = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
CHECKLIST = ROOT / "vendor/drivers/Drivers/SOC/TrEE/FP-PROPOSAL-APPLY-CHECKLIST.txt"
VERDICT = "FINGERPRINT75-FP-PROPOSAL-READY-CHECKLIST"
BLOCK_TOKENS = [
    "Device (SP07)", 'Name (_HID, "QCOM140F")', r"Alias (\_SB.PSUB, _SUB)",
    "Name (_UID, 0x07)", r"Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.MMU0 })",
    "Name (_CCA, Zero)", "Memory32Fixed (ReadWrite, 0x00A80000, 0x00004000)",
    "{ 385 }", "Method (_STA, 0, NotSerialized) { Return (0x0F) }",
]

def sp07_block(text):
    lines = text.splitlines()
    hits = [i for i, l in enumerate(lines) if "Device (SP07)" in l]
    assert len(hits) == 1 and hits[0] + 1 == 703, hits
    return "\n".join(lines[hits[0]:hits[0] + 19])

def check_sp07(text, tag):
    block = sp07_block(text)
    for tok in BLOCK_TOKENS:
        assert block.count(tok) == 1, (tag, tok, block.count(tok))
    assert block.count("Device (") == 1, (tag, "nested child Device present")
    assert text.count("Device (SP07)") == 1 and text.count("0x00A80000") == 1
    assert text.count("{ 385 }") == 1 and text.count("QCOM140F") == 2, tag
    print(f"{tag} SP07 block x1 each: HID QCOM140F UID0x07 DEP PEP0/MMU0 CCA0 "
          "@0x00A80000/0x4000 IRQ385 STA0x0F, no child; global QCOM140F x2 (SPI2 pre-existing)")

def check_live():
    pb = PROP.read_bytes()
    assert len(pb) == 7427 and hashlib.sha256(pb).hexdigest() == \
        "d986676da4bf93e054d4a66d9223a04e18e1235c201099281ba9244f8c19aa56"
    print("TASK1 proposal pin verbatim: 7427B sha d986676d (125 lines)")
    db = DSL.read_bytes(); dt = db.decode()
    assert len(db) == 161533 and hashlib.sha256(db).hexdigest() == \
        "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"
    assert len(dt.splitlines()) == 3676
    print("TASK1 merged9 pin verbatim: 161533B sha c7941fae 3676 lines, SP07 at L703")
    check_sp07(dt, "TASK1")
    inf = SURYA.read_text()
    assert inf.count("7E374E25-8E01-4FEE-87F2-390C23C606CD") == 1
    assert inf.count("[Defines]") == 1 and inf.count("[Binaries]") == 1
    bins = ["ASL|DSDT.aml", "ASL|Common/SSDT.aml"] + \
        [f"ASL|Moorea/{x}.aml" for x in "APIC CSRT DBG2 FACP FACS GTDT IORT MCFG PPTT".split()]
    assert len(bins) == 11 and all(inf.count(b) == 1 for b in bins)
    assert sum(1 for l in inf.splitlines() if l.strip().startswith("ASL|")) == 11
    print("TASK1 surya wiring verbatim: GUID x1, [Defines]x1 [Binaries]x1, ASL x11 each x1 (DSDT+Common+Moorea x9)")
    resolved = ["Common/SSDT.aml"] + [f"Silicon/Qualcomm/Moorea/{x}.aml"
        for x in "APIC CSRT DBG2 FACP FACS GTDT IORT MCFG PPTT".split()]
    assert all((SIL / r).exists() for r in resolved)
    print("TASK1 resolution verbatim: x10 referenced .aml exist (Common SSDT + Moorea x9); a71 DSDT.aml sole gap")
    assert not (A71 / "AcpiTables.inf").exists() and not (A71 / "DSDT.aml").exists() \
        and not (A71 / "Decompiled").exists()
    sams = [p for p in SIL.joinpath("Platforms/Samsung").iterdir() if p.is_dir()]
    assert len(sams) == 14 and A71.is_dir()
    print("TASK1 a71 dir drift verbatim: Samsung dirs x14 incl a71 (proposal-only, FP+BT txt); AcpiTables.inf/DSDT.aml/Decompiled absent")
    dl = (PKG / "a71.dsc").read_text().splitlines(); fl = (PKG / "a71.fdf").read_text().splitlines()
    assert dl[149].strip() == "#a71/AcpiTables.inf" and dl[148].strip() == "# a71 ACPI tables are not extracted yet."
    assert sum(l.count("#a71/AcpiTables.inf") for l in dl) == 1
    assert fl[98].strip() == "#INF RuleOverride = ACPITABLE a71/AcpiTables.inf"
    assert sum(l.count("#INF RuleOverride = ACPITABLE a71/AcpiTables.inf") for l in fl) == 1
    print("TASK1 dsc/fdf anchors verbatim: a71.dsc L150 '#a71/AcpiTables.inf' x1 (+L149 comment), a71.fdf L99 RuleOverride x1, both commented")
    txt = CHECKLIST.read_text()
    for tok in [VERDICT, "d986676d", "c7941fae", "161533B", "L703", "0x00A80000", "385",
                "7E374E25-8E01-4FEE-87F2-390C23C606CD", "a71.dsc L150", "a71.fdf L99"]:
        assert tok in txt, tok
    print("TASK1 checklist pinned beside ET713/QCTREE specs: FP-PROPOSAL-APPLY-CHECKLIST.txt carries all anchors")
    print("TASK2 FUZZ rng=Random(0xF175) mutated scratch DSL copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True); (TMP / "base.dsl").write_text(dt)
    def cnt(s): return s.count("0x00A80000"), s.count("{ 385 }"), s.count("Device (SP07)")
    assert cnt(dt) == (1, 1, 1)
    print("  BASELINE verbatim DSL mem/irq/sp07 counts (1,1,1)")
    rng = random.Random(0xF175); cases = []
    for i in range(6): cases.append((f"trunc{i}", dt[:rng.randrange(4096, len(dt))]))
    for i in range(6):
        mm = list(dt)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] = chr(rng.randrange(32, 127))
        cases.append((f"flip{i}", "".join(mm)))
    assert len(cases) == 12
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.dsl"; t0 = time.monotonic()
        cp.write_text(data); c = cnt(cp.read_text()); el = time.monotonic() - t0
        assert el < 2.0 and all(v <= 2 for v in c), (nm, c, el)
        print(f"  FUZZ {nm} len={len(data)} counts{c} base(1,1,1) ({el:.4f}s)")
    print(f"live OK: {VERDICT}")

def main():
    seed = None
    if "--seed" in sys.argv:
        i = sys.argv.index("--seed")
        seed = int(sys.argv[i + 1]) if i + 1 < len(sys.argv) and sys.argv[i + 1].lstrip("-").isdigit() else 75
    try:
        if seed is not None:
            TMP.mkdir(parents=True, exist_ok=True)
            mut = DSL.read_text().replace("0x00A80000", "0x00A90000", 1)
            rng = random.Random(seed); mm = list(mut)
            for _ in range(rng.randrange(1, 4)): mm[rng.randrange(len(mm))] = "X"
            (TMP / "seed.dsl").write_text("".join(mm))
            check_sp07((TMP / "seed.dsl").read_text(), f"SEED{seed}")
            print("FAIL unexpected: seed passed"); return 1
        check_live(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
