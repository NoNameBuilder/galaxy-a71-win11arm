#!/usr/bin/env python3
"""GPU0 _DOD completeness lane harness (stdlib; uses external patch+iasl).

Negative-verdict lane: patches/gpu0-dod-complete.patch is comment-only
vs acpi/perfect2/a71-perfect2.dsl (keeps the Zero stub). Checks:
  1. Sisters (Silicium-ACPI@d95abf4, auto-cloned to tmp/phase-dod/):
     GPU0._DOD == [0x24321] exactly once each (surya+a52q), that ID is
     AVS0._ADR, CHDV names a camera AVStream driver, MON0._ADR == 0
     and 0 not in _DOD, _DOS count == 0 file-wide. Bit-decode printed.
  2. perfect2+merged2 GPU0: _DOD stub == [0], GPU0 once, _CRS intact
     (Memory32Fixed 0x0AE00000+0x151000, IRQ 0x73).
  3. DT DP/panel trace: sm7150.dtsi sde_dp disabled ("no DP alt-mode
     node on A71"), a71 dts maximum-speed="high-speed" + FSA4480
     disabled comment, cmd-mode panel compatible present, no EDID.
  4. Patch applies to a TEMP copy of perfect2 under tmp/phase-dod/,
     patched _DOD IDs subset of sister_Ids union {0} AND (negative
     path) stub unchanged == [0] with DOD-AUDIT comment; GPU0/_CRS
     intact; iasl 0 errors (warnings <= base).
  5. Seed: flip one bit of the sister ID (0x24321 -> 0x24322) in the
     tmp patched copy -> eval must flag dod-id-not-in-sister-set.

Usage: python3 scripts/test-dod-acpi.py [--dtsi PATH] [--a71dts PATH]
       [--perfect2 DSL] [--merged2 DSL] [--patch FILE]
       [--surya DSL] [--a52q DSL]
Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-dod" / "harness"
CLONE_DIR = ROOT / "tmp" / "phase-dod" / "Silicium-ACPI"
SISTER_COMMIT = "d95abf48088db3ee186d9c218d924fdfecd0673d"
DEFAULT_DTSI = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
DEFAULT_A71DTS = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
SISTER_ID = 0x24321

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok:
        fails.append(label)


def info(text):
    print(f"INFO {text}")


def blank_comments(text):
    def rep(m):
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    text = re.sub(r"/\*.*?\*/", rep, text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        i = 0
        while i < len(line) - 1:
            c = line[i]
            if c == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut] + " " * (len(line) - cut))
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def brace_match(text, open_idx):
    depth, i, n = 0, open_idx, len(text)
    while i < n:
        c = text[i]
        if c == '"':
            i += 1
            while i < n and text[i] != '"':
                i += 2 if text[i] == "\\" else 1
        elif text[i:i + 2] == "//":
            j = text.find("\n", i)
            i = n if j < 0 else j
        elif text[i:i + 2] == "/*":
            j = text.find("*/", i)
            i = n if j < 0 else j + 2
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def node_span(text, pattern):
    m = re.search(pattern, text)
    if not m:
        return None
    open_idx = text.find("{", m.end())
    if open_idx < 0:
        return None
    end = brace_match(text, open_idx)
    return m.start(), end, text[m.start():end]


def parse_ints(body):
    out = []
    for tok in re.findall(r"0x[0-9a-fA-F]+|\bZero\b|\bOne\b|\d+", body):
        out.append(0 if tok == "Zero" else 1 if tok == "One" else int(tok, 0))
    return out


def dod_ids(clean_gpu0):
    """(count_declared, [ids]) for first Name(_DOD, Package(N){...})."""
    m = re.search(r"Name\s*\(\s*_DOD\s*,\s*Package\s*\(\s*(0x[0-9a-fA-F]+|\d+)\s*\)\s*\{([^}]*)\}", clean_gpu0, re.S)
    if not m:
        return None, []
    return int(m.group(1), 0), parse_ints(m.group(2))


def decode(v):
    return (f"0x{v:08X} bit31(scheme)={(v >> 31) & 1} bit17(depend_on_vga)={(v >> 17) & 1} "
            f"bit16(bios_detect)={(v >> 16) & 1} bits18-20(pipe)={(v >> 18) & 7} "
            f"bits12-15(vendor)={(v >> 12) & 0xF} bits8-11(type)={(v >> 8) & 0xF} "
            f"bits4-7(port)={(v >> 4) & 0xF} bits0-3(index)={v & 0xF} low16=0x{v & 0xFFFF:04X}")


def ensure_sisters(surya_path, a52q_path):
    if surya_path.exists() and a52q_path.exists():
        return True
    info("sister DSDTs missing; cloning Silicium-ACPI into tmp/phase-dod/")
    if not shutil.which("git"):
        return False
    CLONE_DIR.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["git", "clone", "--depth", "1",
                        "https://github.com/Project-Silicium/Silicium-ACPI",
                        str(CLONE_DIR)], capture_output=True, text=True, timeout=600)
    print((r.stdout or "")[-500:] + (r.stderr or "")[-500:])
    subprocess.run(["git", "-C", str(CLONE_DIR), "checkout", SISTER_COMMIT],
                   capture_output=True, text=True, timeout=300)
    return surya_path.exists() and a52q_path.exists()


def run_iasl(iasl, dsl_path, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl_path)],
                       capture_output=True, text=True, timeout=300)
    return (r.stdout or "") + (r.stderr or ""), r.returncode


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        return tuple(int(x) for x in m.groups())
    return (len(re.findall(r"^Error", out, re.M)), len(re.findall(r"^Warning", out, re.M)),
            len(re.findall(r"^Remark", out, re.M)))


def apply_patch(base_text, patch_path, root_dir):
    dest_dir = root_dir / "acpi" / "perfect2"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "a71-perfect2.dsl"
    dest.write_text(base_text)
    r = subprocess.run(["patch", "-p1", "--batch", "-d", str(root_dir),
                        "-i", str(patch_path.resolve())],
                       capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        info(f"patch failed rc={r.returncode}: {(r.stdout or '')[-800:]} {(r.stderr or '')[-800:]}")
        return None
    return dest.read_text(errors="replace")


def eval_perfect2(text, sister_ids, negative=True):
    """Violations for a perfect2-shaped text (empty = ok)."""
    bad = []
    clean = blank_comments(text)
    if len(re.findall(r"\bDevice\s*\(\s*GPU0\s*\)", clean)) != 1:
        bad.append("gpu0-count!=1")
    span = node_span(clean, r"Device\s*\(\s*GPU0\s*\)")
    if span is None:
        bad.append("gpu0-span-missing")
        return bad
    g = span[2]
    if not re.search(r"Memory32Fixed\s*\(\s*ReadWrite\s*,\s*0x0AE00000\s*,\s*0x00151000", g):
        bad.append("gpu0-crs-window-missing")
    if not re.search(r"Interrupt\s*\([^)]*\)\s*\{\s*0x73\s*\}", g, re.S):
        bad.append("gpu0-crs-irq-0x73-missing")
    if "_DOS" in g:
        bad.append("gpu0-has-dos")
    declared, ids = dod_ids(g)
    if declared is None:
        bad.append("gpu0-dod-missing")
    else:
        if declared != len(ids):
            bad.append(f"dod-declared-count-mismatch declared={declared} parsed={len(ids)}")
        for v in ids:
            if v not in sister_ids and v != 0:
                bad.append(f"dod-id-not-in-sister-set 0x{v:08X}")
        if negative and ids != [0]:
            bad.append(f"dod-not-zero-stub ids={[hex(x) for x in ids]}")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dtsi", type=Path, default=DEFAULT_DTSI)
    ap.add_argument("--a71dts", type=Path, default=DEFAULT_A71DTS)
    ap.add_argument("--perfect2", type=Path, default=ROOT / "acpi/perfect2/a71-perfect2.dsl")
    ap.add_argument("--merged2", type=Path, default=ROOT / "acpi/merged2/a71-merged2.dsl")
    ap.add_argument("--patch", type=Path, default=ROOT / "patches/gpu0-dod-complete.patch")
    ap.add_argument("--surya", type=Path, default=CLONE_DIR / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
    ap.add_argument("--a52q", type=Path, default=CLONE_DIR / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl")
    args = ap.parse_args()

    for p in (args.dtsi, args.a71dts, args.perfect2, args.merged2, args.patch):
        if not p.exists():
            print(f"FAIL missing-input {p}")
            return 1
    if not ensure_sisters(args.surya, args.a52q):
        print("FAIL sister-dsdt-not-available (clone failed; see above)")
        return 1
    for tool in ("iasl", "patch"):
        if not shutil.which(tool):
            print(f"FAIL tool-not-found {tool}")
            return 1

    # ---------- 1. sisters ----------
    sister_ids = set()
    for label, path in (("surya", args.surya), ("a52q", args.a52q)):
        text = path.read_text(errors="replace")
        clean_all = blank_comments(text)
        gspan = node_span(clean_all, r"Device\s*\(\s*GPU0\s*\)")
        check(f"sister-{label}-gpu0-found", gspan is not None)
        if gspan is None:
            continue
        g = gspan[2]
        declared, ids = dod_ids(g)
        sister_ids |= set(ids)
        check(f"sister-{label}-dod-exactly-0x24321",
              declared == 1 and ids == [SISTER_ID],
              f"declared={declared} ids={[hex(x) for x in ids]}")
        info(f"sister-{label} decode: {decode(ids[0]) if ids else 'none'} "
             f"(bit31=0 => spec scheme NOT claimed; MS: vendor-specific bits15:0)")
        check(f"sister-{label}-dod-id-is-avs0-adr",
              bool(re.search(r"Device\s*\(\s*AVS0\s*\)", g))
              and bool(re.search(r"_ADR\s*,\s*0x0*24321\b", g)))
        raw_span = text[gspan[0]:gspan[1]]
        check(f"sister-{label}-avs0-is-camera-avstream",
              "AVStream" in raw_span and "Camera" in raw_span and "CHILDDEV" in raw_span)
        mspan = node_span(g, r"Device\s*\(\s*MON0\s*\)")
        check(f"sister-{label}-mon0-adr-zero-not-in-dod",
              mspan is not None and bool(re.search(r"Return\s*\(\s*Zero\s*\)", mspan[2]))
              and 0 not in ids)
        check(f"sister-{label}-no-dos-filewide", "_DOS" not in clean_all,
              f"count={clean_all.count('_DOS')}")
        devs = re.findall(r"Device\s*\(\s*(\w+)", g)
        check(f"sister-{label}-gpu0-children-mon0+avs0-only",
              devs == ["GPU0", "MON0", "AVS0"], f"devices={devs}")
    check("sister-id-set-exactly-{0x24321}", sister_ids == {SISTER_ID},
          f"set={[hex(x) for x in sorted(sister_ids)]}")
    info(f"sister _DOD decode of 0x{SISTER_ID:05X}: {decode(SISTER_ID)}")

    # ---------- 2. perfect2 + merged2 base ----------
    base_text = args.perfect2.read_text(errors="replace")
    for label, path in (("perfect2", args.perfect2), ("merged2", args.merged2)):
        t = path.read_text(errors="replace")
        bad = eval_perfect2(t, sister_ids, negative=True)
        check(f"base-{label}-dod-stub-zero-crs-intact", not bad, f"violations={bad}")
        _, ids = dod_ids(node_span(blank_comments(t), r"Device\s*\(\s*GPU0\s*\)")[2])
        info(f"base-{label} _DOD ids={[hex(x) for x in ids]}")

    # ---------- 3. DT panel/DP trace ----------
    dtsi = args.dtsi.read_text(errors="replace")
    a71 = args.a71dts.read_text(errors="replace")
    dp_span = node_span(dtsi, r"displayport-controller@ae90000\b")
    check("dt-dtsi-sde-dp-disabled", dp_span is not None and 'status = "disabled"' in dp_span[2])
    check("dt-dtsi-no-dp-altmode-comment", "no DP alt-mode node on A71" in dtsi)
    check("dt-a71-usb2-only-high-speed", 'maximum-speed = "high-speed"' in a71)
    check("dt-a71-fsa4480-no-dp-comment", "no analog" in a71 and "DP use on A71" in a71
          and 'fsa4480@43' in a71)
    check("dt-a71-panel-cmd-mode-compatible",
          '"samsung,s6e3fa9-amb667um06"' in a71 and "reg = <0>" in a71)
    info(f"dt-a71 'edid' occurrences={a71.lower().count('edid')} (cmd-mode DSI panel: no EDID expected)")

    # ---------- 4. apply patch to temp copy; patched assertions + iasl ----------
    SCRATCH.mkdir(parents=True, exist_ok=True)
    patched_text = apply_patch(base_text, args.patch, SCRATCH / "apply-root")
    check("patch-applies-cleanly", patched_text is not None)
    if patched_text is None:
        print(f"RESULT FAIL fails={fails}")
        return 1
    patched_path = SCRATCH / "patched.dsl"
    patched_path.write_text(patched_text)
    bad = eval_perfect2(patched_text, sister_ids, negative=True)
    check("patched-dod-negative-stub-ids-subset-sister-union-0", not bad, f"violations={bad}")
    check("patched-comment-cites-dod-audit",
          "DOD-AUDIT.md" in patched_text and "Keep Zero (not 0x24321)" in patched_text)
    check("patched-stub-line-unchanged",
          "Name (_DOD, Package (0x01) { Zero })" in patched_text)

    iasl = shutil.which("iasl")
    base_copy = SCRATCH / "base-alone.dsl"
    base_copy.write_text(base_text)
    out_base, _ = run_iasl(iasl, base_copy, SCRATCH / "base-alone")
    out_pat, rc_pat = run_iasl(iasl, patched_path, SCRATCH / "patched-alone")
    e_base, w_base, r_base = iasl_counts(out_base)
    e_pat, w_pat, r_pat = iasl_counts(out_pat)
    info(f"iasl base-alone    errors={e_base} warnings={w_base} remarks={r_base}")
    info(f"iasl patched-alone errors={e_pat} warnings={w_pat} remarks={r_pat} rc={rc_pat}")
    if e_pat:
        print(out_pat[-3000:])
    check("iasl-patched-0-errors", e_pat == 0 and rc_pat == 0, f"errors={e_pat}")
    check("iasl-base-0-errors", e_base == 0, f"errors={e_base}")
    check("iasl-no-new-warnings-vs-base", w_pat <= w_base, f"patched={w_pat} base={w_base}")
    check("aml-produced-patched", (SCRATCH / "patched-alone.aml").exists())

    # ---------- 5. seed: flip one bit of sister ID in tmp copy -> must FAIL ----------
    seeded = patched_text.replace("Name (_DOD, Package (0x01) { Zero })",
                                  "Name (_DOD, Package (0x01) { 0x00024322 })", 1)
    check("seed-differs-one-bit", seeded != patched_text and "0x00024322" in seeded)
    seed_path = SCRATCH / "seeded.dsl"
    seed_path.write_text(seeded)
    seed_bad = eval_perfect2(seeded, sister_ids, negative=True)
    info(f"seed (0x24321 bit0 flipped -> 0x24322) violations={seed_bad}")
    check("seed-id-not-in-sister-set-rejected",
          any("dod-id-not-in-sister-set" in b for b in seed_bad), f"hits={seed_bad}")

    print(f"RESULT {'FAIL' if fails else 'PASS'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
