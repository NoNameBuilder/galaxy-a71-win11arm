#!/usr/bin/env python3
"""TASDEFAULTS harness (stdlib only).

Modes:
  clone   - patched tree in tmp/phase-tasdefaults/patched: gate
            define=1, post-gate write tokens (POWER_ACTIVE unmute
            in tas256x_set_power_up, amp level 0x20, DVC write
            present but gated before it), replay
            pristine -> draft -> mono -> ppc3 -> defaults rc0.
  static  - post-cleanup: token asserts on ppc3-fix + defaults-fix
            patch added lines + audit.
  --seed  - NEGATIVE verdict, so flip the gate token
            (TAS256X_A71_DISABLE_PPC3 1 -> 0) in a tmp copy
            (patched Device.c if present, else patch added lines);
            gate check must FAIL (exit 1).
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-tasdefaults"
PATCHED = SCRATCH / "patched"
DEV = PATCHED / "tas256X_win" / "Device.c"
PRISTINE = SCRATCH / "pristine"
AUDIT = ROOT / "acpi/TASDEFAULTS-AUDIT.md"
PPC3 = ROOT / "patches/tas256x-ppc3-fix.patch"
DEFAULTS = ROOT / "patches/tas256x-defaults-fix.patch"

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


def func_slice(func, text):
    m = re.search(re.escape(func), text)
    if not m:
        return ""
    # up to next top-level NTSTATUS/UINT8 function-ish marker, cap 4000
    tail = text[m.start():m.start() + 4000]
    nxt = tail.find("\nNTSTATUS ", 10)
    nxt2 = tail.find("\nUINT8 ", 10)
    ends = [x for x in (nxt, nxt2) if x > 0]
    return tail[:min(ends)] if ends else tail


def added_lines(patch):
    return "\n".join(l[1:] for l in patch.splitlines()
                     if l.startswith("+") and not l.startswith("+++"))


def static_checks():
    audit = AUDIT.read_text(errors="ignore")
    ppc3 = PPC3.read_text(errors="ignore")
    defaults = DEFAULTS.read_text(errors="ignore")
    ppc3_added = added_lines(ppc3)
    def_added = added_lines(defaults)
    check("audit NEGATIVE verdict", "NEGATIVE" in audit)
    check("audit unmute token OPERATIONALMODE10_ACTIVE",
          "OPERATIONALMODE10_ACTIVE" in audit)
    check("audit mainline real path",
          "linux-mainline/sound/soc/codecs/tas2562.c" in audit)
    check("audit mainline 10-entry table", "10 entries" in audit)
    check("audit DVC unity coef 0x40400000", "0x40400000" in audit)
    check("audit gated DVC -50 dB", "-50" in audit)
    check("audit IV slots disposition", "VSNS6/ISNS4" in audit)
    check("ppc3 patch gate define =1 in added lines", gate_ok(ppc3_added))
    check("defaults patch NEGATIVE comment-only",
          "NEGATIVE" in defaults and "NEGATIVE" in def_added)
    check("defaults patch cites unmute write",
          "OPERATIONALMODE10_ACTIVE" in def_added)
    check("defaults patch cites mainline DVC bytes",
          "0x40, 0x40, 0x00, 0x00" in def_added)
    check("defaults patch adds NO register-write code",
          all(t not in def_added for t in
              ("tas256x_reg_write(", "tas256x_reg_update_bits(",
               "tas256x_reg_bulk_write(", "tas256x_reg_write_shared(",
               "tas256x_reg_update_bits_shared(",
               "tas256x_reg_bulk_write_shared(")))
    check("defaults patch stacks after ppc3-fix",
          "tas256x-ppc3-fix.patch" in defaults)


def clone_checks():
    if not DEV.exists():
        print("SKIP clone checks (no scratch clone; static mode)")
        return
    text = DEV.read_text(errors="ignore")
    check("clone gate define =1 (gate_ok)", gate_ok(text))
    # post-gate unmute: POWER_ACTIVE in load_config, ACTIVE write in set_power_up
    lc = func_slice("tas256x_load_config(", text)
    check("clone load_config calls POWER_ACTIVE (post-gate unmute path)",
          "tas256x_set_power_state(pDevice, TAS256X_POWER_ACTIVE)" in lc)
    spu = func_slice("tas256x_set_power_up(", text)
    check("clone set_power_up writes OPERATIONALMODE10_ACTIVE",
          "TAS256X_POWERCONTROL_OPERATIONALMODE10_ACTIVE" in spu)
    check("clone IV-sense enable TRUE in power path",
          "tas256x_iv_sense_enable_set(pDevice, TRUE)" in text)
    check("clone amp level 0x20 still written (tas2562_specific path)",
          "tas256x_reg_write(SpbContext, TAS256X_PLAYBACKCONFIGURATIONREG0, 0x20)" in text)
    check("clone load_ctrl gated before playback volume (DVC)",
          gated_before("tas256x_load_ctrl_values", text,
                       "tas256x_update_playback_volume"))
    check("clone DVC_PCM write still present (gated, not deleted)",
          "TAS256X_DVC_PCM" in text and "dvc_pcm[tas256x_dvc_pcm]" in text)
    check("clone icn_data gated before bulk write",
          gated_before("tas256x_icn_data", text, "p_icn_threshold"))
    check("clone icn_config gated before reg write",
          gated_before("tas256x_icn_config", text, "TAS256X_REG(0, 253, 13)"))
    check("clone mono-fix 16,16 retained",
          "tas256x_set_bitwidth_slotwidth(pDevice, 16, 16)" in text)
    check("clone MONO_LEFT retained",
          "TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT" in text)


def clone_apply_check():
    if not PRISTINE.exists():
        print("SKIP clone apply (no scratch pristine; static mode)")
        return
    work = SCRATCH / "harness-apply"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(PRISTINE, work, ignore=shutil.ignore_patterns(".git"))
    for patch in [ROOT / "patches/tas256x-adapt-draft.patch",
                  ROOT / "patches/tas256x-mono-fix.patch",
                  PPC3, DEFAULTS]:
        r = subprocess.run(["patch", "-p1", "--batch", "-i", str(patch)],
                           cwd=work, capture_output=True, text=True)
        check(f"apply {patch.name} rc0", r.returncode == 0)
    text = (work / "tas256X_win/Device.c").read_text(errors="ignore")
    check("applied tree gate_ok", gate_ok(text))
    check("applied tree NEGATIVE comment present", "NEGATIVE" in text)
    check("applied tree unmute token present",
          "OPERATIONALMODE10_ACTIVE" in text)
    shutil.rmtree(work, ignore_errors=True)


def seed_base():
    if DEV.exists():
        return DEV.read_text(errors="ignore")
    return (added_lines(PPC3.read_text(errors="ignore")) + "\n"
            + added_lines(DEFAULTS.read_text(errors="ignore")))


def main():
    seed = "--seed" in sys.argv
    print(f"mode={'clone' if DEV.exists() else 'static'} seed={seed}")
    if seed:
        src = seed_base()
        tmp = SCRATCH / "seed-Device.c"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        seeded = src.replace("#define TAS256X_A71_DISABLE_PPC3 1",
                             "#define TAS256X_A71_DISABLE_PPC3 0")
        check("seed flip applied (gate 1->0)", seeded != src)
        tmp.write_text(seeded)
        check("seeded gate_ok must pass-check (expect FAIL)",
              gate_ok(tmp.read_text(errors="ignore")))
        tmp.unlink(missing_ok=True)
    else:
        static_checks()
        clone_checks()
        clone_apply_check()
        # in-memory seed self-check
        base = seed_base()
        flipped = base.replace("#define TAS256X_A71_DISABLE_PPC3 1",
                               "#define TAS256X_A71_DISABLE_PPC3 0")
        if flipped != base:
            check("seed detector (in-memory gate flip fails)",
                  not gate_ok(flipped))
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
