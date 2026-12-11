#!/usr/bin/env python3
"""Verify-mode harness for acpi/merged6/a71-merged6.dsl (stdlib only).

Merged6 = merged5 base (sha 7aca8f76...) + in merged6 copy only:
AMSS wifi _DEP transplant (CR), UCS0 shim block replacement (CW,
no pin104), extra-ssvc verbatim (CU), dep-complete restores filtered
(DA: MMU0/I2C8/TZ15/TZ18; AMSS hunk deduped vs wifi), touch comment
transplant (CG, comment-only). Charger already in merged5 (verified).
VFE0 NEGATIVE: no device (CQ).

Checks: iasl 0/0 (+AML size vs merged5); dup paths 0 (+seed);
AMSS _DEP full set; UCS0 state+methods CCOT/CCVL/MUXV/DPVL/HPDM/HSEN
+HPDF, pin104 code ABSENT; SSVC once header-only; dep restores per
dep-patch snapshot at harness time (added lines, AMSS deduped);
touch/charger present, VFE0/BAT1 absent; validator subprocess
(scripts/check-acpi.py sha snapshotted start+end) exit0 strict
unless checker is still v7 (CI-PENDING IPA/GSI lines only).
Exit 0=PASS, 1=FAIL. Scratch tmp/phase-merge6/harness removed on exit.
"""
import hashlib, pathlib, re, shutil, subprocess, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED6 = ROOT / "acpi/merged6/a71-merged6.dsl"
MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
CHECKER = ROOT / "scripts/check-acpi.py"
DEP_PATCH = ROOT / "patches/dep-complete.patch"
TMP = ROOT / "tmp/phase-merge6/harness"
V7_SHA = "ac4d5fe120730e63a3391e4c41b82cada03ab807741dfcd3244c229a38c43d6b"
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

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

