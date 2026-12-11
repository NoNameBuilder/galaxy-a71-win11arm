#!/usr/bin/env python3
"""Q6AFE harness (stdlib only).

Modes:
  live    - A71 DT sources present: parse stock overlay + mainline DTS
            tokens; if scratch clone present, replay stacked patch apply.
  static  - post-cleanup fallback: token asserts on deliverable files.
  --seed  - flip ti,left-channel -> ti,right-channel in a tmp DT copy;
            slot check must FAIL (exit 1).
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-q6afe"
OVERLAY = pathlib.Path(
    "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/"
    "samsung/sm7150-sec-a71-eur-overlay-r07.dts")
A71DTS = pathlib.Path(
    "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/"
    "qcom/sm7150-samsung-a71.dts")
SM6150 = pathlib.Path(
    "/home/signalss/a71-mainline/linux-android/techpack/audio/asoc/sm6150.c")
AUDIT = ROOT / "acpi/Q6AFE-AUDIT.md"
DRAFT = ROOT / "patches/tas256x-adapt-draft.patch"
MONO = ROOT / "patches/tas256x-mono-fix.patch"
CLONE = SCRATCH / "tas256xwin"

failures = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def dt_slot_ok(text):
    """Slot verdict from a DT text blob: left-channel present, mono,
    port 0x1002, and no right-channel assignment."""
    node = re.search(r"tas2562@4c\s*\{(.*?)\};", text, re.S)
    if not node:
        return False
    body = node.group(1)
    return ("ti,left-channel" in body
            and "ti,right-channel" not in body
            and re.search(r"ti,channels\s*=\s*<(0x)?1>", body) is not None
            and "0x1002" in body)


def static_checks():
    audit = AUDIT.read_text(errors="ignore")
    draft = DRAFT.read_text(errors="ignore")
    mono = MONO.read_text(errors="ignore")
    check("audit verdict token MONO_LEFT", "MONO_LEFT" in audit)
    check("audit port token 0x1002", "0x1002" in audit)
    check("audit dai-link token SECONDARY_MI2S_RX",
          "SECONDARY_MI2S_RX" in audit)
    check("draft defines MONO_LEFT",
          "#define TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT" in draft)
    check("draft has no MONO_RIGHT define assignment",
          "TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_RIGHT" not in draft)
    added = [l[1:] for l in mono.splitlines() if l.startswith("+") and not l.startswith("+++")]
    check("mono-fix adds 16,16 call",
          any("tas256x_set_bitwidth_slotwidth(pDevice, 16, 16)" in l for l in added))
    removed = [l[1:] for l in mono.splitlines() if l.startswith("-") and not l.startswith("---")]
    check("mono-fix removes 24,16 call",
          any("tas256x_set_bitwidth_slotwidth(pDevice, 24, 16)" in l for l in removed))
    check("mono-fix does not touch rx cfg",
          "tas256x_update_rx_cfg" not in mono)


def live_checks():
    overlay = OVERLAY.read_text(errors="ignore")
    check("stock overlay slot verdict (left/mono/0x1002)", dt_slot_ok(overlay))
    check("stock overlay ti,port_id token", "ti,port_id = <0x1002>" in overlay)
    a71 = A71DTS.read_text(errors="ignore")
    check("mainline speaker link token", 'link-name = "Speaker Playback"' in a71)
    check("mainline cpu dai SECONDARY_MI2S_RX",
          "sound-dai = <&q6afedai SECONDARY_MI2S_RX>" in a71)
    check("mainline codec dai tas2562", "sound-dai = <&tas2562>" in a71)
    sm = SM6150.read_text(errors="ignore")
    check("sm6150 SEC_MI2S RX S16 48k default",
          "[SEC_MI2S]  = {SAMPLING_RATE_48KHZ, SNDRV_PCM_FORMAT_S16_LE, 2}" in sm)
    check("sm6150 tas codec link", '.codec_name     = "tas2562.24-004c"' in sm)


def clone_apply_check():
    if not (CLONE / ".git").exists():
        print("SKIP clone apply (no scratch clone; static mode)")
        return
    work = SCRATCH / "harness-apply"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(CLONE, work, ignore=shutil.ignore_patterns(".git"))
    subprocess.run(["git", "-C", str(CLONE), "checkout", "--", "."],
                   capture_output=True)
    # copytree ran before checkout in older flows; restore pristine explicitly
    for f in ["tas256X_win/Device.c", "tas256X_win/tas256x.h"]:
        src = subprocess.run(["git", "-C", str(CLONE), "show", f"HEAD:{f}"],
                             capture_output=True)
        if src.returncode == 0:
            (work / f).write_bytes(src.stdout)
    for patch in [DRAFT, MONO]:
        r = subprocess.run(["patch", "-p1", "--batch", "-i", str(patch)],
                           cwd=work, capture_output=True, text=True)
        check(f"apply {patch.name} rc0", r.returncode == 0)
    text = (work / "tas256X_win/Device.c").read_text(errors="ignore")
    check("applied tree has (16, 16)",
          "tas256x_set_bitwidth_slotwidth(pDevice, 16, 16)" in text)
    check("applied tree has no (24, 16)",
          "tas256x_set_bitwidth_slotwidth(pDevice, 24, 16)" not in text)
    check("applied tree keeps MONO_LEFT",
          "TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT" in text)
    shutil.rmtree(work, ignore_errors=True)


def main():
    seed = "--seed" in sys.argv
    live = OVERLAY.exists() and A71DTS.exists() and SM6150.exists()
    print(f"mode={'live' if live else 'static'} seed={seed}")
    if seed:
        src = OVERLAY.read_text(errors="ignore") if OVERLAY.exists() else ""
        tmp = SCRATCH / "seed-dt.dts"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        seeded = src.replace("ti,left-channel", "ti,right-channel")
        tmp.write_text(seeded)
        # seeded copy must FAIL the slot check -> normal check records failure
        check("seeded DT slot verdict (left-channel)",
              dt_slot_ok(tmp.read_text(errors="ignore")))
        tmp.unlink(missing_ok=True)
    else:
        static_checks()
        if live:
            live_checks()
            clone_apply_check()
            # in-memory seed self-check: flipped text must fail slot check
            flipped = OVERLAY.read_text(errors="ignore").replace(
                "ti,left-channel", "ti,right-channel")
            check("seed detector (in-memory flip fails)", not dt_slot_ok(flipped))
        else:
            print("static fallback: DT sources absent, embedded constants used")
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
