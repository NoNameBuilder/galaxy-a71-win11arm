#!/usr/bin/env python3
"""Phase-PILext SEC07150 proof harness (stdlib only).

Fresh temp copy of the Moorea PIL ext INFs (decoded UTF-16LE text),
applies patches/moorea-pil-ext-subsys.patch, then asserts:
  - every &SUBSYS_IDP07150 Models line in the patched INFs gains an
    immediate &SUBSYS_SEC07150 twin (incl. a DEV_14DF PIL line in
    each), no duplicate SEC lines
  - region registry values == DT-parsed reserved-memory regions
    (adsp/cdsp from sm7150.dtsi): patched ADSP MemoryReservation ==
    DT adsp size; CDSP MemoryReservation == DT cdsp size; no
    MemoryAddress keys exist in ext_adsp/ext_cdsp (negative), and
    qcpilEXT carries no SubsystemLoad\\ADSP/CDSP keys at all (negative)
  - baseline negatives on the unpatched source INFs: base
    qcpil7150.inf binds plain ACPI\\QCOM14DF (0 SUBSYS lines);
    ext_mpss SEC07150 comes from patches/moorea-pil-pgm.patch
  - no collateral registry changes outside the ADSP reservation
--seed-corrupt corrupts the patched ADSP reservation in the temp
copy only -> must FAIL exit 1.

Usage: scripts/test-pil-ext.py [--seed-corrupt] [--moorea DIR]
       [--dt PATH] [--cfg PATH] [--patch PATH]
Moorea source: --moorea, else tmp/phase-pilext/moorea, else shallow
clone @3a2f39bc612f648c1e12c6dfa38821229b0e95c7 into that dir.
DT default: ../a71-mainline/linux-mainline/.../sm7150.dtsi
"""
import argparse
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches/moorea-pil-ext-subsys.patch"
PIL_PGM_PATCH = ROOT / "patches/moorea-pil-pgm.patch"
TMP = ROOT / "tmp/phase-pilext/harness"
MOOREA_URL = "https://github.com/Project-Aloha/windows_silicon_qcom_moorea"
MOOREA_COMMIT = "3a2f39bc612f648c1e12c6dfa38821229b0e95c7"
DT_DEFAULT = ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
CFG_CANDIDATES = [
    ROOT.parent / "a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/uefipil.cfg",
    ROOT.parent / "a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/uefipil.cfg",
]

QCPIL = "Drivers/SOC/HexagonLoader/qcpil7150.inf"
EXTPIL = "Extensions/HexagonLoader/qcpilEXT7150.inf"
EXTADSP = "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf"
EXTCDSP = "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf"
EXTMPSS = "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf"
# rel -> expected IDP07150 Models lines (= SEC07150 lines after patch)
TARGETS = {EXTPIL: 1, EXTADSP: 3, EXTCDSP: 3}

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def decode_inf(path):
    raw = pathlib.Path(path).read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16")
    return raw.decode("utf-8", "surrogateescape")


def subsys_models(text):
    """[(lineno, DEV, SUBSYS, line)] for ACPI Models lines with SUBSYS."""
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r"ACPI\\VEN_QCOM&DEV_([0-9A-Fa-f]+)&SUBSYS_([A-Za-z0-9]+)", line)
        if m:
            out.append((i, m.group(1).upper(), m.group(2).upper(), line.strip()))
    return out


def reg_values(text, subsys, key):
    """[int] values of HKR, SubsystemLoad\\<subsys>, <key>, %REG_DWORD%, <v>."""
    pat = re.compile(
        r"SubsystemLoad\\" + re.escape(subsys) + r",\s*" + re.escape(key) +
        r",\s*%REG_DWORD%,\s*(0[xX][0-9A-Fa-f]+|\d+)", re.I)
    return [int(v, 0) for v in pat.findall(text)]


def non_models_lines(text):
    return [l for l in text.splitlines() if "&SUBSYS_" not in l]


# --- minimal DT reserved-memory parser (brace-stack; cf. test-pil-regions.py) ---
def strip_comments(text):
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
        elif text.startswith("/*", i):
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


NODE_RE = re.compile(
    r"^\s*((?:[A-Za-z0-9_]+)\s*:\s*)*&?\s*([A-Za-z0-9_.,+\-]+(?:@[0-9A-Fa-fxXZ]+)?)\s*(/\*.*?\*/)?\s*\{")
PROP_RE = re.compile(r"^\s*([#A-Za-z0-9_,.\-]+)\s*(?:=\s*(.*?))?;\s*$")


