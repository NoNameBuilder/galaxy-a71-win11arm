#!/usr/bin/env python3
"""Verify-mode harness for acpi/merged7/a71-merged7.dsl (stdlib only).

Merged7 = merged6 base (sha 428b5937...) + in merged7 copy only:
gpu-imm transplant (DK: IMM0/IMM1 header-only QCOM149B + GPU0 _DEP
10-target sister set), extra-audio verbatim (CT: ARPD QCOM148A),
extra-touchwin TSC1 transplant before IC10 (CY: STFT556A @0x49).
Sensors (DM) ZERO-SCOPE NEGATIVE: no device added, SEN2 retained.
SDslot (DJ) NEGATIVE: no SDC1. PWRBTN (DF) NEGATIVE comment-only: no-op.

Checks: iasl 0/0 (+AML size vs merged6); dup paths 0 (+seed);
presence checklist per lane snapshot incl GPU0 _DEP final form +
all _DEP targets resolve; validator subprocess (scripts/check-acpi.py,
sha snapshotted start+end) - exit0 expected, but if the merged6 baseline
itself carries a pre-existing FAIL (external DTS drift vs MERGE6 time,
see MERGE7-REPORT.md), merged7 must carry the identical FAIL set and
no new FAIL. If the merged6 DSL / checker / moorea patch are absent
from the worktree (skip-worktree pruned tree, see MERGE7-REPORT.md),
they are extracted from git HEAD into harness scratch (shas printed)
and the validator is run with explicit --patch/--dts/--stock-dts.
Scratch tmp/phase-merge7/harness removed on exit.
Exit 0=PASS, 1=FAIL.
"""
import hashlib, pathlib, re, shutil, subprocess, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED7 = ROOT / "acpi/merged7/a71-merged7.dsl"
MERGED6 = ROOT / "acpi/merged6/a71-merged6.dsl"
CHECKER = ROOT / "scripts/check-acpi.py"
GPU_PATCH = ROOT / "patches/gpu-imm-complete.patch"
TMP = ROOT / "tmp/phase-merge7/harness"
B = chr(92)
fails = []
npass = [0]

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if ok: npass[0] += 1
    else: fails.append(name)