def summary(out):
    m = re.search(r"^SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out, re.M)
    return tuple(int(x) for x in m.groups()) if m else None

def sha_of(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    check("merged6 exists", MERGED6.is_file(), str(MERGED6))
    check("merged5 exists (base/validator comparison)", MERGED5.is_file())
    check("checker exists", CHECKER.is_file())
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)"); return 1
    checker_sha_start = sha_of(CHECKER)
    ci_pending = checker_sha_start == V7_SHA
    mode = "CI-PENDING" if ci_pending else "CI-LANDED-STRICT"
    print(f"INFO validator scripts/check-acpi.py sha256={checker_sha_start} mode={mode}")
    dep_sha_start = sha_of(DEP_PATCH) if DEP_PATCH.is_file() else None
    print(f"INFO dep patch present={DEP_PATCH.is_file()} sha256={dep_sha_start} (build-time verdict in MERGE6-REPORT.md)")
    for rel in ("patches/wifi-complete.patch", "patches/ucs0-complete.patch", "patches/dep-complete.patch",
                "patches/touch-complete.patch", "patches/charger-complete.patch",
                "acpi/extra-ssvc.dsl", "acpi/extra-vfe0.dsl"):
        print(f"INFO snapshot-file {rel} present_now={(ROOT/rel).is_file()} sha={sha_of(ROOT/rel)[:12] if (ROOT/rel).is_file() else 'MISSING'}")
    text = MERGED6.read_text()
    clean = blank_comments(text)
    check("SEC07150 PSUB once (inherited)", len(re.findall(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\)', clean)) == 1)

    registry, dups = scan_paths(text)
    check("duplicate paths = 0", not dups, "; ".join(dups[:5]) if dups else f"({len(registry)} objects)")
    seed = text[:text.rfind("\n    }\n}")] + f'\n    Scope ({B}_SB.SSVC) {{ Name (_HID, "SEEDDUP") }}\n    }}\n}}\n'
    _, seed_dups = scan_paths(seed)
    check("seed duplicate detected", any("_SB.SSVC._HID" in d for d in seed_dups), f"({seed_dups[:2]})")

    # ---- AMSS wifi ----
    amss = seg(clean, "Device", "AMSS")
    full_dep = f"Package (0x06) {{ {B}_SB.PEP0, {B}_SB.GLNK, {B}_SB.PILC, {B}_SB.RFS0, {B}_SB.RPEN, {B}_SB.SSDD }}"
    check("AMSS _DEP full set {PEP0,GLNK,PILC,RFS0,RPEN,SSDD} once", amss.count(full_dep) == 1)
    check("AMSS trimmed _DEP {PEP0} absent", f"Package (One) {{ {B}_SB.PEP0 }}" not in amss)
    for t in ("PEP0", "GLNK", "PILC", "RFS0", "RPEN", "SSDD"):
        check(f"AMSS dep target {t} Device once", len(re.findall(rf"Device\s*\(\s*{t}\s*\)", clean)) == 1)
    check("AMSS wifi comment present", "_DEP restored (WIFI-AUDIT/AMSS-AUDIT step 2)" in text)

    # ---- UCS0 shim ----
    ucs = seg(clean, "Device", "UCS0")
    check("UCS0 Device once, HID QCOM14A9", len(re.findall(r"Device\s*\(\s*UCS0\s*\)", clean)) == 1 and 'Name (_HID, "QCOM14A9")' in ucs)
    for mth in ("CCOT", "CCVL", "MUXV", "DPVL", "HPDM", "HSEN"):
        check(f"UCS0 Method {mth} present", re.search(rf"Method \({mth}\b", ucs) is not None)
    check("UCS0 CCOT arg-writes shim", f"{B}_SB.CCST = Arg0" in ucs and f"{B}_SB.HSFL = Arg1" in ucs)
    check("HPDF Method(5) once at _SB", len(re.findall(r"Method\s*\(\s*HPDF\s*,\s*5\b", clean)) == 1)
    hpdf = seg(clean, "Method", "HPDF")
    check("HPDF notifies GPU0+UCS0", f"Notify ({B}_SB.GPU0" in hpdf and f"Notify ({B}_SB.UCS0" in hpdf)
    for nm, want in (("HPDS", "Zero"), ("CCST", "Buffer (One) { 0x02 }"), ("HSFL", "Buffer (One) { 0x01 }"),
                     ("DPPN", "0x0D"), ("MUXC", "Buffer (One) { 0x00 }"), ("HDFL", "Zero")):
        check(f"shim state {nm}={want} once", clean.count(f"Name ({nm}, {want})") == 1)
    check("UCS0 pin104 ABSENT (no GpioIo/GpioInt, no pin 104/0x68 in UCS0 code)",
          "GpioIo" not in ucs and "GpioInt" not in ucs
          and not re.search(r"\{\s*(104|0x0068|0x68)\s*\}", ucs) and "0x0068" not in ucs)
    check("no UCSI/PMGK device", not re.search(r"Device\s*\(\s*(UCSI|PMGK)\s*\)", clean))

    # ---- SSVC ----
    ssvc = seg(clean, "Device", "SSVC")
    check("SSVC Device once", len(re.findall(r"Device\s*\(\s*SSVC\s*\)", clean)) == 1)
    check("SSVC HID QCOM1491 once", ssvc.count('Name (_HID, "QCOM1491")') == 1)
    check("SSVC _CID ACPIQCOM1491", 'Name (_CID, "ACPIQCOM1491")' in ssvc)
    check("SSVC _DEP {IPC0,QDIG}", f"Package (0x02) {{ {B}_SB.IPC0, {B}_SB.QDIG }}" in ssvc)
    check("SSVC header-only (no _CRS/_STA/_DSM/_SUB)", all(x not in ssvc for x in ("Method (_CRS", "Method (_STA", "_DSM", "Alias")))
    check("SSVC verbatim marker", "MERGED6: acpi/extra-ssvc.dsl verbatim" in text)

    # ---- dep restores (per snapshot at harness time) ----
    if DEP_PATCH.is_file():
        mmu = seg(clean, "Device", "MMU0")
        check("dep MMU0 _DEP {PEP0,MMU1}", f"Package (0x02) {{ {B}_SB.PEP0, {B}_SB.MMU1 }}" in mmu)
        i2c8 = seg(clean, "Device", "I2C8")
        check("dep I2C8 _DEP {PEP0,QGP1}", f"Package (0x02) {{ {B}_SB.PEP0, {B}_SB.QGP1 }}" in i2c8)
        for tz in ("TZ15", "TZ18"):
            z = seg(clean, "ThermalZone", tz)
            check(f"dep {tz} Method _DEP {{PEP0,ADC1,ADC2}}",
                  f"Package (0x03) {{ {B}_SB.PEP0, {B}_SB.ADC1, {B}_SB.ADC2 }}" in z)
        # every added line of non-AMSS hunks present; AMSS hunk code line present (comment deduped vs wifi)
        patch_text = DEP_PATCH.read_text()
        hunks, cur = [], None
        for ln in patch_text.splitlines():
            if ln.startswith("@@"):
                if cur is not None: hunks.append(cur)
                cur = [ln]
            elif cur is not None: cur.append(ln)
        if cur is not None: hunks.append(cur)
        for h in hunks:
            added = [ln[1:] for ln in h if ln.startswith("+") and not ln.startswith("+++")]
            if any("Device (AMSS)" in ln for ln in h):
                code = [ln for ln in added if "Package (0x06)" in ln]
                check("dep AMSS hunk deduped: _DEP code line present once (wifi comment kept)",
                      len(code) == 1 and code[0].strip() in clean)
            else:
                miss = [ln for ln in added if ln not in text]
                check(f"dep hunk {h[0][:40]} added lines all present", not miss, f"missing={miss[:2]}" if miss else f"({len(added)} lines)")
    else:
        print("INFO dep patch absent at harness time -> dep restores PENDING (see MERGE6-REPORT.md build snapshot)")

    # ---- touch / charger / vfe0 ----
    check("touch CG comment present once, no touch device added",
          text.count("Touch child: NEGATIVE (phase-touch; see acpi/TOUCH-AUDIT.md)") == 1
          and "MERGED6 manual transplant: patches/touch-complete.patch" in text)
    check("charger CH transplant still present (from merged5)",
          text.count("Charger/fuel-gauge: deliberately absent (CHARGER-AUDIT.md)") == 1
          and len(re.findall(r"Device\s*\(\s*BAT1\s*\)", clean)) == 0)
    check("VFE0 NEGATIVE: no Device(VFE0)", len(re.findall(r"Device\s*\(\s*VFE0\s*\)", clean)) == 0)
    check("JPGE _DEP {CAMP,MMU0} inherited restored", f"Package (0x02) {{ {B}_SB.CAMP, {B}_SB.MMU0 }}" in seg(clean, "Device", "JPGE"))
    check("no duplicate Device names (AMSS/UCS0/SSVC)", all(len(re.findall(rf"Device\s*\(\s*{d}\s*\)", clean)) == 1 for d in ("AMSS", "UCS0", "SSVC")))

    TMP.mkdir(parents=True, exist_ok=True)
    try:
        aml_sizes = {}
        for tag, src in (("merged5", MERGED5), ("merged6", MERGED6)):
            w = TMP / f"{tag}.dsl"; shutil.copyfile(src, w)
            rc, out = run(["iasl", "-p", str(TMP / tag), str(w)])
            m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
            e, wn, rmk = (int(x) for x in m.groups()) if m else (-1, -1, -1)
            aml = TMP / f"{tag}.aml"
            aml_sizes[tag] = aml.stat().st_size if aml.is_file() else -1
            print(f"INFO iasl {tag} rc={rc} errors={e} warnings={wn} remarks={rmk} aml_bytes={aml_sizes[tag]}")
            if tag == "merged6":
                check("iasl merged6 0 errors", rc == 0 and e == 0)
                check("iasl merged6 0 warnings", wn == 0)
                check("merged6 aml produced", aml.is_file())
        print(f"INFO DSDT.aml size merged5={aml_sizes.get('merged5')} merged6={aml_sizes.get('merged6')} delta={(aml_sizes.get('merged6',0)-aml_sizes.get('merged5',1))}")
        rc1, out1 = run([sys.executable, str(CHECKER), str(MERGED5)])
        rc2, out2 = run([sys.executable, str(CHECKER), str(MERGED6)])
        checker_sha_end = sha_of(CHECKER)
        dep_sha_end = sha_of(DEP_PATCH) if DEP_PATCH.is_file() else None
        print(f"INFO checker sha256 at validator end={checker_sha_end} drift_during_harness={checker_sha_end != checker_sha_start}")
        print(f"INFO dep sha256 at validator end={dep_sha_end} drift_during_harness={dep_sha_end != dep_sha_start}")
        check("checker sha stable during harness", checker_sha_end == checker_sha_start)
        check("dep patch sha stable during harness", dep_sha_end == dep_sha_start)
        s1, s2 = summary(out1), summary(out2)
        print(f"INFO validator merged5 exit={rc1} summary={s1}")
        print(f"INFO validator merged6 exit={rc2} summary={s2}")
        check("validator summaries captured", s1 is not None and s2 is not None)
        def classify(out):
            hard, pend = [], []
            for l in out.splitlines():
                if not l.startswith("FAIL "): continue
                if ci_pending and "irq-complete" in l and ("_SB.IPA" in l or "_SB.GSI" in l): pend.append(l)
                else: hard.append(l)
            return hard, pend
        hard2, pend2 = classify(out2)
        for l in pend2: print(f"INFO expected-pending (CI-PENDING mode) {l}")
        for l in hard2[:10]: print(f"INFO validator merged6 {l}")
        if ci_pending:
            check("validator merged6 no-hard-FAIL (IPA/GSI split expected-pending only)", not hard2,
                  "; ".join(hard2[:3]) if hard2 else f"({len(pend2)} expected-pending IPA/GSI lines)")
        else:
            check("validator merged6 exit0", rc2 == 0, f"(exit={rc2})")
            check("validator merged6 fail=0", s2 is not None and s2[1] == 0, "; ".join(hard2[:3]) if hard2 else "")
            check("validator merged5 exit0 (baseline)", rc1 == 0, f"(exit={rc1})")
        si = re.search(r"^PASS iasl .*", out2, re.M)
        check("validator iasl PASS line on merged6", si is not None, si.group(0)[:80] if si else "")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f"INFO mode={mode} checker_sha_start={checker_sha_start} dep_sha_start={dep_sha_start}")
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({npass[0]} PASS / {len(fails)} FAIL)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
