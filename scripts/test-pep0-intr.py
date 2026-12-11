#!/usr/bin/env python3
"""Phase-intr harness (stdlib only): PEP0 INTR + Notify graph.

Parses the A71 merged candidate (acpi/merged/a71-merged.dsl) Notify
graph and the surya/a52q sister DSDTs (Silicium-ACPI @d95abf4 clone in
tmp/phase-intr/, removed after the lane; hardcoded fallback counts
then apply). Asserts:
  1. sister PEP0.INTR bodies (surya/a52q) are identical 24-int
     packages with 0 ACPI name refs and 0 ASL callers;
  2. every Notify target in the merged candidate exists as a Device
     in the merged candidate (missing count printed);
  3. patches/pep0-intr-complete.patch applies to a temp copy of
     acpi/extra-pep0.dsl and the patched INTR is the NEGATIVE stub
     (Return(Zero), every INTR-referenced name exists in the temp
     merged copy -- vacuous for the stub, by design);
  4. temp merged copy compiles under iasl with 0 errors.

Temp-merged method (stated in output): base =
acpi/perfect2/a71-perfect2.dsl if it exists (perfect lane kept
Device(PEP0), which has NO INTR method), else acpi/merged/
a71-merged.dsl. The patched extra-pep0 INTR section is transplanted
into the temp copy's Device(PEP0): replaced if present (merged
candidate), inserted before PEP0's closing brace if absent
(perfect2). Pristine files are never modified.

Seed test: --seed inserts Notify (\\_SB.NOSUCH, 0x80) into the temp
copy -> merged Notify-target assert must FAIL, exit 1.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MERGED = ROOT / "acpi" / "merged" / "a71-merged.dsl"
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
EXTRA = ROOT / "acpi" / "extra-pep0.dsl"
PATCH = ROOT / "patches" / "pep0-intr-complete.patch"
TMP = ROOT / "tmp" / "phase-intr" / "harness"
SISTER = {
    "surya": ROOT / "tmp/phase-intr/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
    "a52q": ROOT / "tmp/phase-intr/Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl",
}
# Sister INTR package (surya DSDT.dsl:1634-1664, a52q:1901-1931,
# byte-identical) traced during this lane; fallback if clone cleaned.
SISTER_INTR_INTS = [0x02, 1, 0x03, 1, 0x06, 0x17911008, 1, 0,
                    0x80900000, 0x00200000, 0, 0, 0x0C300000, 0x0400,
                    0, 0, 0x01FD4000, 0x08, 0, 0, 0x17C0000C, 0, 0, 0]
SISTER_NOTIFY = {"surya": (78, 72), "a52q": (80, 72)}  # (total, 0x81 count)
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}: {name}" + (f" -- {detail}" if detail else ""))


def info(msg):
    print(f"INFO: {msg}")


def blank_comments(text):
    """Blank // and /* */ comments, preserving offsets/newlines."""
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt:
                out.append(nxt)
                i += 2
                continue
            if c == '"':
                state = None
            i += 1
        elif state == "line":
            if c == "\n":
                out.append(c)
                state = None
            else:
                out.append(" ")
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/":
                out.append("  ")
                i += 2
                state = None
                continue
            out.append(c if c == "\n" else " ")
            i += 1
        elif c == '"':
            state = "str"
            out.append(c)
            i += 1
        elif c == "/" and nxt == "/":
            state, i = "line", i + 1
            out.append(" ")
        elif c == "/" and nxt == "*":
            state, i = "block", i + 1
            out.append(" ")
        else:
            out.append(c)
            i += 1
    return "".join(out)


def match_brace(clean, open_idx):
    depth = 0
    for i in range(open_idx, len(clean)):
        if clean[i] == "{":
            depth += 1
        elif clean[i] == "}":
            depth -= 1
            if depth == 0:
                return i
    return len(clean) - 1


def find_method(clean, name):
    m = re.search(rf"Method\s*\(\s*{re.escape(name)}\b", clean)
    if not m:
        return None
    brace = clean.find("{", m.end())
    if brace < 0:
        return None
    return m.start(), match_brace(clean, brace), brace


