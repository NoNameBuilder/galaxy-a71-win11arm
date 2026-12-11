#!/usr/bin/env python3
"""Phase-rfs0 RFS0 _CRS proof harness (stdlib only).

Builds a TEMP merged DSDT in tmp/phase-rfs0/ from a snapshot copy
of acpi/a71-perfect.dsl + acpi/extra-wlan-bt.dsl + a TEMP copy of
acpi/extra-amss-deps.dsl with patches/amss-rfs0-crs.patch applied
(sources in the repo are never modified), runs iasl, and asserts:

  - patch applies cleanly to the temp deps copy
  - iasl exits 0 with 0 errors, AML produced
  - zero duplicate Device names (perfect vs wlan vs patched deps,
    and within the merged namespace)
  - every _DEP target in the merged DSDT resolves; specifically
    PDSR/TFTP/RFS0 _DEP targets resolve and PILC exists
  - SEC07150 present
  - DT proof (parsed, not grepped): from mainline sm7150.dtsi +
    sm7150-samsung-a71.dts and stock sdmmagpie.dtsi + r07 overlay,
    collect every node with a reg property. An "eligible" RFS0
    _CRS region must be rmtfs-semantic (name/label/compatible/
    reg-names mentions rmtfs), have a nonzero static base and
    nonzero size, and sit in reserved-memory (or carry the
    mainline rmtfs-mem compatible, which rmtfs_mem.c looks up
    via of_reserved_mem_lookup).
      * if the patched RFS0 carries Memory32Fixed _CRS entries,
        every (base,len) must exist in the parsed DT reg set;
      * if it carries none (NEGATIVE verdict, see
        acpi/RFS0-AUDIT.md), assert the DT eligible-region
        count is exactly 0 and print the rejected candidates.

Prints PASS/FAIL per check; exit nonzero on any FAIL.
Writes logs/phase-rfs0-iasl.log and logs/phase-rfs0-patch-apply.log.
Usage: scripts/test-rfs0-acpi.py
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PERFECT = ROOT / "acpi/a71-perfect.dsl"
WLAN = ROOT / "acpi/extra-wlan-bt.dsl"
DEPS = ROOT / "acpi/extra-amss-deps.dsl"
PATCH = ROOT / "patches/amss-rfs0-crs.patch"
TMP = ROOT / "tmp/phase-rfs0"
MERGED = TMP / "merged-rfs0.dsl"
PATCHWORK = TMP / "patchwork"
PATCHED_DEPS = PATCHWORK / "acpi/extra-amss-deps.dsl"
IASL_LOG = ROOT / "logs/phase-rfs0-iasl.log"
PATCH_LOG = ROOT / "logs/phase-rfs0-patch-apply.log"

# DT sources (stock values; live FDT conflict is audit-only).
DT_CANDIDATES = {
    "ml-dtsi": ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
    "ml-a71": ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts",
    "and-dtsi": ROOT.parent / "a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi",
    "r07": ROOT.parent / "a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts",
}

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def strip_comments(text, block=True):
    """Remove /* */ and // comments (string-aware)."""
    out, i, in_str = [], 0, False
    while i < len(text):
        c = text[i]
        if in_str:
            out.append(c)
            in_str = c != '"'
            i += 1
        elif c == '"':
            in_str = True
            out.append(c)
            i += 1
        elif block and text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = len(text) if j < 0 else j + 2
            out.append("".join("\n" if ch == "\n" else " " for ch in text[i:j]))
            i = j
        elif text.startswith("//", i):
            j = text.find("\n", i)
            if j < 0:
                break
            i = j
        else:
            out.append(c)
            i += 1
    return "".join(out)


def device_names(text):
    return set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", text))


def block_after(text, start):
    """Brace-matched block starting at the first '{' at/after start."""
    brace = text.find("{", start)
    if brace < 0:
        return ""
    depth, end = 0, brace
    while end < len(text):
        depth += text[end] == "{"
        depth -= text[end] == "}"
        end += 1
        if depth == 0:
            break
    return text[brace:end]