def parse_dt(text):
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
            node = {"labels": (m.group(1) or "").strip(), "name": m.group(2),
                    "line": lineno, "props": {}, "parent": stack[-1] if stack else None}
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
    if "reg" not in node["props"]:
        return []
    cells = int_cells(node["props"]["reg"])
    if not cells:
        return []
    ac = cells_of(node, "#address-cells", 2)
    sc = cells_of(node, "#size-cells", 1)
    if ac <= 0 or sc <= 0 or len(cells) % (ac + sc):
        if len(cells) % 4 == 0:
            ac, sc = 2, 2
        else:
            return []
    pairs = []
    for i in range(0, len(cells), ac + sc):
        base = size = 0
        for c in cells[i:i + ac]:
            base = (base << 32) | c
        for c in cells[i + ac:i + ac + sc]:
            size = (size << 32) | c
        pairs.append((base, size))
    return pairs


def dt_regions(nodes):
    """{'adsp': (base,size,line,name), 'cdsp': ...} from reserved-memory."""
    out = {}
    for node in nodes:
        if not (node["parent"] and "reserved-memory" in (node["parent"]["name"] or "")):
            continue
        tag = ((node["labels"] + " " + node["name"]).lower())
        key = "adsp" if "adsp" in tag else "cdsp" if "cdsp" in tag else None
        if key and reg_pairs(node):
            b, s = reg_pairs(node)[0]
            out[key] = (b, s, node["line"], (node["labels"] + " " + node["name"]).strip())
    return out


# --- Moorea source handling ---
def moorea_ok(path):
    return path is not None and all((path / r).exists() for r in list(TARGETS) + [QCPIL, EXTMPSS])


