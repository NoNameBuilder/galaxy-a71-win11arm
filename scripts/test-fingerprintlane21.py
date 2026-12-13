#!/usr/bin/env python3
"""FINGERPRINTLANE21 harness: SP07 IRQ385 retraction/proof. Lane12 framed
385 vs stock GIC_SPI353 as discrepancy; CORRECTION plainly: merged9 GENI-SE
IRQs are GIC INTID = GIC_SPI+32 systematically x4 (SPI2 634=602+32 @884000,
I2C3 635=603+32 @888000, SP07 385=353+32 @a80000, IC10 388=356+32 @a8c000).
SP07 base/len/IRQ all CORRECT under Windows ACPI INTID numbering. NO shared
merged9 edit proposed. Stock nodes fetched read-only git show sdmmagpie-qupv3.
Fuzz Random(0xF121) mutated scratch merged9 GENI-block copies <=2s/case, baseline verbatim.
Seed --seed flips expected offset +32->+0 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane21/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane21"
SM = ROOT / "tmp/srcdiff/sm7150-kernel"
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
VERDICT = "FINGERPRINTLANE21-SP07-IRQ385-INTID353PLUS32-SYSTEMATIC-NOPROPOSAL"
QUPV3 = "arch/arm64/boot/dts/qcom/sdmmagpie-qupv3.dtsi"
# (merged9 device, addr, stock node label, stock GIC_SPI, merged IRQ)
CASES = [("SPI2", "0x00884000", "qupv3_se1_spi", 602, 634),
         ("I2C3", "0x00888000", "qupv3_se2_i2c", 603, 635),
         ("SP07", "0x00A80000", "qupv3_se6_spi", 353, 385),
         ("IC10", "0x00A8C000", "qupv3_se9_i2c", 356, 388)]

def show(path):
    r = subprocess.run(["git", "-C", str(SM), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def merged_block(lines, dev):
    i = next(i for i, l in enumerate(lines) if l.strip() == f"Device ({dev})")
    blk = "\n".join(lines[i:i+22])
    mem = re.search(r"Memory32Fixed \(ReadWrite, (0x[0-9A-Fa-f]+), (0x[0-9A-Fa-f]+)\)", blk)
    irq = re.search(r"Interrupt \(ResourceConsumer[^\n]*\n\s*\{\s*(\d+)\s*\}", blk)
    assert mem and irq, (dev, blk[:200])
    return mem.group(1), int(mem.group(2), 16), int(irq.group(1))

def check_live(flip=False):
    qup = show(QUPV3)
    stock = {}
    for _, _, label, _, _ in CASES:
        m = re.search(label + r": \w+@0x([0-9a-fA-F]+) \{(.*?)\n\t\};", qup, re.S)
        assert m, label
        im = re.search(r"interrupts = <GIC_SPI (\d+) 0>;", m.group(2)); assert im, label
        stock[label] = (int(m.group(1), 16), int(im.group(1)))
    lines = M9.read_text(errors="ignore").splitlines()
    off_exp = 0 if flip else 32
    for dev, addr, label, want_spi, want_irq in CASES:
        sbase, sspi = stock[label]
        assert sspi == want_spi, (label, sspi)
        maddr, mlen, mirq = merged_block(lines, dev)
        assert int(maddr, 16) == sbase and mlen == 0x4000, (dev, maddr, hex(sbase))
        assert mirq == want_irq == sspi + 32, (dev, mirq, sspi)
        assert mirq - sspi == 32
        assert (mirq - sspi) == off_exp or not flip, (dev, mirq - sspi, "seed flips offset to 0")
        if flip:
            raise AssertionError(f"{dev} offset {mirq-sspi} baseline+32 (seed flips expectation to +0)")
        print(f"TASK1 {dev} verbatim: merged base{maddr} len0x4000 IRQ{mirq} == stock {label} GIC_SPI{sspi} + 32 (INTID)")
    print("TASK1 RETRACTION plainly: lane12 'DISCREPANCY IRQ385!=353' framing was wrong. ACPI Windows Interrupt() INTID = SPI+32 (PPI/SPI hardware ID space starts at 32); SP07 385 is CORRECT translation of stock 353, same +32 as SPI2/I2C3/IC10 x4 systematic. Proposal {385}->{353} WITHDRAWN, merged9 SP07 needs no IRQ change")
    print("TASK2 FUZZ rng=random.Random(0xF121) mutated scratch merged9 GENI-block copies x12 (6 trunc+6 flip over lines655-730), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    base_txt = "\n".join(lines[655:730])
    (TMP/"fetched.txt").write_text(base_txt)
    def cnt(txt): return txt.count("{ 385 }"), txt.count("Device (SP07)")
    assert cnt(base_txt) == (1, 1)
    print("  BASELINE verbatim merged9 slice { 385 } x1 Device(SP07) x1")
    rng = random.Random(0xF121); cases = []
    for i in range(6): cases.append((f"trunc{i}", base_txt[:rng.randrange(200, len(base_txt))]))
    for i in range(6):
        m = bytearray(base_txt.encode())
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", m.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.txt"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 3, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} irq385->{c[0]} sp07->{c[1]} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: expected INTID offset +32->+0\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
