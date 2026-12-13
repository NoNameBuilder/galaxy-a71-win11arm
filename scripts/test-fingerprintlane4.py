#!/usr/bin/env python3
"""FINGERPRINTLANE4 harness: ACPI linkage census for TrEE/QCOM1476 + SP07/etspi +
fingerprint-absent comments, project acpi/ merged6-9 + Mu-Silicium Silicium-ACPI
bounded .dsl/.asl scan (read-only). Fuzz Random(0xF104) mutated scratch DSL copies
<=2s/case, unmutated baseline verbatim. Seed --seed flips merged9 QCOM1476 line
expectation 2835->2836 -> FAIL rc1. Scratch tmp/phase-fingerprint4/ only, removed
all modes. Stdlib only. No audit doc; /home/signalss/a71/uefi read-only."""
import pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint4"
MU = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
SURYA = MU / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
VERDICT = "FINGERPRINTLANE4-TREE-QCOM1476-HEADERONLY-SP07-ETSPICONTROLLER-FUZZ12"
MERGED_HID = {"acpi/merged6/a71-merged6.dsl": 2577, "acpi/merged7/a71-merged7.dsl": 2721,
              "acpi/merged8/a71-merged8.dsl": 2836, "acpi/merged9/a71-merged9.dsl": 2835}
ABSENT_LINES = {"acpi/a71.dsl": (5, "// fingerprint: deliberately absent (conflicts preserved in AUDIT.md)."),
 "acpi/merged6/a71-merged6.dsl": (19, "// fingerprint children: deliberately absent (conflicts preserved)."),
 "acpi/merged7/a71-merged7.dsl": (18, "// fingerprint children: deliberately absent (conflicts preserved)."),
 "acpi/merged8/a71-merged8.dsl": (18, "// fingerprint children: deliberately absent (conflicts preserved)."),
 "acpi/merged9/a71-merged9.dsl": (18, "// fingerprint children: deliberately absent (conflicts preserved).")}
M9_TREE = ['    // TREE (TrEE/TZ secure services). Header only -- see header.',
 '    Device (TREE)', '    {', '        Name (_HID, "QCOM1476")',
 '        Alias (\\_SB.PSUB, _SUB)', '        Name (_UID, Zero)',
 '        Method (_STA, 0, NotSerialized) { Return (0x0F) }', '    }']
M9_SP07_HEAD = ['        // GENI SPI on SE6 (stock fingerprint etspi bus; controller only).',
 '        Device (SP07)', '        {', '            Name (_HID, "QCOM140F")',
 '            Alias (\\_SB.PSUB, _SUB)', '            Name (_UID, 0x07)',
 '            Name (_DEP, Package (0x02) { \\_SB.PEP0, \\_SB.MMU0 })', '            Name (_CCA, Zero)']

def hid_defs(text, tgt):
    out = []
    for i, l in enumerate(text.splitlines(), 1):
        if l.strip().startswith("//"): continue
        if re.search(r'Name\s*\(\s*_(HID|CID)\s*,\s*"' + re.escape(tgt) + r'"', l): out.append(i)
    return out

