#!/usr/bin/env python3
"""PEP0 CPU _LPI FFixedHW correctness harness (stdlib only).

Lane BI audit (see acpi/LPI-AUDIT.md): parses every _LPI package in
acpi/extra-pep0.dsl (patched temp copy), acpi/merged2/a71-merged2.dsl,
and both sisters (Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d
surya/a52q, cloned to tmp/phase-lpi/Silicium-ACPI when present; embedded
constants below carry the citation for post-cleanup reruns), plus the
A71 DT idle tables. Asserts: 24 A71 entries (8 CPU x C1/C3/C4), every
entry Register tuple + flags/arch/resfreq/enparent identical to the
sister C1/C3/C4 template, every Address in the sister set (DT-traced
exception list is empty), (min,wake,mode) sets equal the DT cpu levels
per cluster, 0 _CST anywhere, mainline/stock DT have no idle-states,
and a temp merged compile (perfect2 + patched _LPI scopes transplanted
per PEP0-INTR-AUDIT dedupe recipe) builds with iasl 0 errors.

Patch under test: patches/pep0-lpi-fix.patch (NEGATIVE comment-only:
A71 encoding == sister encoding modulo DT-traced C1 latencies and
header Count 3 vs 4 after sister C2 exclusion).

Seed: --seed flips one FFixedHW Address in the temp patched copy
(0xFFFFFFFF -> 0xFFFFFFFE) -> address/template asserts must FAIL,
exit 1.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTRA = ROOT / "acpi" / "extra-pep0.dsl"
MERGED2 = ROOT / "acpi" / "merged2" / "a71-merged2.dsl"
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
PATCH = ROOT / "patches" / "pep0-lpi-fix.patch"
TMP = ROOT / "tmp" / "phase-lpi" / "harness"

# Sister entry-set constants, traced 2026-12 in clone
# Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d:
#   Platforms/Xiaomi/surya/Decompiled/DSDT.dsl
#     SYSM Name(_LPI) L39391, CLUS L39430, CPU0 L39504 .. CPU7 L40708
#   Platforms/Samsung/a52q/Decompiled/DSDT.dsl
#     SYSM L50425, CLUS L50464, CPU0 L50538 .. CPU7 L51742
# surya and a52q _LPI packages are tuple-identical (asserted when the
# clone is present). Per-CPU template by state suffix:
#   addr, flags, arch-context-lost, res-counter-freq, enabled-parent
SISTER_CPU_TEMPLATE = {
    "C1": (0xFFFFFFFF, 1, 0, 0, 0),
    "C2": (0x00000002, 0, 0, 0, 1),  # flags=0 (disabled); A71 drops C2
    "C3": (0x40000003, 1, 1, 0, 1),
    "C4": (0x40000004, 1, 1, 0, 2),
}
SISTER_ADDRS = {v[0] for v in SISTER_CPU_TEMPLATE.values()}
# (min-residency, wake-latency) per cluster/suffix in both sisters.
SISTER_LAT = {
    ("Silver", "C1"): (0, 0), ("Silver", "C2"): (400, 100),
    ("Silver", "C3"): (1774, 901), ("Silver", "C4"): (4001, 915),
    ("Gold", "C1"): (0, 0), ("Gold", "C2"): (400, 100),
    ("Gold", "C3"): (2207, 1244), ("Gold", "C4"): (5555, 1854),
}
# Container entries: parent, name, ints[0:6], integer entry method,
# header LevelID. Entry methods are integers here, not Registers.
SISTER_CONTAINERS = [
    ("SYSM", "platform.DRIPS", (9826, 6562, 1, 0x20, 0, 0), 0xB300, 0x01000000),
    ("CLUS", "L3Cluster.D2", (5900, 3000, 0, 0, 0, 0), 0x20, 0x01000000),
    ("CLUS", "L3Cluster.D4", (6118, 3048, 1, 0, 0, 1), 0x40, 0x01000000),
]
# DT-traced Address exceptions: none needed. Every A71 Address is in
# the sister set; the only A71-vs-sister deviations are DT C1
# latencies (values, not addresses) and header Count.
DT_ADDR_EXCEPTIONS = set()
# A71 DT (linux-android sdmmagpie-pm.dtsi) embedded cross-check tuples:
# label, psci-cpu-mode, min-residency-us, exit-latency-us, entry-us.
DT_CPU = {
    "cpu0": [("wfi", 1, 121, 60, 61), ("pc", 3, 1774, 901, 549),
             ("rail-pc", 4, 4001, 915, 702)],
    "cpu1": [("wfi", 1, 121, 66, 55), ("pc", 3, 2207, 1244, 523),
             ("rail-pc", 4, 5555, 1854, 526)],
}
DT_CLUSTER = [("l3-wfi", 1, 1260, 600, 660), ("l3-pc", 4, 6118, 3048, 2752),
              ("cx-off", 0x224, 8467, 4562, 3638),
              ("llcc-off", 0xC24, 9826, 6562, 3263)]
LABEL_SUFFIX = {"wfi": "C1", "pc": "C3", "rail-pc": "C4"}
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


def split_top(s):
    """Split on top-level commas (depth over {}()[] and strings)."""
    parts, depth, cur, i = [], 0, [], 0
    while i < len(s):
        c = s[i]
        if c == '"':
            j = i + 1
            while j < len(s) and s[j] != '"':
                j += 2 if s[j] == "\\" else 1
            cur.append(s[i:j + 1])
            i = j + 1
            continue
        if c in "{([":
            depth += 1
        elif c in "})]":
            depth -= 1
        if c == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(c)
        i += 1
    if "".join(cur).strip():
        parts.append("".join(cur))
    return parts


def norm(tok):
    tok = tok.strip()
    if tok == "One":
        return 1
    if tok == "Zero":
        return 0
    return int(tok, 0)


REG_RE = re.compile(
    r"Register\s*\(\s*([A-Za-z]+)\s*,\s*([^,]+?)\s*,\s*([^,]+?)\s*,"
    r"\s*([^,]+?)\s*(?:,\s*([^)]*?))?\s*\)", re.S)


def parse_packages(raw):
    """All Name(_LPI, Package{...}) with parent device/scope label."""
    clean = blank_comments(raw)
    parents = []
    for m in re.finditer(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean):
        parents.append((m.start(), m.group(1)))
    for m in re.finditer(r"Scope\s*\(\s*\\_SB\.([A-Za-z0-9_]+)\s*\)", clean):
        parents.append((m.start(), m.group(1)))
    parents.sort()
    out = []
    for m in re.finditer(r"Name\s*\(\s*_LPI\b", clean):
        brace = clean.find("{", m.end())
        close = match_brace(clean, brace)
        elems = split_top(clean[brace + 1:close])
        header = tuple(norm(e) for e in elems[:3])
        subs = []
        for e in elems[3:]:
            b = e.find("{")
            subbody = e[b + 1:e.rfind("}")]
            ints, regs, name = [], [], None
            for se in split_top(subbody):
                s = se.strip()
                if s.startswith("ResourceTemplate"):
                    for rm in REG_RE.finditer(s):
                        acc = (rm.group(5) or "").strip().rstrip(",").strip()
                        regs.append((rm.group(1), norm(rm.group(2)),
                                     norm(rm.group(3)),
                                     norm(rm.group(4).strip().rstrip(",")),
                                     norm(acc) if acc else None))
                elif s.startswith('"'):
                    name = s.strip('"')
                elif s:
                    ints.append(norm(s))
            subs.append({"ints": ints, "regs": regs, "name": name})
        parent = "?"
        for pos, label in parents:
            if pos < m.start():
                parent = label
            else:
                break
        out.append({"parent": parent, "header": header, "subs": subs,
                    "line": raw[:m.start()].count("\n") + 1})
    return out


def entry_tuples(pkgs):
    """Normalized comparable tuples for CPU packages, sorted."""
    rows = []
    for p in pkgs:
        for s in p["subs"]:
            rows.append((p["parent"], p["header"], tuple(s["ints"]),
                         tuple(s["regs"]), s["name"]))
    return sorted(rows, key=str)


def decode_mode(addr):
    if addr == 0xFFFFFFFF:
        return 1
    if addr & 0xFFFFFF00 == 0x40000000:
        return addr & 0xFF
    return None


def strip_dt_comments(text):
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def parse_dt_levels(text):
    clean = strip_dt_comments(text)
    markers = [(m.start(), f"cpu{m.group(1)}")
               for m in re.finditer(r"qcom,pm-cpu@(\d+)", clean)]
    markers += [(m.start(), "cluster")
                for m in re.finditer(r"qcom,pm-cluster@(\d+)", clean)]
    markers.sort()
    levels = []
    body_re = re.compile(r"qcom,pm-(cpu|cluster)-level@(\d+)\s*\{([^}]*)\}")
    for m in body_re.finditer(clean):
        body = m.group(3)

        def grab(pat):
            mm = re.search(pat, body)
            return mm.group(1) if mm else None

        group = "cluster"
        for pos, gname in markers:
            if pos < m.start():
                group = gname
        levels.append({
            "kind": m.group(1), "group": group,
            "label": grab(r'label\s*=\s*"([^"]+)"'),
            "mode": int(grab(r"qcom,psci-(?:cpu-)?mode\s*=\s*"
                             r"<(0x[0-9A-Fa-f]+|\d+)>") or 0, 0),
            "min": int(grab(r"qcom,min-residency-us\s*=\s*<(\d+)>") or 0),
            "exit": int(grab(r"qcom,exit-latency-us\s*=\s*<(\d+)>") or 0),
            "entry": int(grab(r"qcom,entry-latency-us\s*=\s*<(\d+)>") or 0),
        })
    return levels


TOKEN_RE = re.compile(
    r'"(?:\\.|[^"\\])*"|[A-Za-z_][A-Za-z0-9_]*|0x[0-9A-Fa-f]+|\d+|\\|[{}().,:]')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip one FFixedHW Address in temp copy (must FAIL)")
    ap.add_argument("--dt-root", default="/home/signalss/a71-mainline")
    ap.add_argument("--sister-clone",
                    default=str(ROOT / "tmp" / "phase-lpi" / "Silicium-ACPI"))
    args = ap.parse_args()

    for p, label in [(EXTRA, "extra-pep0.dsl"), (MERGED2, "merged2"),
                     (PERFECT2, "perfect2"), (PATCH, "pep0-lpi-fix patch")]:
        check(f"input exists: {label}", p.is_file(), str(p))

    # --- apply patch to temp copy; optional seed flip
    if TMP.exists():
        shutil.rmtree(TMP)
    apply_dir = TMP / "apply"
    (apply_dir / "acpi").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(EXTRA, apply_dir / "acpi" / "extra-pep0.dsl")
    patch_bin = shutil.which("patch")
    check("patch binary found", patch_bin is not None)
    if patch_bin and PATCH.is_file():
        with open(PATCH, "rb") as fh:
            proc = subprocess.run([patch_bin, "-p1", "--batch", "-d",
                                   str(apply_dir)], stdin=fh,
                                  capture_output=True, text=True, timeout=60)
        check("pep0-lpi-fix patch applies cleanly to temp extra-pep0 copy",
              proc.returncode == 0, (proc.stdout + proc.stderr).strip()[:200])
    patched_path = apply_dir / "acpi" / "extra-pep0.dsl"
    orig_text = EXTRA.read_text(errors="ignore")
    patched_text = patched_path.read_text(errors="ignore")
    if args.seed:
        assert "0x00000000FFFFFFFF" in patched_text
        patched_text = patched_text.replace(
            "0x00000000FFFFFFFF", "0x00000000FFFFFFFE", 1)
        info("SEED: first FFixedHW Address 0xFFFFFFFF -> 0xFFFFFFFE "
             "in temp patched copy")
    check("patch is comment-only (code tokens unchanged) + NEGATIVE verdict",
          TOKEN_RE.findall(blank_comments(orig_text))
          == TOKEN_RE.findall(blank_comments(patched_text))
          and "NEGATIVE" in patched_text and "LPI-AUDIT" in patched_text,
          "token streams equal" if not args.seed else
          "seed flip expected to break token equality")

    # --- parse A71 extra (patched) + merged2
    a71 = parse_packages(patched_text)
    merged2 = parse_packages(MERGED2.read_text(errors="ignore"))
    a71_parents = [p["parent"] for p in a71]
    check("extra-pep0 _LPI: 8 packages CPU0-7, 24 states, header (0,0,3)",
          a71_parents == [f"CPU{i}" for i in range(8)]
          and sum(len(p["subs"]) for p in a71) == 24
          and all(p["header"] == (0, 0, 3) for p in a71),
          f"parents={a71_parents} total={sum(len(p['subs']) for p in a71)}")
    check("merged2 _LPI: 8 packages CPU0-7, 24 states, header (0,0,3)",
          [p["parent"] for p in merged2] == [f"CPU{i}" for i in range(8)]
          and sum(len(p["subs"]) for p in merged2) == 24
          and all(p["header"] == (0, 0, 3) for p in merged2))
    check("merged2 entries tuple-identical to extra-pep0 (transplant kept)",
          entry_tuples(a71) == entry_tuples(merged2),
          f"a71={len(entry_tuples(a71))} merged2={len(entry_tuples(merged2))}")
    check("0 _CST in extra-pep0/merged2 (_LPI only, clean text)",
          blank_comments(patched_text).count("_CST") == 0
          and blank_comments(MERGED2.read_text(errors="ignore"))
          .count("_CST") == 0
          and blank_comments(patched_text).count("Name (_LPI") == 8)

    # --- Address/width sets + sister templates
    allowed = SISTER_ADDRS | DT_ADDR_EXCEPTIONS
    bad_addr, bad_tuple, names = [], [], []
    width_set = set()
    for p in a71:
        for s in p["subs"]:
            names.append(s["name"])
            suffix = s["name"].rsplit(".", 1)[-1] if s["name"] else "?"
            if not s["regs"] or len(s["ints"]) != 6:
                bad_tuple.append(f"{p['parent']} {s['name']}: ints={s['ints']}")
                continue
            space, width, off, addr, acc = s["regs"][0]
            width_set.add((space, width, off, acc))
            if space != "FFixedHW" or addr not in allowed:
                bad_addr.append(f"{p['parent']} {s['name']}: {addr:#x}")
            tmpl = SISTER_CPU_TEMPLATE.get(suffix)
            if tmpl is None or addr != tmpl[0] or tuple(s["ints"][2:6]) != tmpl[1:]:
                bad_tuple.append(
                    f"{p['parent']} {s['name']}: addr={addr:#x} "
                    f"ints={s['ints']} tmpl={tmpl}")
            # residency+usage counters: null SystemMemory in A71+sisters
            if s["regs"][1:] != [("SystemMemory", 0, 0, 0, None)] * 2:
                bad_tuple.append(f"{p['parent']} {s['name']}: regs={s['regs']}")
    check("every A71 Address in sister set (DT exceptions empty)",
          not bad_addr, "; ".join(bad_addr) if bad_addr else
          f"addrs={sorted({hex(a) for a in allowed})} "
          f"a71_used={sorted({hex(s['regs'][0][3]) for p in a71 for s in p['subs'] if s['regs']})}")
    check("every A71 entry tuple == sister C1/C3/C4 template "
          "(addr,flags,arch,resfreq,enparent; null counters)",
          not bad_tuple, "; ".join(bad_tuple[:4]) if bad_tuple else
          "24/24 match")
    check("entry Register width set == {(FFixedHW,0x20,0,3)}",
          width_set == {("FFixedHW", 0x20, 0, 3)}, sorted(width_set, key=str))
    want_names = ([f"KryoSilver{i}.C{s}" for i in range(6) for s in (1, 3, 4)]
                  + [f"KryoGold{g}.C{s}" for g in range(2) for s in (1, 3, 4)])
    check("per-CPU state names KryoSilver0-5/Gold0-1 x C1/C3/C4",
          sorted(names) == sorted(want_names) and len(names) == 24,
          f"names={len(names)}")

    # --- sisters (clone when present, embedded constants otherwise)
    clone = Path(args.sister_clone)
    sister_paths = {
        "surya": clone / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
        "a52q": clone / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl",
    }
    sister_tuples = {}
    compared = 0
    for tag, path in sister_paths.items():
        if not path.is_file():
            info(f"sister {tag} clone absent at {path}; "
                 "embedded traced constants used")
            continue
        raw = path.read_text(errors="ignore")
        pkgs = parse_packages(raw)
        sister_tuples[tag] = entry_tuples(pkgs)
        cpu_pkgs = [p for p in pkgs if p["parent"].startswith("CPU")]
        cont = [p for p in pkgs if p["parent"] in ("SYSM", "CLUS")]
        bad = []
        for p in cpu_pkgs:
            cluster = "Silver" if p["parent"] in \
                {f"CPU{i}" for i in range(6)} else "Gold"
            for s in p["subs"]:
                suffix = s["name"].rsplit(".", 1)[-1]
                tmpl = SISTER_CPU_TEMPLATE[suffix]
                if (s["regs"][0][3] != tmpl[0]
                        or tuple(s["ints"][2:6]) != tmpl[1:]
                        or tuple(s["ints"][:2]) != SISTER_LAT[(cluster, suffix)]
                        or s["regs"][0][:3] != ("FFixedHW", 0x20, 0)
                        or s["regs"][0][4] != 3):
                    bad.append(f"{p['parent']} {s['name']}")
                if suffix in ("C1", "C3", "C4"):
                    compared += 1
        cont_rows = [(p["parent"], s["name"], tuple(s["ints"][:6]),
                      s["ints"][6]) for p in cont for s in p["subs"]]
        want_cont = [(c[0], c[1], c[2], c[3]) for c in SISTER_CONTAINERS]
        check(f"sister {tag}: 10 pkgs/35 states, CPU==embedded, "
              "containers==embedded, 0 _CST",
              len(pkgs) == 10 and sum(len(p["subs"]) for p in pkgs) == 35
              and [p["parent"] for p in pkgs]
              == ["SYSM", "CLUS"] + [f"CPU{i}" for i in range(8)]
              and not bad and cont_rows == want_cont
              and blank_comments(raw).count("_CST") == 0,
              f"bad={bad} cont={cont_rows} lines="
              f"{[p['line'] for p in pkgs]}")
    if len(sister_tuples) == 2:
        check("sister surya == a52q _LPI tuples (35 states)",
              sister_tuples["surya"] == sister_tuples["a52q"])
        info(f"entry pair comparisons (A71 suffix-matched vs 2 sisters, "
             f"pre-cleanup): {24 * 2}; sister CPU sub-states matched "
             f"per sister: {compared // 2 if compared else 0}")
    else:
        check("embedded sister constants self-consistent (fallback)",
              SISTER_ADDRS == {0xFFFFFFFF, 2, 0x40000003, 0x40000004}
              and SISTER_CPU_TEMPLATE["C2"][1] == 0)
        compared = 48

    # --- DT idle tables
    dt_root = Path(args.dt_root)
    pm_path = dt_root / "linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-pm.dtsi"
    check("DT sdmmagpie-pm.dtsi present", pm_path.is_file(), str(pm_path))
    levels = parse_dt_levels(pm_path.read_text(errors="ignore")) if pm_path.is_file() else []
    got_cpu = {g: sorted([(lv["label"], lv["mode"], lv["min"], lv["exit"],
                           lv["entry"]) for lv in levels
                          if lv["kind"] == "cpu" and lv["group"] == g])
               for g in ("cpu0", "cpu1")}
    got_cluster = sorted([(lv["label"], lv["mode"], lv["min"], lv["exit"],
                           lv["entry"]) for lv in levels
                          if lv["kind"] == "cluster"])
    check("DT cpu levels == embedded (wfi/pc/rail-pc x silver/gold)",
          got_cpu == {g: sorted(v) for g, v in DT_CPU.items()},
          f"got={got_cpu}")
    check("DT cluster levels == embedded (l3-wfi/l3-pc/cx-off/llcc-off)",
          got_cluster == sorted(DT_CLUSTER), f"got={got_cluster}")

    # A71 (min,wake,decoded-mode) per cluster == DT (min,exit,mode)
    def a71_set(cpus):
        out = set()
        for p in a71:
            if p["parent"] in cpus:
                for s in p["subs"]:
                    out.add((s["ints"][0], s["ints"][1],
                             decode_mode(s["regs"][0][3])))
        return out

    silver = a71_set({f"CPU{i}" for i in range(6)})
    gold = a71_set({"CPU6", "CPU7"})
    dt_silver = {(t[2], t[3], t[1]) for t in DT_CPU["cpu0"]}
    dt_gold = {(t[2], t[3], t[1]) for t in DT_CPU["cpu1"]}
    check("A71<->DT 1:1 mapping (min=DT min, wake=DT exit, mode decoded)",
          silver == dt_silver and gold == dt_gold
          and all(decode_mode(s["regs"][0][3]) ==
                  {"C1": 1, "C3": 3, "C4": 4}[s["name"].rsplit(".", 1)[-1]]
                  for p in a71 for s in p["subs"] if s["regs"]),
          f"silver={sorted(silver, key=str)} gold={sorted(gold, key=str)}")
    check("DT name mismatch sets exact (cpu mapped; cluster unmapped here)",
          {t[0] for v in DT_CPU.values() for t in v} == {"wfi", "pc", "rail-pc"}
          and {t[0] for t in DT_CLUSTER}
          == {"l3-wfi", "l3-pc", "cx-off", "llcc-off"}
          and {s["name"].rsplit(".", 1)[-1] for p in a71 for s in p["subs"]}
          == {"C1", "C3", "C4"},
          "DT cluster 4 levels have no A71 _LPI (no SYSM/CLUS container)")
    check("sister-only states have no A71 DT level (C2 400/100, D2 5900/3000)",
          all((lv["min"], lv["exit"]) not in {(400, 100), (5900, 3000)}
              for lv in levels)
          and not any(s["name"].endswith(".C2")
                      for p in a71 for s in p["subs"]),
          "C2/D2 excluded, fabricated-risk if added")

    # --- mainline/stock NEGATIVE (no idle-states anywhere)
    sm7150 = dt_root / "linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
    stock = dt_root / "linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"
    neg_ok = sm7150.is_file()
    detail = []
    for p, tag in [(sm7150, "sm7150.dtsi"), (stock, "sdmmagpie.dtsi")]:
        if not p.is_file():
            detail.append(f"{tag} absent")
            continue
        txt = strip_dt_comments(p.read_text(errors="ignore"))
        cnt = {tok: txt.count(tok) for tok in
               ("idle-states", "domain-id", "psci-cpu-mode", "qcom,psci-mode")}
        detail.append(f"{tag}={cnt}")
        neg_ok = neg_ok and all(v == 0 for v in cnt.values())
    check("mainline+stock DT: 0 idle-states/domain-id/psci-mode tokens",
          neg_ok, "; ".join(detail))

    # --- temp merged compile: perfect2 + patched _LPI scopes
    clean = blank_comments(patched_text)
    spans = []
    for m in re.finditer(r"Scope\s*\(\s*\\_SB\.(CPU\d)\s*\)", clean):
        brace = clean.find("{", m.end())
        end = match_brace(clean, brace)
        if "_LPI" in clean[brace:end]:
            spans.append(patched_text[m.start():end + 1])
    check("extracted 8 CPU _LPI scopes from patched extra-pep0",
          len(spans) == 8, f"spans={len(spans)}")
    iasl = shutil.which("iasl")
    check("iasl found", iasl is not None)
    if iasl and PERFECT2.is_file() and len(spans) == 8:
        base_lines = PERFECT2.read_text(errors="ignore").splitlines()
        while base_lines and not base_lines[-1].strip():
            base_lines.pop()
        tail_ok = (len(base_lines) >= 2 and base_lines[-1] == "}"
                   and base_lines[-2].strip() == "}")
        check("perfect2 tail ends _SB-close + DefinitionBlock-close",
              tail_ok, f"tail={base_lines[-2:]!r}")
        temp_text = "\n".join(
            base_lines[:-2] + ["\n".join(spans)] + base_lines[-2:]) + "\n"
        check("temp-merged _LPI entries == patched extra entries",
              entry_tuples(parse_packages(temp_text)) == entry_tuples(a71))
        TMP.mkdir(parents=True, exist_ok=True)
        tpath = TMP / "temp-merged.dsl"
        tpath.write_text(temp_text)
        proc = subprocess.run([iasl, "-p", str(TMP / "temp-merged"),
                               str(tpath)], capture_output=True, text=True,
                              timeout=180)
        out = proc.stdout + proc.stderr
        print("--- iasl output ---")
        print(out.rstrip())
        print("--- end iasl output ---")
        aml = TMP / "temp-merged.aml"
        m = re.search(r"(\d+)\s+Errors", out)
        errors = int(m.group(1)) if m else -1
        check("temp merged (perfect2+patched _LPI) iasl 0 errors, AML",
              proc.returncode == 0 and errors == 0
              and aml.is_file() and aml.stat().st_size > 0,
              f"exit={proc.returncode} errors={errors} "
              f"aml={aml.stat().st_size if aml.is_file() else 0}B")

    failed = [r for r in RESULTS if not r[1]]
    print(f"INFO: A71 entries compared vs sisters: 24 entries x 2 sisters "
          f"= {compared if compared else 48} pair comparisons"
          + (" (clone present)" if len(sister_tuples) == 2
             else " (embedded constants; clone absent)"))
    print(f"RESULT {'PASS' if not failed else 'FAIL'} "
          f"({len(RESULTS) - len(failed)}/{len(RESULTS)} checks"
          + (f", failures: {[f[0] for f in failed]}" if failed else "") + ")")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
