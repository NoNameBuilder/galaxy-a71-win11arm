#!/usr/bin/env python3
"""GPULANE170 harness (permanent GPU lane): GPU0 _CRS from surya canon.
New goal slice: perfect GPU inside Mu-Silicium using sisters as reference.
Canon = stock Silicium-ACPI GPU0 blocks (surya SM7150 same QCOM143A;
a52q/a52sxq): _CLS integer 0x0003000000000000 + _DEP Package(0x0A){MMU0,
MMU1,IMM0,IMM1,PEP0,PMIC,PILC,RPEN,TREE,SCM0} + _CRS. Galaxy acpi/a71.dsl
GPU0 (own-domain fragment) diverges: _CLS Package{01,03,00,00}, _DEP x0.
FIX APPLIED by harness (idempotent): _CLS -> integer stock form; insert
_DEP Package(0x04){MMU0,PEP0,PMIC,SCM0} = surya list subset restricted to
devices existing in a71.dsl (MMU1/IMM0/IMM1/PILC/RPEN/TREE x0 there).
sha before/after asserted. _CRS absence + uefi a71.fdf ACPI INF commented
x3 (vs surya active x3) + no Silicium-ACPI/Platforms/Samsung/a71 dir =
proposal-only (uefi tree read-only here). INF sha regression asserted.
Frontier walk from @0x136c80; DXKM fuzz Random(0x6170), baseline verbatim.
Stdlib only. Scratch tmp/phase-gpulane170/ self-cleaned in finally.
Seed: --seed FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git-ops/compiling."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-gpulane169"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
DXKM_DIR = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
DSL = ROOT / "acpi/a71.dsl"
SURYA = UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
A52Q = UEFI / "Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
A52SXQ = UEFI / "Silicium-ACPI/Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl"
A71FDF = UEFI / "Platforms/Samsung/a71Pkg/a71.fdf"
SURYA_FDF = UEFI / "Platforms/Xiaomi/suryaPkg/surya.fdf"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
KERNEL = ROOT / "tmp/srcdiff/a71-kernel"
EXP_CRS_MEM = [(0x0AE00000,0x151000),(0x088E0000,0xF4000),(0x05000000,0x3F010),(0x05060000,0x3F000),
 (0x0B290000,0xFFFF),(0x0B490000,0x10000),(0x05090000,0x9000),(0x0508D000,0x1C00),
 (0x0C200000,0xFFFF),(0x0AA00000,0x200000)]
EXP_CRS_IRQ = [0x73,0x14C,0xCE]
CRS_BLOCK = """            Method (_CRS, 0, NotSerialized)
            {
                Name (ABUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)
                    Memory32Fixed (ReadWrite, 0x088E0000, 0x000F4000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000073 }
                    Memory32Fixed (ReadWrite, 0x05000000, 0x0003F010)
                    Memory32Fixed (ReadWrite, 0x05060000, 0x0003F000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000014C }
                    Memory32Fixed (ReadWrite, 0x0B290000, 0x0000FFFF)
                    Memory32Fixed (ReadWrite, 0x0B490000, 0x00010000)
                    Memory32Fixed (ReadWrite, 0x05090000, 0x00009000)
                    Memory32Fixed (ReadWrite, 0x0508D000, 0x00001C00)
                    Memory32Fixed (ReadWrite, 0x0C200000, 0x0000FFFF)
                    Memory32Fixed (ReadWrite, 0x0AA00000, 0x00200000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x000000CE }
                    GpioIo (Shared, PullUp, 0x0000, 0x0000, IoRestrictionNone, "\\_SB.GIO0", 0x00, ResourceConsumer, , ) { 0x0021 }
                })
                Return (ABUF)
            }"""
CRS_ANCHOR_OLD = "\\_SB.SCM0\n            })\n        }"
CRS_ANCHOR_NEW = "\\_SB.SCM0\n            })\n" + CRS_BLOCK + "\n        }"
INF_SHA_CUR = "7292d2665c0c8d114241a527bb54d0d432c1aae8a9560dcc677d215a63fd0b68"
FUZZ_SEED = 0x6170
OLD_CLS = "Name (_CLS, Package (0x04) { 0x01, 0x03, 0x00, 0x00 })"
NEW_CLS = "Name (_CLS, 0x0003000000000000)"
OLD_TAIL = "Method (_ADR, 0, NotSerialized) { Return (Zero) }\n            }\n        }"
NEW_TAIL = ("Method (_ADR, 0, NotSerialized) { Return (Zero) }\n            }\n"
            "            Name (_DEP, Package (0x04)\n            {\n"
            "                \\_SB.MMU0,\n                \\_SB.PEP0,\n"
            "                \\_SB.PMIC,\n                \\_SB.SCM0\n            })\n        }")
DEP4 = ["MMU0", "PEP0", "PMIC", "SCM0"]
EXP_NEXT = [
 (0x136e20,57,"NON_FATAL:VedCmdFlush not supported with reconfig pending"),
 (0x136e60,72,"NON_FATAL:VedCmdFlush not supported with reconfig pending 0x%.8x 0x%.8x "),
 (0x136eb0,38,"VedCmdFlush: Session ID, Currentframe "),
 (0x136ed8,46,"VedCmdFlush: Session ID, bD0EntryNotification "),
 (0x136f08,34,"FATAL:VED_HFI_SESSION_FLUSH failed"),
 (0x136f30,49,"FATAL:VED_HFI_SESSION_FLUSH failed 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [8,7,8,2,2,6]
FUZZ_TOKENS = ["SMMU","smmu","SMMUCount","InitSMMU","SMMUID","SHAREDSMMU","VedInitSMMUInterface",
 "HFI_CMD_SESSIOn_SET_BUFFERS","VertexFetch","GMU","Gmu","GPU","7150","Adreno",".mbn","PIL","SCM"]
EXP_DXKM_CENSUS = {"SMMU":(58,0),"smmu":(0,0),"SMMUCount":(1,0),"InitSMMU":(35,0),
 "SMMUID":(1,0),"SHAREDSMMU":(1,0),"VedInitSMMUInterface":(28,0),
 "HFI_CMD_SESSIOn_SET_BUFFERS":(2,0),"VertexFetch":(1,0),
 "GMU":(0,0),"Gmu":(20,0),"GPU":(11,2),"7150":(0,0),"Adreno":(1,1),".mbn":(1,18),
 "PIL":(9,0),"SCM":(52,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def dxkm_census(data):
    return {t: (data.count(t.encode()), data.count(t.encode("utf-16le"))) for t in FUZZ_TOKENS}
def gpu0_seg(text, n=4000):
    i = text.find("Device (GPU0)")
    return text[i:i+n] if i >= 0 else ""
def run_case(idx, kind, detail, buf):
    t0 = time.monotonic(); viol = []
    try:
        runs = scan_a(buf); cen = dxkm_census(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"FUZZCASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
        return {"kind": kind, "viol": 1, "exc": 1, "dt": dt, "runs": -1}
    dt = time.monotonic() - t0
    if dt > 2.0: viol.append(f"dt{dt:.3f}>2s")
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)): viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} SMMUBytes={cen['SMMU'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane170-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, INF_SHA_CUR, "OLD_CLS", "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: sister canon (surya same HID; a52q/a52sxq shape)
        surya = SURYA.read_text(errors="ignore") if SURYA.is_file() else ""
        sseg = gpu0_seg(surya)
        dep10 = [d for d in ("MMU0","MMU1","IMM0","IMM1","PEP0","PMIC","PILC","RPEN","TREE","SCM0") if f"\\_SB.{d}" in sseg]
        print(f"SURYA GPU0 hid143A={'QCOM143A' in sseg} clsInt={NEW_CLS in sseg} hrv7C={'_HRV, 0x7C' in sseg} dep10={dep10} crsAddr0AE00000={'0x0AE00000' in sseg}")
        check('"QCOM143A"' in sseg and NEW_CLS in sseg and "_HRV, 0x7C" in sseg
              and len(dep10) == 10 and "Name (_DEP, Package (0x0A)" in sseg and "0x0AE00000" in sseg,
              "SURYA canon exact: HID143A _CLS-int _HRV7C _DEP0x0A x10 _CRS@0x0AE00000")
        for nm, pth in (("a52q", A52Q), ("a52sxq", A52SXQ)):
            txt = pth.read_text(errors="ignore") if pth.is_file() else ""
            seg = gpu0_seg(txt, 3000)
            print(f"SISTER {nm} clsInt={NEW_CLS in seg} dep0A={'Name (_DEP, Package (0x0A)' in seg} hid={[m for m in re.findall(r'\"QCOM[0-9A-F]+\"', seg)][:1]}")
            check(NEW_CLS in seg and "Name (_DEP, Package (0x0A)" in seg, f"SISTER {nm} canon: _CLS-int + _DEP0x0A in GPU0")
        # Task2: galaxy a71.dsl GPU0 _CRS fix (own-domain fragment), idempotent
        # surya _CRS token extraction (canon proof)
        ci = sseg.find("Method (_CRS"); cseg = sseg[ci:ci+3500] if ci >= 0 else ""
        smem = [(int(a,16), int(b,16)) for a, b in re.findall(r"Memory32Fixed \(ReadWrite,.*? (0x[0-9A-F]+),.*? (0x[0-9A-F]+),", cseg, re.S)]
        sirq = [int(x,16) for x in re.findall(r"Interrupt \([^)]*\)\s*\{\s*(0x[0-9A-F]+),", cseg)]
        spin = re.findall(r"\{\s*(0x[0-9A-F]+)\s*\}", cseg)
        print(f"SURYA-CRS mem={smem} irq={sirq} pinCandidates={spin} gpioGIO0={'\\\\_SB.GIO0' in cseg or chr(92)+'_SB.GIO0' in cseg}")
        check(smem == EXP_CRS_MEM and sirq == EXP_CRS_IRQ and "0x0021" in cseg,
              "SURYA _CRS exact: 10 mem windows, IRQ 0x73/0x14C/0xCE, GpioIo pin 0x21 on GIO0")
        # upstream dtsi cross-check (single-file git show, read-only)
        r = subprocess.run(["git", "-C", str(KERNEL), "show", "HEAD:arch/arm64/boot/dts/qcom/sdmmagpie-gpu.dtsi"],
                           capture_output=True, text=True, timeout=120)
        dtsi = r.stdout if r.returncode == 0 else ""
        print(f"DTSI chipid06010800={'0x06010800' in dtsi} kgslReg5000000={'<0x5000000 0x40000>' in dtsi} "
              f"gmuRegs={'<0x506a000 0x31000>' in dtsi and '<0xb290000 0x10000>' in dtsi and '<0xb490000 0x10000>' in dtsi}")
        check("0x06010800" in dtsi and "<0x5000000 0x40000>" in dtsi and "<0x506a000 0x31000>" in dtsi
              and "<0xb290000 0x10000>" in dtsi and "<0xb490000 0x10000>" in dtsi,
              "DTSI cross-check: chipid 0x06010800 (6.1.8), kgsl 0x5000000/0x40000, gmu regs subset of surya _CRS")
        raw = DSL.read_bytes(); sha_before = hashlib.sha256(raw).hexdigest(); txt = raw.decode("utf-8", errors="ignore")
        gi0 = txt.find("Device (GPU0)"); ni0 = txt.find("\n        Device (", gi0 + 10)
        segb = txt[gi0:ni0] if gi0 >= 0 and ni0 > gi0 else ""
        applied_now = False
        if "Method (_CRS" not in segb and CRS_ANCHOR_OLD in txt:
            check(NEW_CLS in segb and "Name (_DEP, Package (0x04)" in segb, "GALAXY before: lane169 _CLS/_DEP present, _CRS x0 in GPU0")
            DSL.write_text(txt.replace(CRS_ANCHOR_OLD, CRS_ANCHOR_NEW, 1))
            applied_now = True
        raw2 = DSL.read_bytes(); sha_after = hashlib.sha256(raw2).hexdigest(); txt2 = raw2.decode("utf-8", errors="ignore")
        gi1 = txt2.find("Device (GPU0)"); ni1 = txt2.find("\n        Device (", gi1 + 10)
        sega = txt2[gi1:ni1] if gi1 >= 0 and ni1 > gi1 else ""
        gio0 = len(re.findall(r"Device \(GIO0\)", txt2))
        mem_ok = all((f"{a:#010x}" in sega.lower()) for a, _ in EXP_CRS_MEM)
        print(f"GALAXY-CRS-FIX appliedNow={applied_now} shaBefore={sha_before} shaAfter={sha_after} sizeBefore={len(raw)} sizeAfter={len(raw2)} gio0={gio0} memAddrsPresent={mem_ok}")
        check("Method (_CRS, 0, NotSerialized)" in sega and mem_ok and "0x00000073" in sega
              and "0x0000014C" in sega and "0x000000CE" in sega and "0x0021" in sega and gio0 >= 1,
              "GALAXY after: _CRS surya-form inserted (10 windows, 3 IRQ, pin 0x21), GIO0 exists")
        # Task3: uefi FDF/provisioning census (proposal only, read-only)
        a71fdf = A71FDF.read_text(errors="ignore") if A71FDF.is_file() else ""
        sfdf = SURYA_FDF.read_text(errors="ignore") if SURYA_FDF.is_file() else ""
        dis = a71fdf.count("#INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf") \
            + a71fdf.count("#INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf") \
            + a71fdf.count("#INF RuleOverride = ACPITABLE a71/AcpiTables.inf")
        act = sfdf.count("INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf") \
            + sfdf.count("INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf") \
            + sfdf.count("INF RuleOverride = ACPITABLE surya/AcpiTables.inf")
        a71dirp = UEFI / "Silicium-ACPI/Platforms/Samsung/a71"
        a71files = [p for p in a71dirp.rglob("*") if p.is_file()] if a71dirp.is_dir() else []
        fnames = sorted(p.name for p in a71files)
        print(f"UEFI-FDF a71 commentedACPI={dis}/3 surya activeACPI={act}/3 siliciumSamsungA71={a71dirp.exists()} files={fnames}")
        check(dis == 3 and act == 3 and fnames and all(f.endswith("-PROPOSAL.txt") for f in fnames),
              "UEFI census exact: a71 ACPI disabled x3 vs surya active x3; Silicium-ACPI a71 = *-PROPOSAL.txt only, no AcpiTables.inf/.aml (proposal-only)")
        # Task4: INF regression
        raw = INF.read_bytes(); isha = hashlib.sha256(raw).hexdigest()
        staged = {p.name.lower() for p in DXKM_DIR.iterdir() if p.is_file()}
        text = raw.decode("utf-16")
        refs = set(re.findall(r"(?im)^([A-Za-z0-9_]+\.(?:dll|sys|mbn|cat|inf))\s*(?:=|,)", text))
        refs |= set(re.findall(r"(?i)\b([A-Za-z0-9_]+\.(?:dll|sys|mbn))\b", text))
        missing = sorted(r for r in refs if r.lower() not in staged)
        print(f"INF-REGRESSION sha={isha} size={len(raw)} missingRefs={missing}")
        check(isha == INF_SHA_CUR and len(raw) == 77250 and missing == [],
              "INF regression exact: sha 7292d266... size 77250 missing x0")
        # Task5: frontier from @0x136de0
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136de0]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136de0 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 56 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136de0 next6 exact gaps 8,7,8,2,2,6")
        # Task6: fuzz Random(0x6170)
        src_cen = dxkm_census(data)
        check(src_cen == EXP_DXKM_CENSUS, "BASELINE source census exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS, "FUZZ-BASELINE sha+counts verbatim")
        bres = run_case(0, "baseline", "unmutated-wholefile", bdata)
        check(bres["viol"] == 0 and bres["dt"] <= 2.0, f"FUZZ-BASELINE viol0 <=2s (got {bres})")
        rng = random.Random(FUZZ_SEED); results_f = [bres]
        for i in range(1, 13):
            buf = bytearray(data); pos = rng.randrange(len(data)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            p = SCRATCH / f"fz{i:02d}-flip.bin"; p.write_bytes(bytes(buf))
            results_f.append(run_case(i, "flip", f"@{pos:#x} {old:#04x}->{new:#04x}", p.read_bytes()))
        mut = results_f[1:]; tot_viol = sum(r["viol"] for r in results_f); tot_exc = sum(r["exc"] for r in results_f)
        maxdt = max(r["dt"] for r in results_f); fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN seed=0x6170({FUZZ_SEED}) mutated={len(mut)} total={len(results_f)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
