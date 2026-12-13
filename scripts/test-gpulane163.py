#!/usr/bin/env python3
"""GPULANE163 harness (permanent GPU lane, drivers-first amendment):
DXKM INF (qcdx7150.inf, UTF-16LE) vs staged files + upstream text diff.
PROVEN DISCREPANCY FIXED (INF text only, per amendment): INF referenced
qcdx12arm32um7150.dll x4 (SourceDisksFiles, SignatureAttributes,
UserModeDriverNameWow2, QCDX.Files.NTarm_13) but staged file is
qcdx12arm32um7185.dll — the ONLY INF<->disk mismatch in the package.
Fix: byte-level UTF-16LE name replace um7150->um7185 (same length, size
unchanged), asserted before/after sha+tokens; .sys/.cat read-only.
Cat census: qcdx7150.cat member names are all *7180* + rn9_dx.inf (no
7150 members) — mismatch proposed in brief only, NOT fixed (binary,
re-signing out of scope, no compiling).
Upstream: a71-common proprietary '# Graphics (Adreno firmware)' =
a618_gmu.bin/a630_gmu.bin/a630_sqe.fw; a71-device proprietary GPU hits =
camera gpu only; INF firmware = qcvss7150.mbn+qcdxkmsuc7150.mbn only
(a618/a630/gmu.bin x0 in INF and DXKM .sys) — no firmware-staging fix
proven. ACPI census: acpi/a71.dsl _HID QCOM143A matches INF HWID row.
Frontier walk from @0x1365a8; DXKM fuzz Random(0x6163), baseline verbatim.
Stdlib only. Scratch tmp/phase-gpulane163/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git/compiling."""
import hashlib, pathlib, random, re, shutil, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane163"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
CAT = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.cat"
DXKM_DIR = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
COMMON_PROP = ROOT / "tmp/srcdiff/a71-common/proprietary-files.txt"
DEVICE_PROP = ROOT / "tmp/srcdiff/a71-device/proprietary-files.txt"
ACPI_DSL = ROOT / "acpi/a71.dsl"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF_SHA_BEFORE = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
INF_SIZE = 77110
OLD_NAME = "qcdx12arm32um7150.dll"
NEW_NAME = "qcdx12arm32um7185.dll"
FUZZ_SEED = 0x6163
EXP_CAT_NAMES = ['qcdx11arm32um7180.dll','qcdx11arm64xum7180.dll','qcdx11x86um7180.dll',
 'qcdx12arm32um7180.dll','qcdx12arm64xum7180.dll','qcdx12x86um7180.dll',
 'qcdxarm32compiler7180.dll','qcdxarm64xcompiler7180.dll','qcdxkm7180.sys',
 'qcdxkmsuc7180.mbn','qcdxsdarm32.dll','qcdxsdarm64x.dll','qcdxsdx86.dll',
 'qcdxx86compiler7180.dll','qchdcpumd7180.dll','qcvidencarm64xmfth2647180.dll',
 'qcvidencarm64xmfthevc7180.dll','qcvidencarm64xum7180.dll','qcvidencmfth2647180.dll',
 'qcvidencmfthevc7180.dll','qcvidencum7180.dll','qcvss7180.mbn','rn9_dx.inf']
EXP_COMMON_FW = ["vendor/firmware/a618_gmu.bin","vendor/firmware/a630_gmu.bin","vendor/firmware/a630_sqe.fw"]
EXP_NEXT = [
 (0x1365f0,48,"VED_HFI_SESSION_END for pending close, sessionid"),
 (0x136628,36,"FATAL:HFI_CMD_SYS_SESSION_END failed"),
 (0x136650,51,"FATAL:HFI_CMD_SYS_SESSION_END failed 0x%.8x 0x%.8x "),
 (0x136688,70,"FATAL:VedDecodeSetDownsample: UpdateOPBInfo is not set for first frame"),
 (0x1366d0,85,"FATAL:VedDecodeSetDownsample: UpdateOPBInfo is not set for first frame 0x%.8x 0x%.8x "),
 (0x136728,42,"VedDecodeSetDownsample enabled for OUTPUT2")]
