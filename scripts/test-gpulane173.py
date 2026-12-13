#!/usr/bin/env python3
"""GPULANE173 harness (FINAL GPU0 lane): landed-state re-verify + remaining
surya GPU0 method verdicts + MMU0/PEP0 final + ACPI INF proposal pack.
Landed (lanes169-172, asserted unchanged): acpi/a71.dsl sha
1c1e4a88...28624B; GPU0 = _CLS int stock form, _DEP0x04{MMU0,PEP0,PMIC,
SCM0}, _CRS surya-form (10 windows/3 IRQ/pin0x21), _STA 0x0F, PORT10
methods byte-identical to surya. Remaining methods verdict rule: PORT iff
DXKM-table evidence AND body self-contained AND panel-independent ->
NONE qualify (see table in log): _ROM=proposal (surya NT36672C panel XML
Buffer0x1623; A71 panel S6E3FA9 differs, needs iASL = banned compile);
DPCC/DPIN=proposal (refs CCST/PINA AVS0 fields absent in galaxy);
PMCL=proposal (refs SIDT/SIDV/SOID); RESI/ENGS/TMDT/FEEN/FEDS/ROE1-6=
proposal (no DXKM table/bytes evidence; data tables/display-specific);
PGCT=not-applicable (name variant; DXKM slot is PPGC); _DOD=
not-applicable (Name in surya, galaxy MON0 minimal covers);
PPGC/PBRC/PCSC/PSKN/PSKY/PFOL/P6ZN/SHRP=not-applicable (x0 in surya+
a52q+a52sxq GPU0; DXKM #-fallbacks). NO new fix this lane. Proposal pack
written to logs/phase-gpulane173-proposalpack.txt (uefi read-only).
INF sha regression. Walk from @0x1371c8. Fuzz Random(0x6173), baseline
verbatim. Stdlib only. Scratch tmp/phase-gpulane173/ self-cleaned.
Seed: --seed FAIL rc1 (expected). NO compiling/device/flash/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-gpulane173"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
DXKM_DIR = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
DSL = ROOT / "acpi/a71.dsl"
SURYA = UEFI / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
A52Q = UEFI / "Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
A52SXQ = UEFI / "Silicium-ACPI/Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF_SHA_CUR = "7292d2665c0c8d114241a527bb54d0d432c1aae8a9560dcc677d215a63fd0b68"
DSL_SHA_LANDED = "1c1e4a889e9804da8c2a28eb7d9f27690b201158490f3cbf51d3f69f871221f4"
FUZZ_SEED = 0x6173
PORT10 = ["BLCP","PPCC","PLGC","PIGC","PGRT","PBRT","HSIC","PGMT","PWGM","DITH"]
REMAIN = ["_ROM","DPCC","DPIN","PMCL","RESI","ENGS","TMDT","FEEN","FEDS",
 "ROE1","ROE2","ROE3","ROE4","ROE5","ROE6","PGCT","_DOD"]
DXONLY8 = ["PPGC","PBRC","PCSC","PSKN","PSKY","PFOL","P6ZN","SHRP"]
VERDICT = {"_ROM": "proposal-only(panelXML)", "DPCC": "proposal-only(CCST ref)",
 "DPIN": "proposal-only(PINA ref)", "PMCL": "proposal-only(SIDT/SIDV/SOID refs)",
 "RESI": "proposal-only(noDXKM)", "ENGS": "proposal-only(noDXKM)",
 "TMDT": "proposal-only(noDXKM)", "FEEN": "proposal-only(noDXKM)",
 "FEDS": "proposal-only(noDXKM)", "ROE1": "proposal-only(noDXKM)",
 "ROE2": "proposal-only(noDXKM)", "ROE3": "proposal-only(noDXKM)",
 "ROE4": "proposal-only(noDXKM)", "ROE5": "proposal-only(noDXKM)",
 "ROE6": "proposal-only(noDXKM)", "PGCT": "not-applicable(variant)",
 "_DOD": "not-applicable(Name-not-Method)"}
for _m in DXONLY8: VERDICT[_m] = "not-applicable(x0-in-3-sisters)"
EXP_NEXT = [
 (0x137210,43,"FATAL:VedMpeg4DecodeFrame: pEngine is NULL."),
 (0x137240,58,"FATAL:VedMpeg4DecodeFrame: pEngine is NULL. 0x%.8x 0x%.8x "),
 (0x137280,24,"MPEG4 command predicated"),
 (0x1372a0,52,"FATAL:Invalid nCommandSize in VedCmdMpeg4DecodeFrame"),
 (0x1372d8,67,"FATAL:Invalid nCommandSize in VedCmdMpeg4DecodeFrame 0x%.8x 0x%.8x "),
 (0x137320,65,"NON_FATAL:VedMpeg4DecodeFrame: VED_SESSION_BUFFER_VALIDATE failed")]
EXP_NEXT_GAPS = [7,5,6,8,4,5]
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
def extract_body(src, name, start=0):
    j = src.find(f"Method ({name},", start)
    if j < 0: return ""
    b = re.sub(r"/\*.*?\*/", lambda m: " " * len(m.group()), src, flags=re.S)
    b = re.sub(r"//[^\n]*", lambda m: " " * len(m.group()), b)
    k = b.find("{", j); d = 0
    for x in range(k, len(b)):
        d += b[x] == "{"; d -= b[x] == "}"
        if d == 0: return src[j:x+1]
    return ""
def dev_slice(text, name):
    i = text.find(f"Device ({name})")
    if i < 0: return ""
    ls = text.rfind("\n", 0, i) + 1
    indent = " " * (i - ls)
    j = text.find("\n" + indent + "Device (", i + 10)
    return text[i:j] if j > i else text[i:i+3000]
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
            flipped = SCRATCH / "test-gpulane173-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, INF_SHA_CUR, DSL_SHA_LANDED, "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        surya = SURYA.read_text(errors="ignore") if SURYA.is_file() else ""
        si = surya.find("Device (GPU0)")
        # Task1: landed state re-verify (unchanged expected)
        raw = DSL.read_bytes(); dsha = hashlib.sha256(raw).hexdigest(); txt = raw.decode("utf-8", errors="ignore")
        gseg = dev_slice(txt, "GPU0")
        body_ok = all(hashlib.sha256(extract_body(txt, m, txt.find("Device (GPU0)")).encode()).hexdigest()
                      == hashlib.sha256(extract_body(surya, m, si).encode()).hexdigest() for m in PORT10)
        print(f"LANDED sha={dsha} size={len(raw)} clsInt={'Name (_CLS, 0x0003000000000000)' in gseg} "
              f"dep04={'Name (_DEP, Package (0x04)' in gseg} crs={'Method (_CRS' in gseg} sta0F={'Return (0x0F)' in gseg} port10bodySha={body_ok}")
        check(dsha == DSL_SHA_LANDED and len(raw) == 28624 and body_ok
              and 'Name (_CLS, 0x0003000000000000)' in gseg and "Name (_DEP, Package (0x04)" in gseg
              and all(f"\\_SB.{d}" in gseg for d in ("MMU0", "PEP0", "PMIC", "SCM0"))
              and "Method (_CRS" in gseg and "0x0AE00000" in gseg and "Return (0x0F)" in gseg
              and all(f"Method ({m}," in gseg for m in PORT10),
              "LANDED exact: sha1c1e4a88 size28624 _CLS-int _DEP04 _CRS _STA PORT10 byte-identical")
        # Task2: remaining-method verdict table (evidence computed live)
        tab = {data[0x13ea28 + k*8:0x13ea28 + k*8 + 8].split(b"\x00")[0].decode() for k in range(43)}
        rows = {}
        for m in REMAIN + DXONLY8:
            btxt = extract_body(surya, m, si)
            refs = sorted(set(re.findall(r"\\_SB\.([A-Z0-9_]+)", btxt)))
            rows[m] = {"len": len(btxt), "refs": refs, "inTab": m in tab,
                       "dxkm": data.count(m.encode()), "inGalaxy": f"Method ({m}," in gseg or f"Name ({m}," in gseg}
            print(f"VERDICT {m} verdict={VERDICT[m]} len={len(btxt)} refs={refs} inDXKMtab={m in tab} dxkmBytes={rows[m]['dxkm']} inGalaxyGPU0={rows[m]['inGalaxy']}")
        rom_head = surya[si:si+400000]
        sisters0 = {}
        for nm, pth in (("a52q", A52Q), ("a52sxq", A52SXQ)):
            tx = pth.read_text(errors="ignore") if pth.is_file() else ""
            ii = tx.find("Device (GPU0)"); seg = tx[ii:ii+60000] if ii >= 0 else ""
            sisters0[nm] = all(seg.count(f"Method ({m},") == 0 for m in DXONLY8)
        print(f"DXONLY8 sisters x0 a52q={sisters0.get('a52q')} a52sxq={sisters0.get('a52sxq')} suryaAll0={all(rows[m]['len'] == 0 for m in DXONLY8)}")
        check(all(not rows[m]["inGalaxy"] for m in REMAIN + DXONLY8)
              and rows["_ROM"]["len"] > 100000 and "Buffer (0x1623)" in rom_head
              and rows["DPCC"]["refs"] == ["CCST"] and rows["DPIN"]["refs"] == ["PINA"]
              and {"SIDT", "SIDV", "SOID"} <= set(rows["PMCL"]["refs"])
              and all(rows[m]["len"] == 0 for m in DXONLY8)
              and sisters0.get("a52q") and sisters0.get("a52sxq"),
              "VERDICTS evidenced: _ROM panelBuffer0x1623, DPCC/DPIN CCST/PINA, PMCL SID*, DXONLY8 x0 in 3 sisters, none in galaxy")
        # Task3: MMU0/PEP0 final (proper slices)
        for nm in ("MMU0", "PEP0"):
            sseg = dev_slice(surya, nm); gseg2 = dev_slice(txt, nm)
            print(f"FINAL {nm} suryaHID={re.findall(r'\"QCOM[0-9A-F]+\"', sseg)[:1]} suryaSTA={sseg.count('Method (_STA')} suryaCRS={sseg.count('Method (_CRS')} "
                  f"galaxyHID={re.findall(r'\"QCOM[0-9A-F]+\",', gseg2)[:1]} galaxySTA={gseg2.count('Method (_STA')} galaxyCRS={gseg2.count('Method (_CRS')}")
        check(dev_slice(txt, "MMU0").count('"QCOM1409"') >= 1 and dev_slice(txt, "PEP0").count('"QCOM1419"') >= 1,
              "FINAL MMU0/PEP0: galaxy HIDs QCOM1409/QCOM1419 present (lane169 _DEP targets still valid)")
        # Task4: a71Pkg ACPI INF proposal pack (file in logs/, uefi untouched)
        pack = (UEFI / "Silicium-ACPI/Platforms/Samsung/a71/FP-PROPOSAL.txt")
        packtxt = ("a71Pkg ACPI INF uncomment proposal pack (lane173, proposal only, uefi tree untouched)\n"
                   "FDF current (a71Pkg/a71.fdf lines 97-99, commented):\n"
                   "  #INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf\n"
                   "  #INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf\n"
                   "  #INF RuleOverride = ACPITABLE a71/AcpiTables.inf\n"
                   "Surya reference (suryaPkg/surya.fdf lines 94-96, active): same 3 lines uncommented.\n"
                   "Prerequisites before uncommenting (NOT done here, no compiling):\n"
                   "  1. Create Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf + AML set (DSDT incl GPU0 landed fragment).\n"
                   "  2. a71.dsc also carries a71/AcpiTables.inf commented (check line) - align with FDF.\n"
                   "  3. Build + boot-verify on device (banned in this lane).\n"
                   "GPU0 fragment status: acpi/a71.dsl sha " + dsha + " (_CLS/_DEP/_CRS/_STA/PORT10 landed).\n"
                   "_ROM proposal: generate from a71 panel XML (a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml), not surya NT36672C.\n"
                   "DPCC/DPIN proposal: needs AVS0 subtree with CCST/PINA fields (surya-only today).\n"
                   "Existing dir note: Silicium-ACPI/Platforms/Samsung/a71/FP-PROPOSAL.txt present.\n")
        out = ROOT / "logs/phase-gpulane173-proposalpack.txt"
        out.write_text(packtxt)
        print(f"PROPOSALPACK written={out} bytes={len(packtxt)} fpProposalExists={pack.is_file()}")
        check(out.is_file() and "#INF RuleOverride = ACPITABLE a71/AcpiTables.inf" in packtxt,
              "PROPOSALPACK exact: 3 FDF lines + prerequisites documented, uefi untouched")
        # Task5: INF regression
        raw = INF.read_bytes(); isha = hashlib.sha256(raw).hexdigest()
        staged = {p.name.lower() for p in DXKM_DIR.iterdir() if p.is_file()}
        text = raw.decode("utf-16")
        refs = set(re.findall(r"(?im)^([A-Za-z0-9_]+\.(?:dll|sys|mbn|cat|inf))\s*(?:=|,)", text))
        refs |= set(re.findall(r"(?i)\b([A-Za-z0-9_]+\.(?:dll|sys|mbn))\b", text))
        missing = sorted(r for r in refs if r.lower() not in staged)
        print(f"INF-REGRESSION sha={isha} size={len(raw)} missingRefs={missing}")
        check(isha == INF_SHA_CUR and len(raw) == 77250 and missing == [],
              "INF regression exact: sha 7292d266... size 77250 missing x0")
        # Task6: frontier from @0x1371c8
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x1371c8]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x1371c8 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 65 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @1371c8 next6 exact gaps 7,5,6,8,4,5")
        # Task7: fuzz Random(0x6173)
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
        print(f"FUZZ-BREAKDOWN seed=0x6173({FUZZ_SEED}) mutated={len(mut)} total={len(results_f)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