def dep_targets_of(block):
    targets = []
    for m in re.finditer(r"_DEP\b", block):
        targets += re.findall(r"\\_SB(?:\.[A-Za-z0-9_]+)+", block_after(block, m.end()))
    return targets


def device_block(text, name):
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", text)
    return block_after(text, m.end()) if m else ""


# ---------------------------------------------------------------- DT parse

NODE_RE = re.compile(
    r"^\s*(?:([A-Za-z0-9_]+)\s*:\s*)*&?\s*([A-Za-z0-9_.,+\-]+(?:@[0-9A-Fa-fxXZ]+)?)\s*(/\*.*?\*/)?\s*\{")
PROP_RE = re.compile(r"^\s*([#A-Za-z0-9_,.\-]+)\s*(?:=\s*(.*?))?;\s*$")


def parse_dt(text):
    """Brace-stack DTS scan -> nodes with props, parent links, line no."""
    clean = strip_comments(text)
    nodes, stack = [], []
    for lineno, line in enumerate(clean.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("};"):
            if stack:
                stack.pop()
            continue
        m = NODE_RE.match(line)
        if m and not stripped.startswith(("=", "<")):
            node = {
                "label": m.group(1) or "",
                "name": m.group(2),
                "line": lineno,
                "props": {},
                "parent": stack[-1] if stack else None,
            }
            nodes.append(node)
            stack.append(node)
            continue
        if stack and "=" in line:
            pm = PROP_RE.match(line)
            if pm:
                stack[-1]["props"][pm.group(1)] = (pm.group(2) or "").strip()
    return nodes


def cells_of(node, prop, default):
    n = node
    while n is not None:
        if prop in n["props"]:
            m = re.search(r"<\s*(0x[0-9A-Fa-f]+|\d+)\s*>", n["props"][prop])
            if m:
                return int(m.group(1), 0)
        n = n["parent"]
    return default


def int_cells(val):
    out = []
    for tok in re.findall(r"<([^>]*)>", val or ""):
        for t in tok.split():
            try:
                out.append(int(t, 0))
            except ValueError:
                return None
    return out


def reg_pairs(node):
    """[(base, size)] from a node's reg prop honouring ancestor cells."""
    if "reg" not in node["props"]:
        return []
    cells = int_cells(node["props"]["reg"])
    if not cells:
        return []
    ac = cells_of(node, "#address-cells", 2)
    sc = cells_of(node, "#size-cells", 1)
    if ac <= 0 or sc <= 0 or len(cells) % (ac + sc):
        return []
    pairs = []
    for i in range(0, len(cells), ac + sc):
        base = 0
        for c in cells[i:i + ac]:
            base = (base << 32) | c
        size = 0
        for c in cells[i + ac:i + ac + sc]:
            size = (size << 32) | c
        pairs.append((base, size))
    return pairs


def path_of(node):
    parts, n = [], node
    while n is not None:
        parts.append(n["name"])
        n = n["parent"]
    return "/".join(reversed(parts))


def dt_regions(nodes):
    """All (base,size) regs + rmtfs-semantic candidates with verdicts."""
    regs, semantic = set(), []
    reserved_children = 0
    for node in nodes:
        pairs = reg_pairs(node)
        regs.update(pairs)
        path = path_of(node)
        if "reserved-memory" in path and node["parent"] and \
                "reserved-memory" in (node["parent"]["name"] or ""):
            reserved_children += 1
        blob = " ".join([
            node["name"], node["label"],
            node["props"].get("compatible", ""),
            node["props"].get("reg-names", ""),
        ]).lower()
        if "rmtfs" in blob:
            for base, size in pairs or [(None, None)]:
                in_reserved = "reserved-memory" in path
                compat = node["props"].get("compatible", "").lower()
                eligible = bool(
                    base not in (None, 0) and size and
                    (in_reserved or "rmtfs-mem" in compat))
                semantic.append({
                    "name": node["name"], "line": node["line"],
                    "base": base, "size": size, "path": path,
                    "compat": compat, "eligible": eligible,
                })
    return regs, semantic, reserved_children


# ---------------------------------------------------------------- main

def main():
    for p in (PERFECT, WLAN, DEPS, PATCH):
        if not check(f"source exists {p.relative_to(ROOT)}", p.exists()):
            return 1
    dt_paths = {}
    for label, cand in DT_CANDIDATES.items():
        if check(f"DT source exists [{label}]", cand.exists(), str(cand)):
            dt_paths[label] = cand
    if not check("iasl on PATH", shutil.which("iasl") is not None):
        return 1

    # --- apply patch to a temp copy of extra-amss-deps.dsl ----------
    PATCHWORK.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    (PATCHWORK / "acpi").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(DEPS, PATCHED_DEPS)
    patch_out = ""
    proc = subprocess.run(
        ["git", "apply", "--whitespace=nowarn", str(PATCH)],
        cwd=PATCHWORK, capture_output=True, text=True)
    patch_out = f"$ git apply patches/amss-rfs0-crs.patch (cwd=temp patchwork)\n" \
                f"exit={proc.returncode}\n{proc.stdout}{proc.stderr}"
    if proc.returncode != 0:  # fallback: plain patch(1)
        shutil.copyfile(DEPS, PATCHED_DEPS)
        proc = subprocess.run(["patch", "-p1", "-i", str(PATCH)],
                              cwd=PATCHWORK, capture_output=True, text=True)
        patch_out += f"$ patch -p1 -i patches/amss-rfs0-crs.patch\n" \
                     f"exit={proc.returncode}\n{proc.stdout}{proc.stderr}"
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    PATCH_LOG.write_text(patch_out)
    print("--- patch-apply output (also logs/phase-rfs0-patch-apply.log) ---")
    print(patch_out.rstrip())
    check("patch applies to temp copy of extra-amss-deps.dsl",
          proc.returncode == 0 and PATCHED_DEPS.exists())
    if fails:
        return 1
    patched_text = PATCHED_DEPS.read_text()

    # --- DT parse proof ----------------------------------------------
    dt_regs, eligible_total, semantic_all = set(), 0, []
    for label, path in dt_paths.items():
        nodes = parse_dt(path.read_text(errors="replace"))
        regs, semantic, res_children = dt_regions(nodes)
        dt_regs |= regs
        eligible = [s for s in semantic if s["eligible"]]
        eligible_total += len(eligible)
        semantic_all += [(label, s) for s in semantic]
        print(f"INFO: DT[{label}] nodes={len(nodes)} reg-pairs={len(regs)} "
              f"reserved-memory-children={res_children} "
              f"rmtfs-semantic={len(semantic)} eligible={len(eligible)}")
        for s in semantic:
            base = "None" if s["base"] is None else hex(s["base"])
            size = "None" if s["size"] is None else hex(s["size"])
            print(f"INFO: DT[{label}] rmtfs node {s['name']} "
                  f"file-line={s['line']} reg=({base},{size}) "
                  f"compat={s['compat']!r} eligible={s['eligible']}")
    check("DT reg set parsed (nonempty)", len(dt_regs) > 0,
          f"{len(dt_regs)} distinct (base,size) pairs across stock DTs")

    # --- merge: perfect + wlan + patched deps -------------------------
    perfect_text = PERFECT.read_text()
    perfect_lines = perfect_text.splitlines()
    check("a71-perfect.dsl ends with DefinitionBlock close",
          perfect_lines[-1].strip() == "}")
    merged = "\n".join(perfect_lines[:-1]) + "\n" \
        + WLAN.read_text() + "\n" + patched_text + "\n}\n"
    MERGED.write_text(merged)
    print(f"merged: {MERGED.relative_to(ROOT)} ({len(merged.splitlines())} lines)")

    clean = strip_comments(merged)
    texts = {"a71-perfect.dsl": strip_comments(perfect_text),
             "extra-wlan-bt.dsl": strip_comments(WLAN.read_text()),
             "extra-amss-deps(patched)": strip_comments(patched_text)}
    names = {n: device_names(t) for n, t in texts.items()}
    keys = list(names)
    dup = set()
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            dup |= names[a] & names[b]
    check("duplicate Device names across fragments = 0",
          not dup, f"duplicates={sorted(dup) or 'none'}")
    all_names = re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean)
    dups = sorted({n for n in all_names if all_names.count(n) > 1})
    check("duplicate Device names within merged namespace = 0",
          not dups, f"duplicates={dups or 'none'} ({len(all_names)} Device defs)")

    namespace = device_names(clean) | set(
        re.findall(r"\bPowerResource\s*\(\s*([A-Za-z0-9_]+)\s*,", clean))
    missing = sorted({
        t for dev in ("PDSR", "TFTP", "RFS0")
        for t in dep_targets_of(device_block(clean, dev))
        if t.rsplit(".", 1)[-1] not in namespace})
    check("PDSR/TFTP/RFS0 _DEP targets resolve",
          not missing, f"missing={missing or 'none'}")
    for dev in ("PDSR", "TFTP", "RFS0"):
        tgts = dep_targets_of(device_block(clean, dev))
        print(f"INFO: {dev} _DEP targets = {tgts or '(none)'}")
    check("PILC device exists (PDSR/TFTP/PILC chain intact)",
          "PILC" in namespace)
    all_dep_missing = sorted({
        t.rsplit(".", 1)[-1] for t in dep_targets_of(clean)
        if t.rsplit(".", 1)[-1] not in namespace})
    check("every _DEP target in merged DSDT resolves",
          not all_dep_missing, f"missing={all_dep_missing or 'none'}")
    check("SEC07150 present in merged DSDT", "SEC07150" in merged)

    # --- RFS0 _CRS branch: real patch vs NEGATIVE proof ---------------
    rfs0_clean = strip_comments(patched_text)
    rfs0_block = device_block(rfs0_clean, "RFS0")
    crs_entries = [
        (int(a, 0), int(b, 0)) for a, b in re.findall(
            r"Memory32Fixed\s*\(\s*[^,]+,\s*(0x[0-9A-Fa-f]+|\d+)\s*,\s*(0x[0-9A-Fa-f]+|\d+)",
            rfs0_block)]
    if crs_entries:
        bad = [e for e in crs_entries if e not in dt_regs]
        check("every patched RFS0 _CRS (base,len) exists in DT reg set",
              not bad, f"entries={[(hex(a), hex(b)) for a, b in crs_entries]} "
                       f"untraced={[(hex(a), hex(b)) for a, b in bad]}")
        print("VERDICT: REAL _CRS patch (entries traced to DT)")
    else:
        check("NEGATIVE verdict: patched RFS0 carries no _CRS",
              "_CRS" not in rfs0_block)
        check("DT has no eligible static RFS0 region (parse proof)",
              eligible_total == 0,
              f"eligible={eligible_total} rmtfs-semantic="
              f"{[(l, s['name'], s['line']) for l, s in semantic_all]}")
        print("VERDICT: NEGATIVE (no eligible DT region; see acpi/RFS0-AUDIT.md)")

    # --- iasl compile ---------------------------------------------------
    proc = subprocess.run(["iasl", "-p", str(TMP / "DSDT"), str(MERGED)],
                          capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    IASL_LOG.write_text(out)
    print("--- iasl output (also logs/phase-rfs0-iasl.log) ---")
    print(out.rstrip())
    m = re.search(r"(\d+)\s+Errors?", out)
    errors = int(m.group(1)) if m else -1
    aml = TMP / "DSDT.aml"
    size = aml.stat().st_size if aml.exists() else 0
    check("iasl 0 errors", proc.returncode == 0 and errors == 0,
          f"exit={proc.returncode} errors={errors} AML={size} bytes")
    for kind in ("Warnings", "Remarks"):
        mm = re.search(r"(\d+)\s+" + kind, out)
        if mm:
            print(f"INFO: iasl {kind} = {mm.group(1)} (see log)")

    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