def blank_comments(text):
    def rep(m): return "".join("\n" if c == "\n" else " " for c in m.group(0))
    text = re.sub(r"/\*.*?\*/", rep, text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut, i = False, len(line), 0
        while i < len(line) - 1:
            c = line[i]
            if c == '"': in_str = not in_str
            elif not in_str and line[i:i+2] == "//": cut = i; break
            i += 1
        out.append(line[:cut] + " " * (len(line) - cut))
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")

TOK = re.compile(r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
                 r"|\b(Device|ThermalZone|PowerResource|Name|Method|Scope)\s*\(\s*([^,\)]+)"
                 r"|([{}])")

def scan_paths(text):
    clean = blank_comments(text)
    registry, dups, stack, pending = {}, [], [], None
    def cur(): return stack[-1] if stack and stack[-1] else ""
    def reg(path, line):
        if path in registry: dups.append(f"{path} lines {registry[path]}+{line}")
        else: registry[path] = line
    for m in TOK.finditer(clean):
        line = clean.count("\n", 0, m.start()) + 1
        if m.group(0) in "{}":
            if m.group(0) == "{": stack.append(pending); pending = None
            elif stack: stack.pop()
            continue
        if m.group(1):
            b = cur(); reg(f"{b}.{m.group(1)}" if b else m.group(1), line); continue
        kind, arg = m.group(2), m.group(3).strip()
        if kind == "Scope":
            p = arg.lstrip(B)
            pending = p if arg.startswith(B) or not cur() else f"{cur()}.{p}"
            continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        b = cur(); path = f"{b}.{name}" if b else name
        reg(path, line)
        if kind in ("Device", "ThermalZone", "Method", "PowerResource"): pending = path
    return registry, dups

def seg(text, kind, name):
    m = re.search(rf"\b{kind}\s*\(\s*{name}\s*(?:\)|,)", text)
    if not m: return ""
    o = text.index("{", m.start()); depth, i = 0, o
    while i < len(text):
        if text[i] == "{": depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0: return text[m.start():i + 1]
        i += 1
    return ""

def compact(s):
    return re.sub(r"\s+", "", s)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

def summary(out):
    m = re.search(r"^SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out, re.M)
    return tuple(int(x) for x in m.groups()) if m else None

def sha_of(p): return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None

def dev_count(clean, name):
    return len(re.findall(rf"\bDevice\s*\(\s*{name}\s*\)", clean))

def git_extract(rel, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["git", "cat-file", "-p", f"HEAD:{rel}"],
                       capture_output=True, timeout=60, cwd=str(ROOT))
    if r.returncode != 0:
        return None
    dest.write_bytes(r.stdout)
    return dest

def resolve_input(rel):
    """Worktree file if present, else git-HEAD extraction into harness mirror."""
    p = ROOT / rel
    if p.is_file():
        return p, "worktree"
    TMP.mkdir(parents=True, exist_ok=True)
    dest = TMP / "mirror" / rel
    got = git_extract(rel, dest)
    return (got, "git-HEAD") if got else (p, "MISSING")

DTS_EXPLICIT = [
    "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
    "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts",
    "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts",
]
STOCK_EXPLICIT = [
    "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi",
    "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-usb.dtsi",
]

def main():
    check("merged7 exists", MERGED7.is_file(), str(MERGED7))
    merged6_r, merged6_src = resolve_input("acpi/merged6/a71-merged6.dsl")
    checker_r, checker_src = resolve_input("scripts/check-acpi.py")
    gpu_r, gpu_src = resolve_input("patches/gpu-imm-complete.patch")
    moorea_r, moorea_src = resolve_input("patches/moorea-a71-subsys.patch")
    print(f"INFO resolved merged6 source={merged6_src} path={merged6_r}")
    print(f"INFO resolved checker source={checker_src} path={checker_r}")
    print(f"INFO resolved gpu-imm patch source={gpu_src} moorea patch source={moorea_src}")
    check("merged6 exists (base/validator comparison, worktree or git-HEAD)",
          merged6_r.is_file(), merged6_src)
    check("checker exists (worktree or git-HEAD)", checker_r.is_file(), checker_src)
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)"); return 1
    checker_sha_start = sha_of(checker_r)
    gpu_sha_start = sha_of(gpu_r)
    print(f"INFO validator scripts/check-acpi.py sha256={checker_sha_start}")
    print(f"INFO gpu-imm patch present={GPU_PATCH.is_file()} sha256={gpu_sha_start} (build-time verdict in MERGE7-REPORT.md)")
    for rel in ("patches/gpu-imm-complete.patch", "acpi/extra-audio.dsl", "acpi/extra-sensors.dsl",
                "acpi/extra-touchwin.dsl", "acpi/extra-sdslot.dsl", "patches/pwrbtn-complete.patch",
                "acpi/AUDIO-AUDIT.md", "acpi/SENSORS-AUDIT.md", "acpi/TOUCHWIN-AUDIT.md"):
        p = ROOT / rel
        print(f"INFO snapshot-file {rel} present_now={p.is_file()} sha={sha_of(p)[:12] if p.is_file() else 'MISSING'}")
    text = MERGED7.read_text()
    clean = blank_comments(text)
    check("SEC07150 PSUB once (inherited)", len(re.findall(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\)', clean)) == 1)
    check("MERGED7 header marker present", "MERGED7 CANDIDATE (phase-merge7" in text)

    registry, dups = scan_paths(text)
    check("duplicate paths = 0", not dups, "; ".join(dups[:5]) if dups else f"({len(registry)} objects)")
    seed = text[:text.rfind("\n    }\n}")] + f'\n    Scope ({B}_SB.TSC1) {{ Name (_HID, "SEEDDUP") }}\n    }}\n}}\n'
    _, seed_dups = scan_paths(seed)
    check("seed duplicate detected", any("_SB.TSC1._HID" in d for d in seed_dups), f"({seed_dups[:2]})")

    # ---- GPU-IMM (DK) ----
    for nm, uid in (("IMM0", "Zero"), ("IMM1", "One")):
        s = seg(clean, "Device", nm)
        check(f"{nm} Device once", dev_count(clean, nm) == 1)
        check(f"{nm} HID QCOM149B once", s.count('Name (_HID, "QCOM149B")') == 1)
        check(f"{nm} _UID {uid} + _SUB alias PSUB",
              f"Name (_UID, {uid})" in s and f"Alias ({B}_SB.PSUB, _SUB)" in s)
        check(f"{nm} header-only (no _CRS/_STA/_DEP/_HRV)",
              all(x not in s for x in ("Method (_CRS", "Method (_STA", "Name (_DEP", "Name (_HRV")))
    gpu = seg(clean, "Device", "GPU0")
    want_dep = ("Name(_DEP,Package(0x0A){" + ",".join(f"{B}_SB.{t}" for t in
                ("MMU0", "MMU1", "IMM0", "IMM1", "PEP0", "PMIC", "PILC", "RPEN", "TREE", "SCM0")) + "})")
    check("GPU0 _DEP final form = sister 10-target set once", compact(gpu).count(want_dep) == 1)
    check("GPU0 _DEP count exactly 1 (no dup)", gpu.count("Name (_DEP") == 1)
    for t in ("MMU0", "MMU1", "IMM0", "IMM1", "PEP0", "PMIC", "PILC", "RPEN", "TREE", "SCM0"):
        check(f"GPU0 dep target {t} Device once (resolves)", dev_count(clean, t) == 1)
    check("GPU0 AVS0 deliberately NOT added", dev_count(clean, "AVS0") == 0)
    check("GPU0IMM comment present", "GPUIMM: sister _DEP restored verbatim" in text)

    # ---- Audio (CT): ARPD only ----
    arpd = seg(clean, "Device", "ARPD")
    check("ARPD Device once", dev_count(clean, "ARPD") == 1)
    check("ARPD HID QCOM148A once", arpd.count('Name (_HID, "QCOM148A")') == 1)
    check("ARPD _DEP {ADSP,ARPC} once",
          compact(arpd).count(f"Name(_DEP,Package(0x02){{{B}_SB.ADSP,{B}_SB.ARPC}})") == 1)
    for t in ("ADSP", "ARPC"):
        check(f"ARPD dep target {t} Device once (resolves)", dev_count(clean, t) == 1)
    check("ARPD no _CRS/_STA", "Method (_CRS" not in arpd and "Method (_STA" not in arpd)
    check("audio negatives absent (BAM5/SPK1/CDI)", all(dev_count(clean, n) == 0 for n in ("BAM5", "SPK1", "CDI")))
    check("audio verbatim marker", "MERGED7: acpi/extra-audio.dsl verbatim" in text)
    frag_p = ROOT / "acpi/extra-audio.dsl"
    if frag_p.is_file():
        check("audio fragment text verbatim in merged7", frag_p.read_text().strip() in text)
    else:
        print("INFO extra-audio.dsl absent at harness time -> verbatim-text check skipped (see MERGE7-REPORT.md)")

    # ---- Sensors (DM): ZERO-SCOPE negative, SEN2 retained ----
    check("sensors: no SNS/SHUB/ALS/ACC/GYR/MAG device added",
          len(re.findall(r"\bDevice\s*\(\s*(SNS\w*|SHUB\w*|ALS\w*|ACC\w*|GYR\w*|MAG\w*)\s*\)", clean)) == 0)
    sen2 = seg(clean, "Device", "SEN2")
    check("SEN2 Device once (inherited from merged6, not re-added)", dev_count(clean, "SEN2") == 1)
    check("SEN2 HID QCOM149F + _CID QCOM146C + _DEP {IPC0,ADSP,ARPC}",
          'Name (_HID, "QCOM149F")' in sen2 and 'Name (_CID, "QCOM146C")' in sen2
          and compact(sen2).count(f"Name(_DEP,Package(0x03){{{B}_SB.IPC0,{B}_SB.ADSP,{B}_SB.ARPC}})") == 1)
    check("sensors fragment NOT transplanted (no MERGED7 sensors Scope marker)", "MERGED7: acpi/extra-sensors" not in text)

    # ---- Touchwin (CY): TSC1 ST only ----
    tsc = seg(clean, "Device", "TSC1")
    check("TSC1 Device once (single touch child)", dev_count(clean, "TSC1") == 1
          and len(re.findall(r"\bDevice\s*\(\s*TSC\w*\s*\)", clean)) == 1)
    check("TSC1 HID STFT556A once", tsc.count('Name (_HID, "STFT556A")') == 1)
    check("TSC1 _DEP {GIO0,I2C8,PEP0} once",
          compact(tsc).count(f"Name(_DEP,Package(0x03){{{B}_SB.GIO0,{B}_SB.I2C8,{B}_SB.PEP0}})") == 1)
    for t in ("GIO0", "I2C8", "PEP0"):
        check(f"TSC1 dep target {t} Device once (resolves)", dev_count(clean, t) == 1)
    check("TSC1 _CRS I2C 0x0049 on I2C8",
          "I2cSerialBusV2 (0x0049" in tsc and r'"\\_SB.I2C8"' in tsc)
    check("TSC1 _CRS descriptors present",
          all(x in tsc for x in ("I2cSerialBusV2", "GpioInt", "GpioIo", "0x0009", "0x0008")))
    for mth in ("_S1D", "_S2D", "_S3D"):
        check(f"TSC1 {mth} Return(0x03) once",
              len(re.findall(rf"Method \(\s*{mth}\b", tsc)) == 1 and tsc.count("Return (0x03)") == 3)
    check("TSC1 transplant marker + before IC10 (recipe anchor)",
          "MERGED7: acpi/extra-touchwin.dsl Device(TSC1) transplant" in text
          and clean.index("Device (TSC1)") < clean.index("Device (IC10)"))

    # ---- SDslot (DJ) + PWRBTN (DF) negatives ----
    check("SDslot NEGATIVE: no Device(SDC1)", dev_count(clean, "SDC1") == 0)
    sdc2 = seg(clean, "Device", "SDC2")
    check("SDC2 present once HID QCOM2466 (inherited slot)", dev_count(clean, "SDC2") == 1 and 'Name (_HID, "QCOM2466")' in sdc2)
    btns = seg(clean, "Device", "BTNS")
    check("PWRBTN no-op: BTNS Device once HID ACPI0011", dev_count(clean, "BTNS") == 1 and 'Name (_HID, "ACPI0011")' in btns)
    check("PWRBTN no-op: BTNS pins 0/2/1 in _CRS",
          all(x in btns for x in ("0x0000", "0x0002", "0x0001")) and "Name (_DSD" in btns)
    check("PWRBTN negatives absent (PNP0C0C/D/E HIDs)", all(f'"{h}"' not in clean for h in ("PNP0C0C", "PNP0C0D", "PNP0C0E")))

    # ---- inherited merged6 spot checks ----
    check("SSVC Device once (inherited)", dev_count(clean, "SSVC") == 1)
    check("AMSS _DEP full set inherited (spot)",
          compact(seg(clean, "Device", "AMSS")).count(
              f"Package(0x06){{{B}_SB.PEP0,{B}_SB.GLNK,{B}_SB.PILC,{B}_SB.RFS0,{B}_SB.RPEN,{B}_SB.SSDD}}") == 1)
    check("JPGE _DEP {CAMP,MMU0} inherited (spot)",
          compact(seg(clean, "Device", "JPGE")).count(f"Package(0x02){{{B}_SB.CAMP,{B}_SB.MMU0}}") == 1)
    check("no dup Device names (IMM0/IMM1/ARPD/TSC1/SEN2)",
          all(dev_count(clean, d) == 1 for d in ("IMM0", "IMM1", "ARPD", "TSC1", "SEN2")))

    TMP.mkdir(parents=True, exist_ok=True)
    try:
        aml_sizes = {}
        for tag, src in (("merged6", merged6_r), ("merged7", MERGED7)):
            w = TMP / f"{tag}.dsl"; shutil.copyfile(src, w)
            rc, out = run(["iasl", "-p", str(TMP / tag), str(w)])
            m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
            e, wn, rmk = (int(x) for x in m.groups()) if m else (-1, -1, -1)
            aml = TMP / f"{tag}.aml"
            aml_sizes[tag] = aml.stat().st_size if aml.is_file() else -1
            print(f"INFO iasl {tag} rc={rc} errors={e} warnings={wn} remarks={rmk} aml_bytes={aml_sizes[tag]}")
            if tag == "merged7":
                check("iasl merged7 0 errors", rc == 0 and e == 0)
                check("iasl merged7 0 warnings", wn == 0)
                check("merged7 aml produced", aml.is_file())
        print(f"INFO DSDT.aml size merged6={aml_sizes.get('merged6')} merged7={aml_sizes.get('merged7')} delta={(aml_sizes.get('merged7',0)-aml_sizes.get('merged6',1))}")
        def vcmd(src):
            c = [sys.executable, str(checker_r), str(src)]
            if checker_src != "worktree" or moorea_src != "worktree":
                git_extract("acpi/a71.dsl", TMP / "mirror/acpi/a71.dsl")
                if moorea_r.is_file(): c += ["--patch", str(moorea_r)]
                if all(pathlib.Path(p).is_file() for p in DTS_EXPLICIT):
                    for p in DTS_EXPLICIT: c += ["--dts", p]
                if all(pathlib.Path(p).is_file() for p in STOCK_EXPLICIT):
                    for p in STOCK_EXPLICIT: c += ["--stock-dts", p]
                print(f"INFO validator explicit-args mode checker_src={checker_src} moorea_src={moorea_src}")
            return c
        rc1, out1 = run(vcmd(merged6_r))
        rc2, out2 = run(vcmd(MERGED7))
        checker_sha_end = sha_of(checker_r)
        gpu_sha_end = sha_of(gpu_r)
        print(f"INFO checker sha256 at validator end={checker_sha_end} drift_during_harness={checker_sha_end != checker_sha_start}")
        print(f"INFO gpu-imm patch sha256 at validator end={gpu_sha_end} drift_during_harness={gpu_sha_end != gpu_sha_start}")
        check("checker sha stable during harness", checker_sha_end == checker_sha_start)
        check("gpu-imm patch sha stable during harness", gpu_sha_end == gpu_sha_start)
        s1, s2 = summary(out1), summary(out2)
        print(f"INFO validator merged6 exit={rc1} summary={s1}")
        print(f"INFO validator merged7 exit={rc2} summary={s2}")
        check("validator summaries captured", s1 is not None and s2 is not None)
        def fail_lines(out):
            # strip leading line-number-ish variance: compare full FAIL line text
            # (CAMP line contains no DSL line numbers; it is path-based)
            return [l for l in out.splitlines() if l.startswith("FAIL ")]
        f1, f2 = fail_lines(out1), fail_lines(out2)
        for l in f2: print(f"INFO validator merged7 {l}")
        if rc2 == 0 and s2 is not None and s2[1] == 0:
            mode = "CI-LANDED-STRICT"
            check("validator merged7 exit0", rc2 == 0, f"(exit={rc2})")
            check("validator merged7 fail=0", s2[1] == 0)
            check("validator merged6 exit0 (baseline)", rc1 == 0, f"(exit={rc1})")
        else:
            mode = "BASELINE-FAIL-IDENTICAL"
            print("INFO validator merged7 not exit0: checking FAIL set identical to merged6 baseline (pre-existing, external DTS/checker drift vs MERGE6-REPORT; see MERGE7-REPORT.md)")
            check("validator merged7 FAIL set == merged6 FAIL set (no new FAIL)", set(f2) == set(f1),
                  f"merged6_fails={len(f1)} merged7_fails={len(f2)} extra={sorted(set(f2)-set(f1))[:2]}")
            check("validator merged7 fail count == merged6 baseline fail count",
                  s2 is not None and s1 is not None and s2[1] == s1[1] and s2[1] > 0,
                  f"merged6={s1} merged7={s2}")
        si = re.search(r"^PASS iasl .*", out2, re.M)
        check("validator iasl PASS line on merged7", si is not None, si.group(0)[:80] if si else "")
        sd = re.search(r"^PASS duplicate .*", out2, re.M)
        check("validator duplicate PASS line on merged7", sd is not None, sd.group(0)[:80] if sd else "")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f"INFO mode={mode} checker_sha_start={checker_sha_start} gpu_patch_sha_start={gpu_sha_start}")
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({npass[0]} PASS / {len(fails)} FAIL)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
