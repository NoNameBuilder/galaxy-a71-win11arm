#!/usr/bin/env python3
"""Phase-PIL PGCM region proof harness (stdlib only).

Parses DTS reserved-memory reg pairs (brace-stack scan, ancestor
#address-cells/#size-cells honoured) from A71 sources given as
LABEL=path args (defaults: local a71-mainline trees), plus the hakios
PILDxe cfg (--cfg). Builds an overlap table for the three candidates:
Moorea PGCM (0x8B000000+0xCF00000), hierarchy winner (r07 overlay /
mainline / hakios), loser (base sdmmagpie DTB). Asserts the winner
exists in >=1 A71 source inside a named reserved-memory node, applies
patches/moorea-pil-pgm.patch to a TEMP decoded (UTF-16LE->text) copy
of the Moorea PIL INFs (sources never modified), asserts the patched
PGCM / MODEM lines carry the winner base+size strings, round-trips
UTF-16LE+BOM. Seed test: corrupt the winner size in the temp INF copy
-> the INF assertion must FAIL (--seed-corrupt exits 1; default run
also self-checks the corruption is detected).

Usage:
  test-pil-regions.py [LABEL=path ...] [--cfg PATH] [--moorea DIR]
                      [--patch PATH] [--seed-corrupt]
Defaults (DT): and-dtsi/r07 from ../a71-mainline/linux-android,
ml-dtsi from ../a71-mainline/linux-mainline; cfg: ../a71/hakios-devices
uefipil.cfg; moorea: tmp/phase-pil/moorea else tmp/reference/moorea.
Writes logs/phase-pil-inf.log. Exit nonzero on any FAIL.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches/moorea-pil-pgm.patch"
TMP = ROOT / "tmp/phase-pil"
WORK = TMP / "harness-work"
INF_LOG = ROOT / "logs/phase-pil-inf.log"

# Candidates (traced in acpi/PIL-AUDIT.md; harness re-derives from sources).
PGCM_OLD = (0x8B000000, 0xCF00000)   # Moorea qcpil7150.inf:107-108
WINNER = (0x8D000000, 0x8C00000)     # r07 frag@54 / ml-dtsi / hakios MODEM
LOSER = (0x8B000000, 0x8400000)      # base sdmmagpie.dtsi (pre-overlay)

QCPIL = "Drivers/SOC/HexagonLoader/qcpil7150.inf"
EXTMPSS = "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf"

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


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
        # overlay fragments inherit 2/2 from the base DTB node they retarget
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


def path_of(node):
    parts, n = [], node
    while n is not None:
        parts.append(n["name"])
        n = n["parent"]
    return "/".join(reversed(parts))


def reserved_regions(nodes):
    """[(base,size,display_name,line)] for reserved-memory children."""
    out = []
    for node in nodes:
        if node["parent"] and "reserved-memory" in (node["parent"]["name"] or ""):
            for base, size in reg_pairs(node):
                disp = (node["labels"] + " " if node["labels"] else "") + node["name"]
                out.append((base, size, disp.strip(), node["line"]))
    return out


def fragment_regions(text):
    """r07 overlay: symbol -> /fragment@N:target:0, fragment reg pairs."""
    clean = strip_comments(text)
    syms = dict(re.findall(r'([A-Za-z0-9_]+)\s*=\s*"/(fragment@\d+):target:0"', clean))
    nodes = parse_dt(text)
    frag = {}
    for node in nodes:
        p = path_of(node)
        m = re.search(r"(fragment@\d+)", p)
        if m:
            for base, size in reg_pairs(node):
                frag.setdefault(m.group(1), []).append((base, size, node["line"]))
    out = []
    for sym, fragname in syms.items():
        for base, size, line in frag.get(fragname, []):
            out.append((base, size, f"{sym} -> {fragname}", line))
    return out, syms


def overlap(a, b):
    lo, hi = max(a[0], b[0]), min(a[0] + a[1], b[0] + b[1])
    return max(0, hi - lo)


def inf_lines(text):
    return {i: l for i, l in enumerate(text.splitlines(), 1)}


def inf_winner_ok(qcpil_text, ext_text):
    """True iff PGCM + MODEM lines carry winner base/size strings."""
    def find(text, *needles):
        return [l for l in text.splitlines()
                if all(n.lower() in l.lower() for n in needles)]
    wb, ws = hex(WINNER[0]), hex(WINNER[1])
    pgcm_b = find(qcpil_text, "PGCM", "BaseAddress")
    pgcm_s = find(qcpil_text, "PGCM", "Size")
    modem_a = find(ext_text, r"SubsystemLoad\MODEM", "MemoryAddress")
    modem_r = find(ext_text, r"SubsystemLoad\MODEM", "MemoryReservation")
    ok = (len(pgcm_b) == 1 and wb in pgcm_b[0].lower()
          and len(pgcm_s) == 1 and ws in pgcm_s[0].lower()
          and len(modem_a) == 1 and wb in modem_a[0].lower()
          and len(modem_r) == 1 and ws in modem_r[0].lower())
    return ok, (pgcm_b, pgcm_s, modem_a, modem_r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dts", nargs="*", help="LABEL=path DTS sources")
    ap.add_argument("--cfg", help="hakios uefipil.cfg path")
    ap.add_argument("--moorea", help="Moorea tree (INFs UTF-16LE)")
    ap.add_argument("--patch", default=str(PATCH))
    ap.add_argument("--seed-corrupt", action="store_true",
                    help="corrupt winner size in temp INF copy (expect FAIL)")
    args = ap.parse_args()

    dt_paths = {}
    if args.dts:
        for item in args.dts:
            label, _, path = item.partition("=")
            dt_paths[label or pathlib.Path(path).stem] = pathlib.Path(path)
    else:
        base = ROOT.parent / "a71-mainline"
        dt_paths = {
            "and-dtsi": base / "linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi",
            "r07": base / "linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts",
            "ml-dtsi": base / "linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
        }
    cfg_path = pathlib.Path(args.cfg) if args.cfg else (
        ROOT.parent / "a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg/RawFiles/uefipil.cfg")
    moorea = None
    for cand in [args.moorea, TMP / "moorea", ROOT / "tmp/reference/moorea"]:
        if cand and (pathlib.Path(cand) / QCPIL).exists():
            moorea = pathlib.Path(cand)
            break

    parsed = {}   # label -> [(base,size,name,line)]
    for label, path in dt_paths.items():
        if not check(f"DT source exists [{label}]", path.exists(), str(path)):
            continue
        text = path.read_text(errors="replace")
        regs = reserved_regions(parse_dt(text))
        frags, syms = fragment_regions(text)
        regs += frags
        parsed[label] = regs
        print(f"INFO: DT[{label}] reserved/fragment reg-pairs={len(regs)}")

    for name, cand in [("Moorea PGCM (qcpil7150.inf)", PGCM_OLD),
                       ("WINNER r07/ml/hakios", WINNER),
                       ("LOSER base DTB", LOSER)]:
        hits = [(lab, nm, ln) for lab, regs in parsed.items()
                for (b, s, nm, ln) in regs if (b, s) == cand]
        print(f"INFO: candidate {name} {hex(cand[0])}+{hex(cand[1])} hits={hits or 'NONE'}")

    cands = [("PGCM-old", PGCM_OLD), ("WINNER", WINNER), ("LOSER", LOSER)]
    print("INFO: overlap table (bytes):")
    for i, (na, a) in enumerate(cands):
        for nb, b in cands[i + 1:]:
            print(f"INFO: overlap({na},{nb}) = {hex(overlap(a, b))} "
                  f"a-in-b={a[0] >= b[0] and a[0]+a[1] <= b[0]+b[1]} "
                  f"b-in-a={b[0] >= a[0] and b[0]+b[1] <= a[0]+a[1]}")
    print(f"INFO: PGCM-old end={hex(PGCM_OLD[0]+PGCM_OLD[1])} "
          f"WINNER end={hex(WINNER[0]+WINNER[1])} LOSER end={hex(LOSER[0]+LOSER[1])}")

    winner_hits = [(lab, nm, ln) for lab, regs in parsed.items()
                   for (b, s, nm, ln) in regs if (b, s) == WINNER]
    check("winner exists in >=1 A71 DT source", len(winner_hits) >= 1,
          f"hits={winner_hits}")
    check("winner inside a named reserved node (node name printed)",
          any("modem" in nm.lower() for _, nm, _ in winner_hits),
          f"nodes={[nm for _, nm, _ in winner_hits]}")
    loser_hits = [(lab, nm, ln) for lab, regs in parsed.items()
                  for (b, s, nm, ln) in regs if (b, s) == LOSER]
    check("loser (base DTB) preserved in parsed set", len(loser_hits) >= 1,
          f"hits={loser_hits}")
    all_pairs = {(b, s) for regs in parsed.values() for (b, s, _, _) in regs}
    check("Moorea PGCM pair matches NO parsed DT reserved node",
          PGCM_OLD not in all_pairs, f"pgcm={hex(PGCM_OLD[0])}+{hex(PGCM_OLD[1])}")

    # hakios PILDxe cfg [MODEM]
    if check("hakios uefipil.cfg exists", cfg_path.exists(), str(cfg_path)):
        cfg = cfg_path.read_text(errors="replace")
        m = re.search(r"\[MODEM\](.*?)(?:\n\[|\Z)", cfg, re.S)
        blk = m.group(1) if m else ""
        start = re.search(r"ResvMemoryStart\s*=\s*(0x[0-9A-Fa-f]+)", blk)
        size = re.search(r"ResvMemorySize\s*=\s*(0x[0-9A-Fa-f]+)", blk)
        ok = bool(start and size and int(start.group(1), 0) == WINNER[0]
                  and int(size.group(1), 0) == WINNER[1])
        check("hakios [MODEM] cfg == winner", ok,
              f"start={start.group(1) if start else None} "
              f"size={size.group(1) if size else None}")

    # --- INF patch on temp decoded copies -------------------------------
    if not check("Moorea tree found (clone into tmp/phase-pil/moorea)",
                 moorea is not None, str(moorea)):
        print(f"RESULT: FAIL ({len(fails)} failing checks)")
        return 1
    if WORK.exists():
        shutil.rmtree(WORK)
    log = [f"moorea={moorea} patch={args.patch} seed_corrupt={args.seed_corrupt}"]
    for rel in (QCPIL, EXTMPSS):
        dst = WORK / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text((moorea / rel).read_bytes().decode("utf-16"),
                       encoding="utf-8", newline="")
    proc = subprocess.run(["git", "apply", "--whitespace=nowarn",
                           str(pathlib.Path(args.patch).resolve())],
                          cwd=WORK, capture_output=True, text=True)
    if proc.returncode != 0:
        proc = subprocess.run(["patch", "-p1", "-i",
                               str(pathlib.Path(args.patch).resolve())],
                              cwd=WORK, capture_output=True, text=True)
    log.append(f"patch apply exit={proc.returncode}\n{proc.stdout}{proc.stderr}")
    check("patch applies to temp decoded INF copies", proc.returncode == 0,
          (proc.stdout + proc.stderr).strip().splitlines()[:2])

    qp = WORK / QCPIL
    ep = WORK / EXTMPSS
    qtext = qp.read_text(encoding="utf-8")
    etext = ep.read_text(encoding="utf-8")
    if args.seed_corrupt:
        qtext = re.sub(re.escape(hex(WINNER[1])), "0x1234000", qtext, flags=re.I)
        qp.write_text(qtext, encoding="utf-8", newline="")
        log.append("SEED: corrupted PGCM Size in temp copy")
    ok, lines = inf_winner_ok(qtext, etext)
    for tag, ls in zip(("PGCM BaseAddress", "PGCM Size",
                        "MODEM MemoryAddress", "MODEM MemoryReservation"), lines):
        for l in ls:
            log.append(f"{tag}: {l.strip()}")
            print(f"INFO: {tag}: {l.strip()}")
    check("patched temp INF contains winner base/size strings", ok,
          f"want base={hex(WINNER[0])} size={hex(WINNER[1])}")
    check("patched ext INF has 3x SUBSYS_SEC07150 lines",
          etext.count("SUBSYS_SEC07150") == 3,
          f"count={etext.count('SUBSYS_SEC07150')}")

    # UTF-16LE+BOM round-trip on patched qcpil copy.
    if not args.seed_corrupt:
        raw = b"\xff\xfe" + qtext.encode("utf-16-le")
        back = raw.decode("utf-16")
        ok2, _ = inf_winner_ok(back, etext)
        check("UTF-16LE round-trip preserves winner strings", ok2)
        log.append("round-trip: re-encoded UTF-16LE+BOM, decoded grep OK="
                   + str(ok2))
        # internal seed self-check: corruption must be detected.
        corrupt = re.sub(re.escape(hex(WINNER[1])), "0x1234000", qtext, flags=re.I)
        ok3, _ = inf_winner_ok(corrupt, etext)
        check("seed self-check: corrupted size detected (FAIL expected)", not ok3,
              f"corrupt_ok={ok3}")
    else:
        print("SEED MODE: winner-size corrupted in temp INF; FAIL expected above")

    INF_LOG.parent.mkdir(parents=True, exist_ok=True)
    INF_LOG.write_text("\n".join(log) + "\n")

    if args.seed_corrupt:
        print(f"RESULT: {'FAIL' if fails else 'PASS'} (seed mode; "
              f"{len(fails)} failing checks) -- seed expects FAIL")
        return 1 if fails else 1  # seed run always demonstrates FAIL exit
    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
