#!/usr/bin/env python3
"""SM7150 PEP0 INTR (24-int package) derivation harness (stdlib only).

NEGATIVE lane (see acpi/PEP0-INTR7150-AUDIT.md): sister surya/a52q
INTR package is traced field-by-field against SM7125 DT (atoll.dtsi /
sc7180.dtsi semantics) and SM7150 DT (sm7150.dtsi ground truth).
Only 5/24 fields trace (<12 threshold, layout qcpep-private), so
patches/pep0-intr-sm7150.patch is comment-only and the Zero stub
stays. This harness asserts that NEGATIVE outcome, builds a
DT-derived address/IRQ set, and checks every nonzero INTR int in
the patched temp copy belongs to that set (vacuous for the stub).

Temp-merged method (per PEP0-INTR-AUDIT dedupe recipe): base =
acpi/perfect2/a71-perfect2.dsl snapshot (Device(PEP0), no INTR);
patched extra-pep0 INTR section transplanted into it (inserted
before PEP0 closing brace; replaced if base already has INTR).
Pristine files never modified. iasl must report 0 errors.

Seed: --seed rewrites the temp INTR Return value to 0xDEADBEEF
-> DT-membership assert must FAIL, exit 1.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTRA = ROOT / "acpi" / "extra-pep0.dsl"
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
PATCH = ROOT / "patches" / "pep0-intr-sm7150.patch"
TMP = ROOT / "tmp" / "phase-intr7150" / "harness"
SISTER_INTS = [0x02, 1, 0x03, 1, 0x06, 0x17911008, 1, 0,
               0x80900000, 0x00200000, 0, 0, 0x0C300000, 0x0400,
               0, 0, 0x01FD4000, 0x08, 0, 0, 0x17C0000C, 0, 0, 0]
# SM7150-traced candidates (audit): idx8-9 SMEM, idx12-13 AOSS_QMP, idx20 apss.
TRACED_ADDRS = [0x86000000, 0x00200000, 0x0C300000, 0x17C00000]
ABSENT_ADDRS = [0x80900000, 0x17911008, 0x01FD4000]  # sister-only, not SM7150
PEP0_CRS_ACPI_IRQS = [538, 540, 539, 541, 37, 421, 64, 65]  # extra-pep0.dsl:37-44
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}: {name}"
          + (f" -- {detail}" if detail else ""))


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


def intr_ints(clean):
    """Ints returned by PEP0.INTR. Package(0x18) size token dropped."""
    loc = find_method(clean, "INTR")
    if not loc:
        return None
    body = clean[loc[2]:loc[1]]
    nums = [1 if t == "One" else 0 if t == "Zero" else int(t, 0)
            for t in re.findall(r"0x[0-9A-Fa-f]+|\bOne\b|\bZero\b|\d+", body)]
    if nums and nums[0] in (0x18, 24) and "Package" in body:
        nums = nums[1:]
    return nums


def strip_dt_comments(text):
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def dt_ints(cell):
    return [int(t, 0) for t in re.findall(r"0x[0-9A-Fa-f]+|\b\d+\b", cell)]


def build_dt_set(paths):
    """Address set from reg cells (+64-bit pairs) and node @addrs;
    IRQ set from interrupts cells, SPI raw and SPI+32 (ACPI form)."""
    addr, irq = set(), set()
    for p in paths:
        if not p.is_file():
            continue
        txt = strip_dt_comments(p.read_text(errors="ignore"))
        for m in re.finditer(r"\breg\s*=\s*<([^>]*)>", txt, re.S):
            cells = dt_ints(m.group(1))
            addr.update(cells)
            addr.update((cells[i] << 32) | cells[i + 1]
                        for i in range(len(cells) - 1))
        addr.update(int(m.group(1), 16)
                    for m in re.finditer(r"@([0-9a-fA-F]+)\b", txt))
        for m in re.finditer(r"\binterrupts\s*=\s*<([^>]*)>", txt, re.S):
            for n in dt_ints(m.group(1)):
                irq.update((n, n + 32))
    return addr, irq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="set temp INTR int to 0xDEADBEEF (must FAIL)")
    ap.add_argument("--dt-root", default="/home/signalss/a71-mainline",
                    help="a71-mainline checkout holding sm7150 DT sources")
    ap.add_argument("--sister-clone",
                    default=str(TMP.parent / "Silicium-ACPI"),
                    help="Silicium-ACPI clone (fallback constants if absent)")
    args = ap.parse_args()

    for p, label in [(EXTRA, "extra-pep0.dsl"), (PATCH, "pep0-intr-sm7150 patch"),
                     (PERFECT2, "perfect2 snapshot")]:
        check(f"{label} exists", p.is_file(), str(p))

    # --- DT-derived set (SM7150 ground truth)
    dt_root = Path(args.dt_root)
    sm7150 = dt_root / "linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
    dts_files = [sm7150, dt_root / "stock-a71.dts",
                 dt_root / "linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"]
    check("SM7150 sm7150.dtsi present", sm7150.is_file(), str(sm7150))
    addr_set, irq_set = build_dt_set(dts_files)
    dt_set = addr_set | irq_set
    info(f"DT files parsed: {[str(p) for p in dts_files if p.is_file()]}")
    info(f"DT set: {len(addr_set)} addr/reg values, {len(irq_set)} IRQ values")
    check("DT address/IRQ set built (>0 entries)", len(dt_set) > 0,
          f"entries={len(dt_set)}")
    check("SM7150 traced candidates in DT set (SMEM/AOSS_QMP/apss bases)",
          all(v in dt_set for v in TRACED_ADDRS),
          ", ".join(hex(v) for v in TRACED_ADDRS))
    check("SM7150 PEP0 _CRS ACPI IRQs in DT IRQ set (SPI+32)",
          all(v in irq_set for v in PEP0_CRS_ACPI_IRQS),
          f"missing={[v for v in PEP0_CRS_ACPI_IRQS if v not in irq_set]}")
    check("sister-only addresses absent from SM7150 DT set",
          all(v not in dt_set for v in ABSENT_ADDRS),
          ", ".join(hex(v) for v in ABSENT_ADDRS))

    # --- sister INTR cross-check (clone when present, else traced constants)
    clone = Path(args.sister_clone)
    sisters = {"surya": clone / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
               "a52q": clone / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl"}
    for tag, path in sisters.items():
        if not path.is_file():
            info(f"sister {tag} clone absent; traced 24-int list used as fallback")
            continue
        sclean = blank_comments(path.read_text(errors="ignore"))
        ints = intr_ints(sclean)
        check(f"sister {tag} INTR == traced 24-int package, 0 ACPI refs, 0 callers",
              ints == SISTER_INTS
              and not re.findall(r"\\_SB[A-Za-z0-9_.]*",
                                 sclean[find_method(sclean, "INTR")[2]:
                                        find_method(sclean, "INTR")[1]])
              and len(re.findall(r"\bINTR\s*\(", sclean)) == 0,
              f"ints={len(ints) if ints else 0}")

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
        check("pep0-intr-sm7150 patch applies cleanly to temp extra-pep0 copy",
              proc.returncode == 0, (proc.stdout + proc.stderr).strip()[:200])
    patched_path = apply_dir / "acpi" / "extra-pep0.dsl"
    patched_text = patched_path.read_text(errors="ignore")
    if args.seed:
        patched_text = patched_text.replace(
            "Method (INTR, 0, NotSerialized) { Return (Zero) }",
            "Method (INTR, 0, NotSerialized) { Return (0xDEADBEEF) }", 1)
        info("SEED: temp INTR Return value set to 0xDEADBEEF")
    patched_clean = blank_comments(patched_text)

    # --- extracted INTR ints vs DT set
    ints = intr_ints(patched_clean)
    check("patched temp INTR ints extracted", ints is not None,
          f"ints={ints}")
    bad = [v for v in (ints or []) if v != 0 and v not in dt_set]
    check("every nonzero patched INTR int in DT-derived set",
          not bad, f"not_in_dt={[hex(v) for v in bad]}")
    check("NEGATIVE path: patched INTR is all-zero stub (Return Zero)",
          ints is not None and all(v == 0 for v in ints)
          and "Return (RBUF)" not in patched_clean[find_method(patched_clean, "INTR")[2]:
                                                    find_method(patched_clean, "INTR")[1]],
          f"ints={ints}")
    check("patched comment carries NEGATIVE verdict + audit ref",
          "NEGATIVE" in patched_text and "PEP0-INTR7150-AUDIT" in patched_text)

    # --- temp merged: perfect2 + patched INTR transplant, then iasl
    base_text = PERFECT2.read_text(errors="ignore") if PERFECT2.is_file() else ""
    base_clean = blank_comments(base_text)
    iloc_p = find_method(patched_clean, "INTR")
    intr_src = patched_text[iloc_p[0]:iloc_p[1] + 1] if iloc_p else ""
    pep = re.search(r"Device\s*\(\s*PEP0\s*\)", base_clean)
    pep_close = (match_brace(base_clean, base_clean.find("{", pep.end()))
                 if pep else -1)
    iloc_b = find_method(base_clean, "INTR")
    if iloc_b:
        temp_text = base_text[:iloc_b[0]] + intr_src + base_text[iloc_b[1] + 1:]
        method = "base INTR replaced by patched INTR section"
    elif pep_close > 0:
        temp_text = (base_text[:pep_close] + "        " + intr_src
                     + "\n        " + base_text[pep_close:])
        method = "patched INTR inserted into Device(PEP0) (perfect2 had none)"
    else:
        temp_text, method = base_text, "WARNING: no PEP0 device, INTR not applied"
    info(f"temp-merged method: base=perfect2 snapshot; {method}")
    temp_ints = intr_ints(blank_comments(temp_text))
    check("temp-merged INTR ints match placement", temp_ints == ints,
          f"temp_ints={temp_ints}")

    iasl = shutil.which("iasl")
    check("iasl found", iasl is not None)
    if iasl and base_text:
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