EXP_NEXT_GAPS = [8,8,4,5,2,3]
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
def inf_refs(text):
    refs = set(re.findall(r"(?im)^([A-Za-z0-9_]+\.(?:dll|sys|mbn|cat|inf))\s*(?:=|,)", text))
    refs |= set(re.findall(r"(?i)\b([A-Za-z0-9_]+\.(?:dll|sys|mbn))\b", text))
    return refs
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
            flipped = SCRATCH / "test-gpulane163-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, INF_SHA_BEFORE, "EXP_CAT_NAMES", "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: INF before-state + fix (INF text only) + after-state asserts
        staged = {p.name.lower(): p.name for p in DXKM_DIR.iterdir() if p.is_file()}
        raw = INF.read_bytes()
        sha_before = hashlib.sha256(raw).hexdigest()
        old_b = OLD_NAME.encode("utf-16le"); new_b = NEW_NAME.encode("utf-16le")
        assert len(old_b) == len(new_b)
        n_old = raw.count(old_b); n_new = raw.count(new_b)
        text_before = raw.decode("utf-16")
        refs_before = inf_refs(text_before)
        missing_before = sorted(r for r in refs_before if r.lower() not in staged)
        print(f"INF-BEFORE sha={sha_before} size={len(raw)} oldNameCount={n_old} newNameCount={n_new} missingRefs={missing_before}")
        applied = False
        if sha_before == INF_SHA_BEFORE and n_old == 4 and n_new == 0 and missing_before == [OLD_NAME]:
            raw_after = raw.replace(old_b, new_b)
            INF.write_bytes(raw_after)
            applied = True
            print(f"INF-FIX APPLIED: {OLD_NAME} -> {NEW_NAME} x4 (UTF-16LE byte replace, same length)")
        elif n_old == 0 and n_new == 4:
            raw_after = raw
            print("INF-FIX ALREADY-APPLIED on previous run (idempotent re-run)")
        else:
            raw_after = raw
            print("INF-FIX NOT-APPLIED: unexpected before-state")
        sha_after = hashlib.sha256(raw_after).hexdigest()
        text_after = raw_after.decode("utf-16")
        refs_after = inf_refs(text_after)
        missing_after = sorted(r for r in refs_after if r.lower() not in staged)
        unref_after = sorted(f for f in staged.values()
                             if f.lower() not in {r.lower() for r in refs_after}
                             and f.lower() not in ("qcdx7150.cat", "qcdx7150.inf"))
        print(f"INF-AFTER sha={sha_after} size={len(raw_after)} missingRefs={missing_after} unrefStaged={unref_after}")
        check(len(raw) == INF_SIZE and len(raw_after) == INF_SIZE and sha_before in (INF_SHA_BEFORE, sha_after),
              "INF size 77110 unchanged by fix")
        check(missing_before == [OLD_NAME] or (n_old == 0 and n_new == 4),
              "INF-BEFORE mismatch proven: sole missing ref = qcdx12arm32um7150.dll")
        check(raw_after.count(old_b) == 0 and raw_after.count(new_b) == 4 and missing_after == [] and unref_after == [],
              "INF-AFTER exact: old x0 new x4, no missing refs, no unreferenced staged files (cat/inf excluded)")
        check(sha_after != INF_SHA_BEFORE and applied or n_old == 0,
              f"INF sha transition recorded before={sha_before[:12]} after={sha_after[:12]} applied={applied}")
        # Task2: cat census (read-only evidence, proposal only)
        cat = CAT.read_bytes()
        ustrs = [m.group().decode("utf-16le") for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", cat)]
        cat_names = sorted({s for s in ustrs if re.search(r"\.(dll|sys|mbn|inf|cat)$", s, re.I)})
        cat7150 = [n for n in cat_names if "7150" in n]
        print(f"CAT members={len(cat_names)} all7180+rn9={cat_names == EXP_CAT_NAMES} members7150={cat7150}")
        check(cat_names == EXP_CAT_NAMES and cat7150 == [],
              "CAT exact: 23 members all *7180* + rn9_dx.inf, 7150 members x0 (cat mismatch -> brief proposal, not fixed)")
        # Task3: upstream proprietary + INF/DXKM firmware tokens
        common_lines = COMMON_PROP.read_text(errors="ignore").splitlines() if COMMON_PROP.is_file() else []
        ci = [i for i, l in enumerate(common_lines) if l.strip() == "# Graphics (Adreno firmware)"]
        fw = [l.strip() for l in common_lines[ci[0]+1:ci[0]+4]] if ci else []
        print(f"UPSTREAM common Adreno-firmware section @line{ci[0]+1 if ci else -1}: {fw}")
        dev_lines = DEVICE_PROP.read_text(errors="ignore").splitlines() if DEVICE_PROP.is_file() else []
        dev_gpu = [l.strip() for l in dev_lines if re.search(r"adreno|kgsl|gpu|gmu|qcvss|qcdxkmsuc|\.mbn", l, re.I)]
        print(f"UPSTREAM device proprietary GPU hits ({len(dev_gpu)}): {dev_gpu}")
        inf_fw = sorted({r for r in refs_after if r.lower().endswith(".mbn")})
        print(f"INF firmware refs={inf_fw} a618={text_after.count('a618')} A618={text_after.count('A618')} gmu.bin={text_after.count('gmu.bin')}")
        check(fw == EXP_COMMON_FW and len(dev_gpu) == 2 and all("camera" in l and "gpu" in l for l in dev_gpu),
              "UPSTREAM exact: common fw=a618_gmu/a630_gmu/a630_sqe; device GPU hits=camera-only x2")
        check(inf_fw == ["qcdxkmsuc7150.mbn", "qcvss7150.mbn"]
              and text_after.count("a618") == 0 and text_after.count("gmu.bin") == 0
              and data.count(b"7185") == 0 and data.count(b"7185".decode().encode("utf-16le")) == 0
              and data.count(b"a618") == 0 and data.count(b"gmu.bin") == 0,
              "FW verdict: INF stages qcvss7150+qcdxkmsuc7150 .mbn only; a618_gmu/a630 x0 in INF+DXKM (no staging fix proven)")
        # Task4: ACPI fragment census (read-only)
        dsl = ACPI_DSL.read_text(errors="ignore") if ACPI_DSL.is_file() else ""
        hid = dsl.count('_HID, "QCOM143A"'); hrv = [l.strip() for l in dsl.splitlines() if "_HRV" in l]
        hwids = re.findall(r"ACPI\\[^\s,]+", text_after)
        print(f"ACPI a71.dsl QCOM143A-HID count={hid} HRV lines={hrv[:3]} INF HWID rows={hwids}")
        check(hid == 1 and "ACPI\\QCOM143A" in text_after,
              "ACPI exact: fragment _HID QCOM143A x1 matches INF ACPI\\QCOM143A HWID row (no fragment fix proven)")
        # Task5: frontier from @0x1365a8
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x1365a8]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x1365a8 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 64 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @1365a8 next6 exact gaps 8,8,4,5,2,3")
        # Task6: fuzz Random(0x6163)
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
        print(f"FUZZ-BREAKDOWN seed=0x6163({FUZZ_SEED}) mutated={len(mut)} total={len(results_f)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
