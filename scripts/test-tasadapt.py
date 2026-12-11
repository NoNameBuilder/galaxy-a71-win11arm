#!/usr/bin/env python3
r"""Phase-tasadapt harness (stdlib only): TAS2562 WoA adaptation draft proof.

Modes:
  1 live   patched tree under tmp/phase-tasadapt/patched/ (pre-cleanup):
           mono define + callsite, IV 12-bit at the iv_bitwidth_config
           site, restored CsAudio definitions, A71-TODO markers.
  2 static patched tree absent (post-cleanup): same tokens asserted on
           the added lines of patches/tas256x-adapt-draft.patch, plus
           removed-line inventory (exactly 2 removed lines: the old
           16-bit IV token line and the old rx-mode-3 callsite line).
  --seed   IV width flipped 12BITS -> 16BITS in a copy of the target
           (patched Device.c in mode 1, patch added lines in mode 2);
           the IV check must FAIL, so the harness exits 1. Default mode
           self-checks the same detector in memory.

Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-tasadapt.py [--seed]
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches/tas256x-adapt-draft.patch"
AUDIT = ROOT / "acpi/TASADAPT-AUDIT.md"
PATCHED_DEV = ROOT / "tmp/phase-tasadapt/patched/tas256X_win/Device.c"
PATCHED_HDR = ROOT / "tmp/phase-tasadapt/patched/tas256X_win/tas256x.h"
SEED = "--seed" in sys.argv

failures = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)
    return cond

def flip_iv(text):
    out = text.replace("IVLENCFG76_12BITS", "IVLENCFG76_16BITS")
    assert out != text, "seed flip found no IVLENCFG76_12BITS token"
    return out

def parse_patch(text):
    """Split unified diff into per-file added/removed line text."""
    added, removed, cur = [], [], None
    for line in text.splitlines():
        m = re.match(r"^\+\+\+ b/(.+)$", line)
        if m:
            cur = m.group(1)
            continue
        if line.startswith("+++") or line.startswith("---"):
            continue
        if cur and line.startswith("+"):
            added.append((cur, line[1:]))
        elif cur and line.startswith("-"):
            removed.append((cur, line[1:]))
    return added, removed

def iv_ok_live(dev_text):
    return ("IVLENCFG76_12BITS" in dev_text
            and "IVLENCFG76_16BITS" not in dev_text)

def iv_ok_static(added_text, removed_text):
    return ("IVLENCFG76_12BITS" in added_text
            and "IVLENCFG76_16BITS" in removed_text)

def main():
    for p, lbl in [(PATCH, "patch"), (AUDIT, "audit")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures[:6]}")
        return 1
    patch_text = PATCH.read_text(errors="ignore")
    check("DRAFT" in patch_text and "NOT BUILD-VERIFIED" in patch_text,
          "patch header: DRAFT / NOT BUILD-VERIFIED present")
    check("--- a/tas256X_win/Device.c" in patch_text
          and "--- a/tas256X_win/tas256x.h" in patch_text,
          "patch structure: Device.c + tas256x.h file hunks present")
    added, removed = parse_patch(patch_text)
    added_text = "\n".join(t for _, t in added)
    removed_text = "\n".join(t for _, t in removed)
    dev_added = "\n".join(t for f, t in added if f.endswith("Device.c"))
    hdr_added = "\n".join(t for f, t in added if f.endswith("tas256x.h"))
    # Anti-invention invariant: the draft changes exactly two old lines.
    check(len(removed) == 2,
          f"patch minimality: exactly 2 removed lines (got {len(removed)}: {removed_text.splitlines()})")

    live = PATCHED_DEV.is_file() and PATCHED_HDR.is_file()
    if live:
        dev = PATCHED_DEV.read_text(errors="ignore")
        hdr = PATCHED_HDR.read_text(errors="ignore")
        print(f"INFO mode=1 live patched tree {PATCHED_DEV.parent.parent}")
        target, target_hdr = dev, hdr
        if SEED:
            target = flip_iv(dev)
            print("INFO seed mode: IVLENCFG76_12BITS flipped to 16BITS in patched Device.c copy")
        # (b) mono
        check("#define TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT" in target,
              "mono define: TAS256X_A71_SINGLE_RX_CFG = TAS256X_RX_CFG_MONO_LEFT")
        check("tas256x_update_rx_cfg(&pDevice->SpbContextA, TAS256X_A71_SINGLE_RX_CFG)" in target,
              "mono callsite: single-speaker branch uses TAS256X_A71_SINGLE_RX_CFG")
        check("tas256x_update_rx_cfg(&pDevice->SpbContextA, 3)" not in target,
              "mono callsite: old STEREO_DOWNMIX(3) single call gone")
        check("0x1002" in target and "SECONDARY MI2S" in target,
              "mono evidence: SECONDARY MI2S port 0x1002 cited at define")
        # (c) IV width
        check(iv_ok_live(target),
              "IV12: IVLENCFG76_12BITS present and IVLENCFG76_16BITS absent in patched Device.c")
        # (a) CsAudio restored definitions (not just references)
        check(re.search(r"VOID\s+CSAudioRegisterEndpoint\s*\(", target) is not None,
              "CsAudio: CSAudioRegisterEndpoint definition present")
        check(re.search(r"VOID\s+CsAudioCallbackFunction\s*\(", target) is not None,
              "CsAudio: CsAudioCallbackFunction definition present")
        check("tas256x_set_power_state(pDevice, TAS256X_POWER_MUTE)" in target
              and "tas256x_set_power_state(pDevice, TAS256X_POWER_ACTIVE)" in target
              and "tas256x_load_config(pDevice)" in target
              and "TAS RELOAD" in target,
              "CsAudio wiring: Stop->MUTE, Start muted->ACTIVE, Start shutdown->load_config reload")
        check("ExNotifyCallback(pDevice->CSAudioAPICallback" in target,
              "CsAudio wiring: ExNotifyCallback registration notify present")
        # (d) TODO markers, no invented values (removed-line count checked above from patch)
        both = target + "\n" + target_hdr
        check(both.count("A71-TODO") >= 4,
              f"A71-TODO markers >=4 in patched tree (got {both.count('A71-TODO')})")
        check("Speaker_cal.acdb" in both and "24-bit" in both,
              "TODO sites marked: PPC3 calibration (Speaker_cal.acdb) + 24-bit format")
        if not SEED:
            check(not iv_ok_live(flip_iv(dev)),
                  "seed self-check: IV12->16 flip in patched copy detected")
    else:
        print("INFO mode=2 static from patch text (patched tree absent, post-cleanup)")
        atext = added_text
        if SEED:
            atext = flip_iv(added_text)
            print("INFO seed mode: IVLENCFG76_12BITS flipped to 16BITS in patch added lines")
        check("#define TAS256X_A71_SINGLE_RX_CFG TAS256X_RX_CFG_MONO_LEFT" in atext,
              "mono define (added): TAS256X_A71_SINGLE_RX_CFG = TAS256X_RX_CFG_MONO_LEFT")
        check("tas256x_update_rx_cfg(&pDevice->SpbContextA, TAS256X_A71_SINGLE_RX_CFG)" in atext,
              "mono callsite (added): single-speaker branch uses TAS256X_A71_SINGLE_RX_CFG")
        check("tas256x_update_rx_cfg(&pDevice->SpbContextA, 3)" in removed_text,
              "mono callsite (removed): old STEREO_DOWNMIX(3) single call removed")
        check("0x1002" in atext and "SECONDARY MI2S" in atext,
              "mono evidence: SECONDARY MI2S port 0x1002 cited at define")
        check(iv_ok_static(atext, removed_text),
              "IV12: added IVLENCFG76_12BITS replaces removed IVLENCFG76_16BITS line")
        check(re.search(r"VOID\s+CSAudioRegisterEndpoint\s*\(", dev_added) is not None,
              "CsAudio (added): CSAudioRegisterEndpoint definition present-or-restored")
        check(re.search(r"VOID\s+CsAudioCallbackFunction\s*\(", dev_added) is not None,
              "CsAudio (added): CsAudioCallbackFunction definition present-or-restored")
        check("tas256x_set_power_state(pDevice, TAS256X_POWER_MUTE)" in dev_added
              and "tas256x_load_config(pDevice)" in dev_added
              and "TAS RELOAD" in dev_added,
              "CsAudio wiring (added): Stop->MUTE and shutdown->load_config reload")
        check(added_text.count("A71-TODO") >= 4,
              f"A71-TODO markers >=4 in added lines (got {added_text.count('A71-TODO')})")
        check("Speaker_cal.acdb" in added_text and "24-bit" in added_text,
              "TODO sites marked (added): PPC3 calibration + 24-bit format")
        check(len(hdr_added) > 0 and "A71-TODO" in hdr_added,
              "TODO site (added): tas256x.h PPC3 defines block marked")
        if not SEED:
            check(not iv_ok_static(flip_iv(added_text), removed_text),
                  "seed self-check: IV12->16 flip in patch copy detected")

    md = AUDIT.read_text(errors="ignore")
    for needle in ["TASADAPT", "NOT BUILD-VERIFIED",
                   "f195c267f47cefc3c554bc14de00ee6f35b3f064",
                   "13ce3044512837cded656c3b67a15d1b34ec63bb",
                   "TAS256X", "MONO_LEFT", "IVLENCFG76_12BITS",
                   "0x1002", "Speaker_cal", "CsAudioCallbackFunction"]:
        check(needle in md, f"audit mentions {needle!r}")

    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures[:6]}")
        return 1
    print("RESULT PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