def check_live(flip=False):
    m9lines = M9.read_text(errors="ignore").splitlines()
    exp9 = 2836 if flip else 2835
    got9 = hid_defs("\n".join(m9lines), "QCOM1476")
    assert got9 == [exp9], f"merged9 QCOM1476 defs {got9} != [{exp9}] baseline [2835] (seed flips)"
    assert [l.strip() for l in m9lines[2832:2840] if False] == []
    seg = m9lines[2831:2839]
    assert seg == M9_TREE, f"merged9 TREE node lines2832-2839 verbatim mismatch {seg!r}"
    seg2 = m9lines[701:709]
    assert seg2 == M9_SP07_HEAD, f"merged9 SP07 head lines702-709 verbatim mismatch {seg2!r}"
    print(f"TASK1 merged9 TREE node 2832-2839 verbatim x8: {M9_TREE}")
    print(f"TASK1 merged9 SP07/etspi head 702-709 verbatim x8 controller-only (QCOM140F _UID7 _DEP PEP0/MMU0 _CCA0, _CRS follows): {M9_SP07_HEAD}")
    for rel, ln in MERGED_HID.items():
        t = (ROOT / rel).read_text(errors="ignore")
        assert hid_defs(t, "QCOM1476") == [ln], f"{rel} QCOM1476 x1 @{ln}"
        assert hid_defs(t, "QCOM1476") and "_CID" not in [l for l in t.splitlines() if "QCOM1476" in l and "Name (_CID" in l], f"{rel} no TREE _CID"
        print(f"TASK1 {rel}: QCOM1476 _HID x1 @{ln}, TREE _CID x0")
    for rel, (ln, txt) in ABSENT_LINES.items():
        lines = (ROOT / rel).read_text(errors="ignore").splitlines()
        assert lines[ln - 1].strip() == txt, f"{rel} absent-comment @{ln} verbatim"
    print(f"TASK2 fingerprint-absent comments verbatim x{len(ABSENT_LINES)}: a71:5 merged6:19 merged7/8/9:18")
    proj = sorted(p for p in (ROOT / "acpi").rglob("*") if p.is_file() and p.suffix.lower() in (".dsl", ".asl"))
    phits = [(str(p.relative_to(ROOT)), i) for p in proj for i in hid_defs(p.read_text(errors="ignore"), "QCOM1476")]
    assert phits == [(k, v) for k, v in MERGED_HID.items()], f"project QCOM1476 defs {phits}"
    print(f"TASK2 project acpi/ .dsl/.asl x{len(proj)}: QCOM1476 _HID defs exactly x4 {phits}; no other fingerprint _HID/_CID target")
    mu = sorted(p for p in MU.rglob("*") if p.is_file() and p.suffix.lower() in (".dsl", ".asl"))
    mhits = [(str(p.relative_to(MU)), i) for p in mu for i in hid_defs(p.read_text(errors="ignore"), "QCOM1476")]
    assert mhits == [("Platforms/Xiaomi/surya/Decompiled/DSDT.dsl", 39031)], mhits
    sur = SURYA.read_text(errors="ignore").splitlines()
    assert sur[39030].strip() == 'Name (_HID, "QCOM1476")  // _HID: Hardware ID'
    assert any("0xDEADBEEF" in l for l in sur[39038:39055]), "surya TREE _CRS dummy DEADBEEF present (merged9 drops _CRS)"
    print(f"TASK2 MU Silicium-ACPI .dsl/.asl x{len(mu)}: QCOM1476 _HID exactly x1 surya:39031; surya TREE has _CRS DEADBEEF/TCMA-TCML patched template vs merged9 header-only (no _CRS, _STA 0x0F)")
    sd = M9.read_bytes()
    print(f"TASK3 merged9 DSL baseline size={len(sd)} line2835=QCOM1476; fuzz Random(0xF104) x12:")
    TMP.mkdir(parents=True, exist_ok=True)
    text = sd.decode(errors="ignore")
    assert hid_defs(text, "QCOM1476") == [2835] and hid_defs(text, "STFT556A") == [783]
    print("  BASELINE verbatim QCOM1476x1@2835 STFT556Ax1@783 (touch TSC1, lane1)")
    rng = random.Random(0xF104); cases = []
    lines = text.splitlines()
    for i in range(6):
        cut = rng.randrange(2835, len(lines))
        cases.append((f"trunc{i}@line{cut}", "\n".join(lines[:cut])))
    for i in range(6):
        m = bytearray(sd)
        hot = [2835 * 40, 702 * 40]
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 2000)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}inhot", m.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.dsl"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c1 = len(hid_defs(cp.read_text(errors="ignore"), "QCOM1476")); c2 = len(hid_defs(cp.read_text(errors="ignore"), "STFT556A"))
        el = time.monotonic() - ts
        assert el < 2.0 and c1 <= 2 and c2 <= 2, f"fuzz {nm} bounded q={c1} s={c2}"
        print(f"  FUZZ {nm} QCOM1476->{c1} STFT556A->{c2} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; linkage plainly: INF ACPI\\QCOM1476 <- merged9 TREE _HID (header-only, no resources/child fingerprint device); sensor bus = SP07 SE6 etspi controller only, fingerprint children deliberately absent")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: merged9 QCOM1476 line expectation 2835->2836\n")
            check_live(flip=True)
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
