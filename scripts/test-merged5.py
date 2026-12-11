#!/usr/bin/env python3
"""Verify-mode harness for acpi/merged5/a71-merged5.dsl (stdlib only).

Merged5 = merged4 base (sha e044df83...) + fragments inserted before
\\_SB close, in order (each only if present at build snapshot, see
MERGE5-REPORT.md): extra-camp verbatim (CAMP; CK lane), extra-vfe
verbatim (JPGE only; BW lane), extra-dbus verbatim (DBUS/DPLB/MPTM/
QCDB/QDCI/QDIG/MPCS; BZ lane). Manual edits in merged5 copy ONLY,
if CAMP included: JPGE _DEP {MMU0} -> {CAMP,MMU0}, MPCS gains
_DEP {CAMP}. (First-build CAMP fragment had a 3-element PERF under
Package 0x01, iasl 6062; CK revised the fragment itself before the
final rebuild, so the final copy needs no package-length fix --
see MERGE5-REPORT.md.) Touch (CG) / charger
(CH) patches: transplanted only if present at build, else PENDING
(header lines + report carry the build-snapshot verdict).

Checks: iasl 0/0; duplicates=0 (+seed); presence/HID/window/_DEP
checklist for JPGE/DBUS/DPLB/MPTM/QCDB/QDCI/QDIG/MPCS + CAMP when
its merged5 marker is present (JPGE _DEP full form iff CAMP in);
inherited merged4 spot checks (PSUB, BTNS pins, SDC2 _CID, _LPIx8);
SSVC/QDIG forward-dep statement; validator (scripts/check-acpi.py)
subprocess on merged4 vs merged5.

Validator mode is decided AT HARNESS TIME from the checker sha256
snapshotted here (printed): if sha == v7 ac4d5fe1... (pre-CI), mode
CI-PENDING -- FAIL lines that are exactly the IPA/GSI irq-complete
split lines are marked expected-pending (INFO, not harness FAIL),
every other FAIL line fails honestly. If sha != v7 (CI v8+ landed),
mode CI-LANDED-STRICT -- merged5 exit0/fail=0 required, any FAIL
line fails honestly. Exit 0=PASS, 1=FAIL.
Scratch tmp/phase-merge5/harness removed on exit.
"""
import hashlib, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
MERGED4 = ROOT / "acpi/merged4/a71-merged4.dsl"
CHECKER = ROOT / "scripts/check-acpi.py"
TMP = ROOT / "tmp/phase-merge5/harness"
V7_SHA = "ac4d5fe120730e63a3391e4c41b82cada03ab807741dfcd3244c229a38c43d6b"
B = chr(92)
fails = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok: fails.append(name)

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
    check("merged5 exists", MERGED5.is_file(), str(MERGED5))
    check("merged4 exists (base/validator comparison)", MERGED4.is_file())
    check("checker exists", CHECKER.is_file())
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)"); return 1
    checker_sha_start = sha_of(CHECKER)
    checker_text = CHECKER.read_text(errors="ignore")
    ci_pending = checker_sha_start == V7_SHA
    mode = "CI-PENDING" if ci_pending else "CI-LANDED-STRICT"
    print(f"INFO validator scripts/check-acpi.py sha256={checker_sha_start} mode={mode}")
    print(f"INFO checker v7 sha match={ci_pending} v8-split-aware-marker={'split-aware' in checker_text}")
    for rel in ("acpi/extra-vfe.dsl", "acpi/extra-dbus.dsl", "acpi/extra-camp.dsl",
                "patches/touch-complete.patch", "patches/charger-complete.patch"):
        print(f"INFO snapshot-file {rel} present_now={(ROOT/rel).is_file()} (build-time verdict in MERGE5-REPORT.md)")
    text = MERGED5.read_text()
    clean = blank_comments(text)
    check("SEC07150 PSUB once (inherited)", len(re.findall(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\)', clean)) == 1)

    registry, dups = scan_paths(text)
    check("duplicate paths = 0", not dups, "; ".join(dups[:5]) if dups else f"({len(registry)} objects)")
    seed = text[:text.rfind("\n    }\n}")] + f'\n    Scope ({B}_SB.JPGE) {{ Name (_HID, "SEEDDUP") }}\n    }}\n}}\n'
    _, seed_dups = scan_paths(seed)
    check("seed duplicate detected", any("_SB.JPGE._HID" in d for d in seed_dups), f"({seed_dups[:2]})")

    camp_marker = "MERGED5: acpi/extra-camp.dsl" in text
    vfe_marker = "MERGED5: acpi/extra-vfe.dsl" in text
    dbus_marker = "MERGED5: acpi/extra-dbus.dsl" in text
    check("vfe marker present", vfe_marker)
    check("dbus marker present", dbus_marker)
    print(f"INFO camp marker={camp_marker} (build-snapshot verdict governs; checklist below follows marker)")
    idxs = [text.find(m) for m in ("MERGED5: acpi/extra-camp.dsl", "MERGED5: acpi/extra-vfe.dsl", "MERGED5: acpi/extra-dbus.dsl")]
    if camp_marker:
        check("insertion order camp<vfe<dbus", 0 <= idxs[0] < idxs[1] < idxs[2], str(idxs))
    else:
        check("insertion order vfe<dbus", 0 <= idxs[1] < idxs[2], str(idxs))

    new_devs = ["JPGE", "DBUS", "DPLB", "MPTM", "QCDB", "QDCI", "QDIG", "MPCS"] + (["CAMP"] if camp_marker else [])
    for dv in new_devs:
        check(f"Device {dv} once", len(re.findall(rf"Device\s*\(\s*{dv}\s*\)", clean)) == 1)
    for group, paths in (("vfe", ["_SB.JPGE"]),
                         ("dbus", ["_SB.DBUS", "_SB.DPLB", "_SB.MPTM", "_SB.QCDB", "_SB.QDCI", "_SB.QDIG", "_SB.MPCS"]),
                         ("camp", ["_SB.CAMP"] if camp_marker else [])):
        missing = [p for p in paths if p not in registry]
        check(f"fragment {group} paths present", not missing, f"missing={missing}" if missing else f"({len(paths)} paths)")

    def hid(name, want):
        s = seg(clean, "Device", name)
        return s.count(f'Name (_HID, "{want}")') == 1, s
    for dv, want in (("JPGE", "QCOM1436"), ("DBUS", "QCOM14CF"), ("DPLB", "QCOM1477"),
                     ("MPTM", "QCOM14AF"), ("QCDB", "QCOM1461"), ("QDCI", "QCOM1413"),
                     ("QDIG", "QCOM1414"), ("MPCS", "QCOM14A4")) + ((("CAMP", "QCOM1435"),) if camp_marker else ()):
        ok, _ = hid(dv, want)
        check(f"{dv} HID {want} once", ok)

    jpge = seg(clean, "Device", "JPGE")
    check("JPGE UID 0x17 + windows + IRQs 1FA/1FB",
          "Name (_UID, 0x17)" in jpge and "0x0AC4E000" in jpge and "0x0AC52000" in jpge
          and "0x000001FA" in jpge and "0x000001FB" in jpge)
    check("JPGE PERF present", "Method (PERF" in jpge)
    if camp_marker:
        check("JPGE _DEP full {CAMP,MMU0} (camp restored)",
              f"Package (0x02) {{ {B}_SB.CAMP, {B}_SB.MMU0 }}" in jpge)
        check("JPGE _DEP trimmed {MMU0} absent", f"Package (0x01) {{ {B}_SB.MMU0 }}" not in jpge)
    else:
        check("JPGE _DEP trimmed {MMU0} (camp absent at build)",
              f"Package (0x01) {{ {B}_SB.MMU0 }}" in jpge)
    dbus = seg(clean, "Device", "DBUS")
    check("DBUS CHLD child + _STA 0x0B, no _CRS",
          "DBUS" + B + B + "QCOM14D0" in dbus and "Return (0x0B)" in dbus and "Method (_CRS" not in dbus)
    check("DPLB header-only", "Method (_CRS" not in seg(clean, "Device", "DPLB") and "_DEP" not in seg(clean, "Device", "DPLB"))
    check("QCDB header-only", "Method (_CRS" not in seg(clean, "Device", "QCDB") and "_DEP" not in seg(clean, "Device", "QCDB"))
    mptm = seg(clean, "Device", "MPTM")
    check("MPTM _DEP {AMSS}", f"{{ {B}_SB.AMSS }}" in mptm)
    qdci = seg(clean, "Device", "QDCI")
    check("QDCI _DEP {GLNK}", f"{{ {B}_SB.GLNK }}" in qdci)
    qdig = seg(clean, "Device", "QDIG")
    check("QDIG _DEP {GLNK} (SSVC dep-target)", f"{{ {B}_SB.GLNK }}" in qdig)
    mpcs = seg(clean, "Device", "MPCS")
    check("MPCS UID 0x18 + 4 windows + IRQs",
          "Name (_UID, 0x18)" in mpcs and all(w in mpcs for w in ("0x0ACE0000", "0x0ACE2000", "0x0ACE4000", "0x0ACE6000"))
          and all(q in mpcs for q in ("0x000001FD", "0x000001FE", "0x000001FF", "0x0000027F")))
    if camp_marker:
        check("MPCS _DEP {CAMP} restored", f"Package (0x01) {{ {B}_SB.CAMP }}" in mpcs)
    else:
        check("MPCS no _DEP (camp absent at build)", "_DEP" not in mpcs)
    if camp_marker:
        camp = seg(clean, "Device", "CAMP")
        check("CAMP UID 0x1B + _STA 0x0F + _DEP {PEP0,PMIC}",
              "Name (_UID, 0x1B)" in camp and "Return (0x0F)" in camp
              and f"Package (0x02) {{ {B}_SB.PEP0, {B}_SB.PMIC }}" in camp)
        check("CAMP windows + IRQs 1EC/1ED/1EB",
              all(w in camp for w in ("0x0AC40000", "0x0AC42000", "0x0AC4A000", "0x0AC4B000"))
              and all(q in camp for q in ("0x000001EC", "0x000001ED", "0x000001EB")))
        check("CAMP PCFG verbatim Package (0x01), no package-length manual fix in copy",
              "Method (PCFG" in camp and "Package (0x01)" in camp and "MERGED5 manual fix" not in text)
        check("CAMP PERF present", "Method (PERF" in camp)
        check("CAMP _SUB Alias PSUB", f"Alias ({B}_SB.PSUB, _SUB)" in camp)
    # SSVC forward statement: SSVC device itself is another lane's decision
    ssvc = seg(clean, "Device", "SSVC")
    ipc0_once = len(re.findall(r"Device\s*\(\s*IPC0\s*\)", clean)) == 1
    if ssvc:
        check("SSVC present: sister _DEP {IPC0,QDIG} resolves in merged5",
              f"{B}_SB.IPC0" in ssvc and f"{B}_SB.QDIG" in ssvc and ipc0_once)
    else:
        print("INFO SSVC Device absent in merged5 (its own lane); QDIG present once + IPC0 present once -> sister SSVC _DEP {IPC0,QDIG} forward-satisfiable, no dangling _DEP in merged5")
        check("QDIG+IPC0 present (SSVC forward dep-targets)", ipc0_once and len(re.findall(r"Device\s*\(\s*QDIG\s*\)", clean)) == 1)

    # inherited merged4 spot checks (additions-only over merged4)
    btns = seg(clean, "Device", "BTNS")
    pins = re.findall(r"\{\s*(0x0000|0x0002|0x0001)\s*\}", btns)
    check("BTNS pins [0,2,1] inherited", pins == ["0x0000", "0x0002", "0x0001"], str(pins))
    check("SDC2 _CID PNP0D40 once (inherited)", clean.count('Name (_CID, "PNP0D40")') == 1)
    n_lpi = sum(1 for q in registry if q.endswith("._LPI"))
    check("CPU _LPI x8 (inherited)", n_lpi == 8, f"({n_lpi})")
    check("ARPC once (inherited dedup)", clean.count("Device (ARPC)") == 1)

    # touch/charger: build-snapshot verdict in report; harness asserts merged5 content only
    for lane, patch_rel in (("touch CG", "patches/touch-complete.patch"), ("charger CH", "patches/charger-complete.patch")):
        print(f"INFO {lane} patch present_now={(ROOT/patch_rel).is_file()} merged5-transplant-marker={'MERGED5 manual transplant: '+patch_rel.split('/')[-1] in text} (verdict in MERGE5-REPORT.md)")
    if "MERGED5 manual transplant: patches/charger-complete.patch" in text:
        check("charger CH comment-only transplant present (no device added)",
              text.count("Charger/fuel-gauge: deliberately absent (CHARGER-AUDIT.md)") == 1
              and len(re.findall(r"Device\s*\(\s*BAT1\s*\)", clean)) == 0)
    else:
        print("INFO charger transplant marker absent (pending at build; verdict in MERGE5-REPORT.md)")

    TMP.mkdir(parents=True, exist_ok=True)
    work = TMP / "a71-merged5.dsl"
    shutil.copyfile(MERGED5, work)
    try:
        rc_i, out_i = run(["iasl", "-p", str(TMP / "DSDT"), str(work)])
        m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out_i)
        e, w, rmk = (int(x) for x in m.groups()) if m else (-1, -1, -1)
        print(f"INFO iasl rc={rc_i} errors={e} warnings={w} remarks={rmk}")
        check("iasl 0 errors", rc_i == 0 and e == 0)
        check("iasl 0 warnings", w == 0)
        check("aml produced", (TMP / "DSDT.aml").is_file())
        rc1, out1 = run([sys.executable, str(CHECKER), str(MERGED4)])
        rc2, out2 = run([sys.executable, str(CHECKER), str(MERGED5)])
        checker_sha_end = sha_of(CHECKER)
        print(f"INFO checker sha256 at validator end={checker_sha_end} drift_during_harness={checker_sha_end != checker_sha_start}")
        s1, s2 = summary(out1), summary(out2)
        print(f"INFO validator merged4 exit={rc1} summary={s1}")
        print(f"INFO validator merged5 exit={rc2} summary={s2}")
        check("validator summaries captured", s1 is not None and s2 is not None)
        def classify(out):
            hard, pending = [], []
            for l in out.splitlines():
                if not l.startswith("FAIL "): continue
                if ci_pending and "irq-complete" in l and ("_SB.IPA" in l or "_SB.GSI" in l):
                    pending.append(l)
                else:
                    hard.append(l)
            return hard, pending
        hard4, pend4 = classify(out1)
        hard2, pend2 = classify(out2)
        for l in pend2: print(f"INFO expected-pending (CI-PENDING mode) {l}")
        for l in hard2[:10]: print(f"INFO validator merged5 {l}")
        if ci_pending:
            check("validator merged5 no-hard-FAIL (IPA/GSI split expected-pending only)", not hard2,
                  "; ".join(hard2[:3]) if hard2 else f"({len(pend2)} expected-pending IPA/GSI lines)")
            check("validator merged4 no-hard-FAIL (same pending lines only)", not hard4,
                  "; ".join(hard4[:3]) if hard4 else f"({len(pend4)} expected-pending IPA/GSI lines)")
        else:
            check("validator merged5 exit0", rc2 == 0, f"(exit={rc2})")
            check("validator merged5 fail=0", s2 is not None and s2[1] == 0,
                  "; ".join(hard2[:3]) if hard2 else "")
            check("validator merged4 exit0 (CI-landed baseline)", rc1 == 0, f"(exit={rc1})")
        si = re.search(r"^PASS iasl .*", out2, re.M)
        check("validator iasl PASS line on merged5", si is not None, si.group(0)[:80] if si else "")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f"INFO mode={mode} checker_sha_start={checker_sha_start}")
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
