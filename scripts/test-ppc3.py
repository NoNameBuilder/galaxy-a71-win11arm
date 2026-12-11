#!/usr/bin/env python3
"""PPC3 harness (stdlib only).

Modes:
  live(clone) - patched tree in tmp/phase-ppc3/tas256x_win: gate define=1,
                three gated functions (gate before first bulk write),
                PPC3 values/tables still present (gated, not deleted),
                replay pristine -> draft -> mono -> ppc3 apply rc0.
  static      - post-cleanup: token asserts on patch added lines + audit.
  --seed      - flip TAS256X_A71_DISABLE_PPC3 1 -> 0 in a tmp copy
                (patched Device.c if present, else patch text);
                gate check must FAIL (exit 1).
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-ppc3"
CLONE = SCRATCH / "tas256x_win"
DEV = CLONE / "tas256X_win" / "Device.c"
HDR = CLONE / "tas256X_win" / "tas256x.h"
AUDIT = ROOT / "acpi/PPC3-AUDIT.md"
PPC3 = ROOT / "patches/tas256x-ppc3-fix.patch"

failures = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def gate_ok(text):
    return (re.search(r"#define TAS256X_A71_DISABLE_PPC3 1\b", text) is not None
            and text.count("#if TAS256X_A71_DISABLE_PPC3") >= 3
            and "#define TAS256X_A71_DISABLE_PPC3 0" not in text)


def gated_before(func, text, needle):
    m = re.search(re.escape(func), text)
    if not m:
        return False
    tail = text[m.start():]
    g = tail.find("#if TAS256X_A71_DISABLE_PPC3")
    n = tail.find(needle)
    return g != -1 and n != -1 and g < n


def added_lines(patch):
    return "\n".join(l[1:] for l in patch.splitlines()
                     if l.startswith("+") and not l.startswith("+++"))


def static_checks():
    audit = AUDIT.read_text(errors="ignore")
    patch = PPC3.read_text(errors="ignore")
    added = added_lines(patch)
    check("audit verdict token DISABLE_PPC3", "TAS256X_A71_DISABLE_PPC3" in audit)
    check("audit provenance POCO X3", "POCO X3" in audit)
    check("audit option A verdict", "Option A" in audit)
    check("audit stacking draft-mono-ppc3",
          "draft" in audit and "mono-fix" in audit and "ppc3-fix" in audit)
    check("patch gate define =1 in added lines", gate_ok(added))
    check("patch gates load_ctrl_values",
          "miatoll PPC3 ctrl values gated off" in added)
    check("patch gates icn_data", "miatoll ICN tables gated off" in added)
    check("patch gates icn_config", "miatoll ICN config gated off" in added)
    check("patch header stacks after mono-fix", "tas256x-mono-fix.patch" in patch)
    check("no invented linux reg-default table in added lines",
          "TAS2562_PWR_CTRL, 0x0e" not in added and "reg_defaults[]" not in added)


def clone_checks():
    if not DEV.exists():
        print("SKIP clone checks (no scratch clone; static mode)")
        return
    text = DEV.read_text(errors="ignore")
    hdr = HDR.read_text(errors="ignore") if HDR.exists() else ""
    check("clone gate define =1 (gate_ok)", gate_ok(text))
    check("clone load_ctrl gated before playback volume",
          gated_before("tas256x_load_ctrl_values", text,
                       "tas256x_update_playback_volume"))
    check("clone icn_data gated before bulk write",
          gated_before("tas256x_icn_data", text, "p_icn_threshold"))
    check("clone icn_config gated before reg write",
          gated_before("tas256x_icn_config", text, "TAS256X_REG(0, 253, 13)"))
    check("clone still has dvc_pcm[57][4] table (gated not deleted)",
          "dvc_pcm[57][4]" in text)
    check("clone still has bsd_thd/bop_thd tables",
          "bsd_thd[16][4]" in text and "bop_thd[16][4]" in text)
    n = len(re.findall(r"#define tas256[x24]_[A-Za-z0-9_]+\s", hdr))
    check(f"clone tas256x.h PPC3-ish defines present count>=31 (n={n})", n >= 31)
    check("clone mono-fix 16,16 retained",
          "tas256x_set_bitwidth_slotwidth(pDevice, 16, 16)" in text)
    check("clone MONO_LEFT retained",
          "TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT" in text)


def clone_apply_check():
    if not (CLONE / ".git").exists():
        print("SKIP clone apply (no scratch clone; static mode)")
        return
    work = SCRATCH / "harness-apply"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(CLONE, work, ignore=shutil.ignore_patterns(".git"))
    for f in ["tas256X_win/Device.c", "tas256X_win/tas256x.h"]:
        src = subprocess.run(["git", "-C", str(CLONE), "show", f"HEAD:{f}"],
                             capture_output=True)
        if src.returncode == 0:
            (work / f).write_bytes(src.stdout)
    for patch in [ROOT / "patches/tas256x-adapt-draft.patch",
                  ROOT / "patches/tas256x-mono-fix.patch", PPC3]:
        r = subprocess.run(["patch", "-p1", "--batch", "-i", str(patch)],
                           cwd=work, capture_output=True, text=True)
        check(f"apply {patch.name} rc0", r.returncode == 0)
    text = (work / "tas256X_win/Device.c").read_text(errors="ignore")
    check("applied tree gate_ok", gate_ok(text))
    shutil.rmtree(work, ignore_errors=True)


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'clone' if DEV.exists() else 'static'} seed={seed}")
    if seed:
        if DEV.exists():
            src = DEV.read_text(errors="ignore")
        else:
            src = added_lines(PPC3.read_text(errors="ignore"))
        tmp = SCRATCH / "seed-Device.c"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        seeded = src.replace("#define TAS256X_A71_DISABLE_PPC3 1",
                             "#define TAS256X_A71_DISABLE_PPC3 0")
        check("seed flip applied (1->0)", seeded != src)
        tmp.write_text(seeded)
        check("seeded gate_ok must pass-check (expect FAIL)", gate_ok(tmp.read_text(errors="ignore")))
        tmp.unlink(missing_ok=True)
    else:
        static_checks()
        clone_checks()
        clone_apply_check()
        # in-memory seed self-check
        base = DEV.read_text(errors="ignore") if DEV.exists() else added_lines(PPC3.read_text(errors="ignore"))
        flipped = base.replace("#define TAS256X_A71_DISABLE_PPC3 1",
                               "#define TAS256X_A71_DISABLE_PPC3 0")
        if flipped != base:
            check("seed detector (in-memory flip fails)", not gate_ok(flipped))
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