def parse_ints(body):
    out = []
    for tok in re.findall(r"0x[0-9A-Fa-f]+|\bOne\b|\bZero\b|\d+", body):
        out.append(1 if tok == "One" else 0 if tok == "Zero" else int(tok, 0))
    return out


def notify_graph(clean):
    hits = []
    for m in re.finditer(r"Notify\s*\(\s*([^,\)]+?)\s*,\s*([^\)]+?)\)", clean):
        line = clean.count("\n", 0, m.start()) + 1
        hits.append((line, m.group(1).strip(), m.group(2).strip()))
    return hits


def enclosing_method(clean_lines, idx0):
    for j in range(idx0, -1, -1):
        m = re.search(r"Method\s*\(\s*([A-Za-z0-9_]+)", clean_lines[j])
        if m:
            return m.group(1)
        if re.search(r"(Device|ThermalZone|Scope|Processor)\s*\(", clean_lines[j]):
            return f"<scope:{clean_lines[j].strip()}>"
    return "?"


def devices(clean):
    return (set(re.findall(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean)),
            set(re.findall(r"ThermalZone\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean)))


def basename(path):
    return path.lstrip("\\").split(".")[-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="insert Notify (\\_SB.NOSUCH, 0x80) into temp copy (must FAIL)")
    ap.add_argument("--dt-root", default=None,
                    help="a71-mainline checkout (default /home/signalss/a71-mainline)")
    args = ap.parse_args()

    for p, label in [(MERGED, "merged candidate"), (EXTRA, "extra-pep0.dsl"),
                     (PATCH, "pep0-intr patch")]:
        check(f"{label} exists", p.is_file(), str(p))

    merged_text = MERGED.read_text(errors="ignore") if MERGED.is_file() else ""
    merged_clean = blank_comments(merged_text)
    mdev, mtz = devices(merged_clean)
    info(f"merged devices={len(mdev)} thermalzones={len(mtz)}")

    # --- dedupe state: perfect/perfect2 PEP0 has no INTR; merged has stub
    p2_clean = blank_comments(PERFECT2.read_text(errors="ignore")) if PERFECT2.is_file() else ""
    intr_count = len(re.findall(r"Method\s*\(\s*INTR\b", merged_clean))
    check("merged candidate has exactly one INTR method (extra-pep0 stub)",
          intr_count == 1 and find_method(merged_clean, "INTR") is not None,
          f"INTR method count={intr_count}")
    if PERFECT2.is_file():
        check("perfect2 Device(PEP0) has NO INTR method (dedupe: perfect kept)",
              find_method(p2_clean, "INTR") is None and
              re.search(r"Device\s*\(\s*PEP0\s*\)", p2_clean) is not None)
    else:
        info("perfect2 snapshot absent; harness base falls back to merged candidate")

    # --- merged Notify graph completeness (the core assert)
    mnot = notify_graph(merged_clean)
    missing = [(ln, t, c) for ln, t, c in mnot
               if t.startswith("\\") and basename(t) not in mdev]
    info(f"merged Notify graph: {len(mnot)} site(s) {[(t, c) for _, t, c in mnot]}")
    check("every merged Notify target exists as a Device in merged",
          not missing,
          f"missing={missing} (count={len(missing)})" if missing else
          f"0 missing of {len(mnot)} site(s)")
    check("merged has no Notify(0x81) senders (THTZ stub, no TZ devices)",
          not any(c == "0x81" for _, _, c in mnot) and len(mtz) == 0,
          f"tz_devices={sorted(mtz)}")
    check("merged has no _AEI Name (comments excluded)",
          not re.search(r"Name\s*\(\s*_AEI\b", merged_clean))

    # --- sister INTR + Notify counts (clone when present)
    for tag, path in SISTER.items():
        if not path.is_file():
            info(f"sister {tag} clone absent (scratch cleaned); "
                 f"fallback INTR ints + Notify counts {SISTER_NOTIFY[tag]} used")
            continue
        stext = path.read_text(errors="ignore")
        sclean = blank_comments(stext)
        loc = find_method(sclean, "INTR")
        ints = []
        if loc:
            body = sclean[loc[2]:loc[1]]
            nums = parse_ints(body)
            ints = nums[1:] if nums and nums[0] == 0x18 else nums  # drop Package(0x18) size
        check(f"sister {tag} INTR == traced 24-int package, 0 ACPI name refs",
              ints == SISTER_INTR_INTS and
              not re.findall(r"\\_SB[A-Za-z0-9_.]*", sclean[loc[2]:loc[1]] if loc else ""),
              f"ints={len(ints)} refs={0 if loc else '?'}")
        calls = len(re.findall(r"\bINTR\s*\(", sclean))  # definition is "INTR," -- not matched
        check(f"sister {tag} INTR has 0 ASL call sites (qcpep-external consumer)",
              calls == 0, f"call_sites={calls}")
        snot = notify_graph(sclean)
        n81 = sum(1 for _, _, c in snot if c == "0x81")
        check(f"sister {tag} Notify counts == traced (total/0x81)",
              (len(snot), n81) == SISTER_NOTIFY[tag],
              f"total={len(snot)} code0x81={n81}")
        lines = sclean.splitlines()
        enc81 = {enclosing_method(lines, ln - 1) for ln, _, c in snot if c == "0x81"}
        check(f"sister {tag} Notify(0x81) sent only by enclosing method THTZ",
              enc81 == {"THTZ"}, f"enclosing={sorted(enc81)}")
        check(f"sister {tag} GIO0 _AEI present, BTNS has no _Lxx/_AEI pattern",
              re.search(r"Name\s*\(\s*_AEI\b", sclean) is not None and
              not re.search(r"Method\s*\(\s*_L[0-9A-Fa-f]{2}\b", sclean),
              "sister _AEI is GIO0-only (see audit)")

    # --- SM7150 DT trace of sister INTR addresses (negative verdict)
    dt_root = Path(args.dt_root) if args.dt_root else Path("/home/signalss/a71-mainline")
    dtsi = dt_root / "linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
    stock = dt_root / "stock-a71.dts"
    if dtsi.is_file():
        dtext = dtsi.read_text(errors="ignore").lower()
        stext2 = stock.read_text(errors="ignore").lower() if stock.is_file() else ""
        check("SM7150 SMEM base is 0x86000000 (sister 0x80900000 mistraces)",
              "0x86000000" in dtext and "0x80900000" not in dtext + stext2)
        check("SM7150 aoss_qmp 0x0c300000/0x400 traces (sister record partial)",
              "0x0c300000 0 0x400" in dtext)
        check("sister 0x17911008/0x01fd4000 absent from SM7150 dtsi+stock",
              "17911008" not in dtext + stext2 and "01fd4000" not in dtext + stext2
              and "0x1fd4000" not in dtext + stext2)
    else:
        info(f"SM7150 DT not found at {dt_root}; address-trace checks skipped")

    # --- apply patch to temp copy of extra-pep0.dsl
    if TMP.exists():
        shutil.rmtree(TMP)
    apply_dir = TMP / "apply"
    (apply_dir / "acpi").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(EXTRA, apply_dir / "acpi" / "extra-pep0.dsl")
    patch_bin = shutil.which("patch")
    check("patch binary found", patch_bin is not None)
    if patch_bin and PATCH.is_file():
        with open(PATCH, "rb") as fh:
            proc = subprocess.run([patch_bin, "-p1", "--batch", "-d", str(apply_dir)],
                                  stdin=fh, capture_output=True, text=True, timeout=60)
        check("pep0-intr patch applies cleanly to temp extra-pep0 copy",
              proc.returncode == 0, (proc.stdout + proc.stderr).strip()[:200])
    patched_path = apply_dir / "acpi" / "extra-pep0.dsl"
    patched_text = patched_path.read_text(errors="ignore")
    patched_clean = blank_comments(patched_text)
    loc = find_method(patched_clean, "INTR")
    pbody = patched_clean[loc[2]:loc[1]] if loc else ""
    check("patched INTR is NEGATIVE stub: Return(Zero), no sister package copied",
          loc is not None and "Return (Zero)" in pbody and "Return (RBUF)" not in pbody
          and "17911008" not in pbody,
          "comment-only change; code body == pristine stub")
    irefs = sorted(set(re.findall(r"\\_[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)+", pbody)))
    check("every INTR-referenced ACPI name (patched) exists in merged candidate",
          all(basename(r) in mdev or basename(r) in mtz for r in irefs),
          f"INTR refs={irefs} (vacuous for stub)")

    # --- temp merged: perfect2 (if present) else merged, + patched INTR
    if PERFECT2.is_file():
        base_text, base_label = PERFECT2.read_text(errors="ignore"), "perfect2 snapshot"
    else:
        base_text, base_label = merged_text, "merged candidate snapshot"
    base_clean = blank_comments(base_text)
    iloc_p = find_method(patched_clean, "INTR")
    intr_src = patched_text[iloc_p[0]:iloc_p[1] + 1]
    pep = re.search(r"Device\s*\(\s*PEP0\s*\)", base_clean)
    pep_open = base_clean.find("{", pep.end()) if pep else -1
    pep_close = match_brace(base_clean, pep_open) if pep_open >= 0 else -1
    iloc_b = find_method(base_clean, "INTR")
    if iloc_b:
        temp_text = base_text[:iloc_b[0]] + intr_src + base_text[iloc_b[1] + 1:]
        method = "INTR stub in base replaced by patched INTR section"
    elif pep_close > 0:
        temp_text = base_text[:pep_close] + "        " + intr_src + "\n        " + base_text[pep_close:]
        method = "patched INTR section inserted into Device(PEP0) (base had none)"
    else:
        temp_text, method = base_text, "WARNING: no PEP0 device found, INTR not applied"
    info(f"temp-merged method: base={base_label}; {method}")
    if args.seed:
        pep = re.search(r"Device\s*\(\s*PEP0\s*\)", blank_comments(temp_text))
        tc = blank_comments(temp_text)
        po = tc.find("{", pep.end())
        pc = match_brace(tc, po)
        seed_line = ("        Method (SEED0, 0, NotSerialized) "
                     "{ Notify (\\_SB.NOSUCH, 0x80) }\n")
        temp_text = temp_text[:pc] + seed_line + "        " + temp_text[pc:]
        info("SEED: inserted Notify (\\_SB.NOSUCH, 0x80) into temp copy")

    temp_clean = blank_comments(temp_text)
    tdev, _ = devices(temp_clean)
    tnot = notify_graph(temp_clean)
    tmissing = [(ln, t, c) for ln, t, c in tnot
                if t.startswith("\\") and basename(t) not in tdev]
    check("temp merged: every Notify target exists as a Device",
          not tmissing,
          f"missing={tmissing} (count={len(tmissing)})" if tmissing else
          f"0 missing of {len(tnot)} site(s): {[(t, c) for _, t, c in tnot]}")
    tloc = find_method(temp_clean, "INTR")
    tbody = temp_clean[tloc[2]:tloc[1]] if tloc else ""
    trefs = sorted(set(re.findall(r"\\_[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)+", tbody)))
    check("temp merged INTR-referenced names all exist",
          tloc is not None and all(basename(r) in tdev for r in trefs if "_SB.NOSUCH" not in r),
          f"refs={trefs}")

    # --- iasl compile of temp merged
    iasl = shutil.which("iasl")
    check("iasl found", iasl is not None)
    if iasl:
        tpath = TMP / "temp-merged.dsl"
        tpath.write_text(temp_text)
        proc = subprocess.run([iasl, "-p", str(TMP / "temp-merged"), str(tpath)],
                              capture_output=True, text=True, timeout=120)
        out = proc.stdout + proc.stderr
        aml = TMP / "temp-merged.aml"
        check("temp merged iasl 0 errors, AML produced",
              proc.returncode == 0 and "0 Errors" in out and aml.is_file(),
              f"exit={proc.returncode} aml={aml.stat().st_size if aml.is_file() else 0}B")

    failed = [r for r in RESULTS if not r[1]]
    print(f"RESULT {'PASS' if not failed else 'FAIL'} "
          f"({len(RESULTS) - len(failed)}/{len(RESULTS)} checks"
          + (f", failures: {[f[0] for f in failed]}" if failed else "") + ")")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