def ensure_moorea(arg):
    cands = []
    if arg:
        cands.append(pathlib.Path(arg))
    if os.environ.get("MOOREA_DIR"):
        cands.append(pathlib.Path(os.environ["MOOREA_DIR"]))
    cands += [TMP.parent / "moorea", ROOT / "tmp/reference/moorea"]
    for c in cands:
        if moorea_ok(c):
            return c
    dest = TMP.parent / "moorea"
    print(f"INFO: cloning Moorea shallow into {dest} ...")
    dest.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(["git", "clone", "--depth", "1", MOOREA_URL, str(dest)],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stdout[-2000:] + proc.stderr[-2000:])
        return None
    proc = subprocess.run(["git", "-C", str(dest), "checkout", MOOREA_COMMIT],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stdout[-2000:] + proc.stderr[-2000:])
        return None
    return dest if moorea_ok(dest) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-corrupt", action="store_true",
                    help="corrupt patched ADSP reservation in temp copy (expect FAIL)")
    ap.add_argument("--moorea", help="Moorea tree (INFs UTF-16LE)")
    ap.add_argument("--dt", help="sm7150.dtsi path")
    ap.add_argument("--cfg", help="hakios uefipil.cfg path")
    ap.add_argument("--patch", default=str(PATCH))
    args = ap.parse_args()

    patch_path = pathlib.Path(args.patch)
    check("patch exists", patch_path.exists(), str(patch_path))
    check("moorea-pil-pgm.patch exists (baseline)", PIL_PGM_PATCH.exists(), str(PIL_PGM_PATCH))
    if PIL_PGM_PATCH.exists():
        txt = PIL_PGM_PATCH.read_text(errors="replace")
        check("baseline pil-pgm patch carries DEV_14DF SEC07150 line",
              "DEV_14DF&SUBSYS_SEC07150" in txt)

    dt_path = pathlib.Path(args.dt) if args.dt else DT_DEFAULT
    if not check("DT sm7150.dtsi exists", dt_path.exists(), str(dt_path)):
        print(f"RESULT: FAIL ({len(fails)} failing checks)")
        return 1
    regions = dt_regions(parse_dt(dt_path.read_text(errors="replace")))
    for k in ("adsp", "cdsp"):
        if k in regions:
            b, s, ln, nm = regions[k]
            print(f"INFO: DT[{k}] {nm} line={ln} {hex(b)}+{hex(s)}")
        check(f"DT reserved-memory {k} region parsed", k in regions)
    if "adsp" not in regions or "cdsp" not in regions:
        print(f"RESULT: FAIL ({len(fails)} failing checks)")
        return 1
    adsp_base, adsp_size = regions["adsp"][:2]
    cdsp_base, cdsp_size = regions["cdsp"][:2]

    cfg_path = pathlib.Path(args.cfg) if args.cfg else next((c for c in CFG_CANDIDATES if c.exists()), None)
    if cfg_path is not None:
        cfg = cfg_path.read_text(errors="replace")
        for sec, (b, s) in (("ADSP", (adsp_base, adsp_size)), ("CDSP", (cdsp_base, cdsp_size))):
            m = re.search(r"\[" + sec + r"\](.*?)(?:\n\[|\Z)", cfg, re.S)
            blk = m.group(1) if m else ""
            st = re.search(r"ResvMemoryStart\s*=\s*(0x[0-9A-Fa-f]+)", blk)
            sz = re.search(r"ResvMemorySize\s*=\s*(0x[0-9A-Fa-f]+)", blk)
            ok = bool(st and sz and int(st.group(1), 0) == b and int(sz.group(1), 0) == s)
            check(f"hakios cfg [{sec}] == DT region", ok,
                  f"file={cfg_path} start={st.group(1) if st else None} size={sz.group(1) if sz else None}")
    else:
        print("INFO: hakios uefipil.cfg not found; DT governs (cfg check skipped)")

    moorea = ensure_moorea(args.moorea)
    if not check("Moorea tree found/cloned", moorea_ok(moorea), str(moorea)):
        print(f"RESULT: FAIL ({len(fails)} failing checks)")
        return 1
    rev = subprocess.run(["git", "-C", str(moorea), "rev-parse", "HEAD"],
                         capture_output=True, text=True)
    if rev.returncode == 0:
        print(f"INFO: Moorea HEAD={rev.stdout.strip()}")

    # --- BEFORE inventory (unpatched source) ---
    src_texts = {rel: decode_inf(moorea / rel) for rel in list(TARGETS) + [QCPIL, EXTMPSS]}
    for rel, want in TARGETS.items():
        models = subsys_models(src_texts[rel])
        idp = [m for m in models if m[2] == "IDP07150"]
        sec = [m for m in models if m[2] == "SEC07150"]
        check(f"BEFORE {pathlib.Path(rel).name}: IDP07150 lines={want}, SEC07150=0",
              len(idp) == want and not sec,
              f"idp={len(idp)} sec={len(sec)}")
        check(f"BEFORE {pathlib.Path(rel).name}: DEV_14DF IDP07150 present",
              any(m[1] == "14DF" and m[2] == "IDP07150" for m in models))
    q = src_texts[QCPIL]
    check("BEFORE qcpil7150.inf NEGATIVE: 0 SUBSYS lines, 1 plain HID",
          len(subsys_models(q)) == 0 and q.count("ACPI\\QCOM14DF") == 1,
          f"subsys_models={len(subsys_models(q))} plain={q.count(chr(92)+'QCOM14DF') if False else q.count('ACPI' + chr(92) + 'QCOM14DF')}")
    mpss_models = subsys_models(src_texts[EXTMPSS])
    check("BEFORE ext_mpss baseline: DEV_14DF IDP07150 present, SEC=0 (pil-pgm patch adds it)",
          any(m[1] == "14DF" and m[2] == "IDP07150" for m in mpss_models)
          and not any(m[2] == "SEC07150" for m in mpss_models))
    adsp_before = reg_values(src_texts[EXTADSP], "ADSP", "MemoryReservation")
    cdsp_before = reg_values(src_texts[EXTCDSP], "CDSP", "MemoryReservation")
    print(f"INFO: BEFORE ADSP MemoryReservation={[hex(v) for v in adsp_before]} DTsize={hex(adsp_size)}")
    print(f"INFO: BEFORE CDSP MemoryReservation={[hex(v) for v in cdsp_before]} DTsize={hex(cdsp_size)}")
    check("BEFORE adsp reservation mismatches DT size (correction motivated)",
          adsp_before != [adsp_size])
    check("BEFORE cdsp reservation already == DT size (no correction needed)",
          cdsp_before == [cdsp_size])

    # --- temp decoded tree + patch apply ---
    tree = TMP / "tree"
    if tree.exists():
        shutil.rmtree(tree)
    for rel in TARGETS:
        dst = tree / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src_texts[rel].encode("utf-8"))  # CRLF preserved
    proc = subprocess.run(["git", "apply", "--whitespace=nowarn",
                           str(patch_path.resolve())],
                          cwd=tree, capture_output=True, text=True)
    how = "git apply"
    if proc.returncode != 0:
        proc = subprocess.run(["patch", "-p1", "--batch", "-i", str(patch_path.resolve())],
                              cwd=tree, capture_output=True, text=True)
        how = "patch -p1"
    tail = (proc.stdout + proc.stderr).strip().splitlines()
    print(f"INFO: patch apply via {how} exit={proc.returncode} {tail[-1:] }")
    if not check("patch applies to temp decoded INF copies", proc.returncode == 0,
                 (proc.stdout + proc.stderr).strip()[:200]):
        print(f"RESULT: FAIL ({len(fails)} failing checks)")
        return 1

    patched = {rel: (tree / rel).read_bytes().decode("utf-8") for rel in TARGETS}

    if args.seed_corrupt:
        p = tree / EXTADSP
        t = p.read_bytes().decode("utf-8")
        t2 = re.sub(re.escape(hex(adsp_size)), "0x1234000", t, flags=re.I, count=1)
        assert t2 != t, "seed corruption did not take"
        p.write_bytes(t2.encode("utf-8"))
        patched[EXTADSP] = t2
        print(f"SEED: temp ADSP MemoryReservation {hex(adsp_size)} -> 0x1234000 (tmp only)")

    # --- AFTER asserts ---
    for rel, want in TARGETS.items():
        name = pathlib.Path(rel).name
        text = patched[rel]
        models = subsys_models(text)
        idp = [m for m in models if m[2] == "IDP07150"]
        sec = [m for m in models if m[2] == "SEC07150"]
        check(f"AFTER {name}: SEC07150 count == IDP07150 count == {want}",
              len(sec) == len(idp) == want, f"idp={len(idp)} sec={len(sec)}")
        check(f"AFTER {name}: DEV_14DF&SUBSYS_SEC07150 PIL line present",
              any(m[1] == "14DF" and m[2] == "SEC07150" for m in models))
        sec_lines = [m[3] for m in sec]
        check(f"AFTER {name}: no duplicate SEC07150 lines", len(set(sec_lines)) == len(sec_lines))
        lines = text.splitlines()
        twins_ok = True
        for i, line in enumerate(lines):
            if "&SUBSYS_IDP07150" in line and "ACPI\\VEN_QCOM&DEV_" in line:
                twin = line.replace("&SUBSYS_IDP07150", "&SUBSYS_SEC07150")
                if i + 1 >= len(lines) or lines[i + 1] != twin:
                    twins_ok = False
        check(f"AFTER {name}: every IDP07150 line immediately followed by SEC twin", twins_ok)

    adsp_after = reg_values(patched[EXTADSP], "ADSP", "MemoryReservation")
    cdsp_after = reg_values(patched[EXTCDSP], "CDSP", "MemoryReservation")
    check("AFTER adsp MemoryReservation == DT adsp size",
          adsp_after == [adsp_size], f"inf={[hex(v) for v in adsp_after]} dt={hex(adsp_size)}")
    check("AFTER cdsp MemoryReservation == DT cdsp size",
          cdsp_after == [cdsp_size], f"inf={[hex(v) for v in cdsp_after]} dt={hex(cdsp_size)}")
    check("AFTER ext_adsp NEGATIVE: no MemoryAddress key to correct",
          reg_values(patched[EXTADSP], "ADSP", "MemoryAddress") == [])
    check("AFTER ext_cdsp NEGATIVE: no MemoryAddress key to correct",
          reg_values(patched[EXTCDSP], "CDSP", "MemoryAddress") == [])
    extpil = patched[EXTPIL]
    bad_keys = sum(len(reg_values(extpil, s, k)) for s in ("ADSP", "CDSP")
                   for k in ("MemoryAddress", "MemoryReservation", "MemoryAlignment"))
    check("AFTER qcpilEXT NEGATIVE: no SubsystemLoad\\ADSP/CDSP keys", bad_keys == 0,
          f"keys={bad_keys}")

    # collateral: non-Models lines unchanged except ADSP reservation line
    for rel in (EXTPIL, EXTCDSP):
        check(f"AFTER {pathlib.Path(rel).name}: non-Models lines unchanged vs source",
              non_models_lines(patched[rel]) == non_models_lines(src_texts[rel]))
    before_f = non_models_lines(src_texts[EXTADSP])
    after_f = non_models_lines(patched[EXTADSP])
    fixed = [re.sub(re.escape(hex(adsp_size)), "0x1E00000", l, flags=re.I) if "SubsystemLoad\\ADSP" in l and "MemoryReservation" in l else l
             for l in after_f]
    check("AFTER ext_adsp: non-Models lines unchanged except MemoryReservation",
          fixed == before_f)

    if not args.seed_corrupt:
        # UTF-16LE+BOM round-trip on patched adsp copy.
        raw = b"\xff\xfe" + patched[EXTADSP].encode("utf-16-le")
        back = raw.decode("utf-16")
        check("UTF-16LE round-trip preserves SEC lines + ADSP reservation",
              reg_values(back, "ADSP", "MemoryReservation") == [adsp_size]
              and back.count("SUBSYS_SEC07150") == 3)
        corrupt = re.sub(re.escape(hex(adsp_size)), "0x1234000", patched[EXTADSP], flags=re.I)
        check("seed self-check: corrupted size detected (FAIL expected)",
              reg_values(corrupt, "ADSP", "MemoryReservation") != [adsp_size])
    else:
        print("SEED MODE: ADSP reservation corrupted in temp copy; FAIL expected above")

    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks)")
    if args.seed_corrupt and not fails:
        print("RESULT: FAIL (seed corruption not detected)")
        return 1
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
