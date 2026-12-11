#!/usr/bin/env python3
"""Stdlib harness for TEST-GUIDE.md (lane DN).

Asserts: every host-side file path referenced in the guide exists;
fastboot/adb carry an install source; safety blocks present (unlock
wipe, no-flash, backup); release asset names match the RELEASE-AUDIT.md
asset table; WinPE link present iff present in WINPE-AUDIT.md (DC lane
snapshot rule — if the audit is absent the guide must mark WinPE PENDING).

Usage: python3 scripts/test-testguide.py [--guide PATH] [--seed]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (guide/audit missing).
Seed: copies the guide to tmp/phase-testguide/, replaces the required
path out/Mu-a71-boot.img with a nonexistent name -> path assert FAILs.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []


def check(label, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + label + ((" :: " + detail) if detail and not cond else ""))
    if not cond:
        FAILURES.append(label)


def path_tokens(text):
    toks = set()
    for pat in (r"out/[\w.\-]+", r"scripts/[\w.\-]+", r"patches/[\w.\-]+",
                r"/home/[\w.\-/]+", r"\b[\w\-]+\.md\b", r"\bSHA256SUMS\.txt\b"):
        toks.update(re.findall(pat, text))
    return sorted(toks)


def run_checks(text, tag):
    # 1. every referenced host-side path exists
    for tok in path_tokens(text):
        p = pathlib.Path(tok) if tok.startswith("/") else ROOT / tok
        check(f"[{tag}] referenced path exists: {tok}", p.exists())

    # 2. command programs noted with install source
    check(f"[{tag}] fastboot install source (platform-tools URL)",
          "fastboot" in text and "developer.android.com/tools/releases/platform-tools" in text)
    check(f"[{tag}] adb install source noted", "adb" in text and "platform-tools" in text)
    check(f"[{tag}] tool version checks present",
          "fastboot --version" in text and "adb --version" in text)

    # 3. safety blocks
    check(f"[{tag}] unlock-wipe warning", "Unlocking the bootloader wipes" in text)
    check(f"[{tag}] Knox fuse warning", "Knox" in text and "permanently" in text)
    check(f"[{tag}] no-flash warning", "Do not flash" in text and "fastboot boot" in text)
    check(f"[{tag}] backup warning", "Back up everything" in text)

    # 4. release assets vs RELEASE-AUDIT.md table
    audit = ROOT / "RELEASE-AUDIT.md"
    check(f"[{tag}] RELEASE-AUDIT.md present", audit.exists())
    if audit.exists():
        table = re.findall(r"^\| `([\w.\-]+)` \| \d+", audit.read_text(), re.M)
        check(f"[{tag}] asset table parsed (>=2 assets)", len(table) >= 2, str(table))
        for name in table:
            check(f"[{tag}] guide names release asset {name}", name in text)
            loc = ROOT / name if name == "SHA256SUMS.txt" else ROOT / "out" / name
            check(f"[{tag}] release asset on host: {loc.relative_to(ROOT)}", loc.exists())

    # 5. WinPE snapshot rule: link iff in DC audit; snapshot basis stated
    check(f"[{tag}] snapshot basis stated (WINPE-AUDIT.md)", "WINPE-AUDIT.md" in text)
    winpe = ROOT / "WINPE-AUDIT.md"
    if winpe.exists():
        links = set(re.findall(r"https://drive\.google\.com/drive/folders/[\w\-]+", winpe.read_text()))
        check(f"[{tag}] DC audit carries WinPE link", bool(links), "none found in WINPE-AUDIT.md")
        for link in links:
            check(f"[{tag}] guide WinPE link matches DC audit", link in text, link)
    else:
        check(f"[{tag}] WINPE-AUDIT absent -> guide marks WinPE PENDING",
              "PENDING" in text and "drive.google.com" not in text)

    # 6. required content anchors
    for label, needle in [
        ("exact variant SM-A715F", "SM-A715F"),
        ("SM-A716 excluded", "SM-A716"),
        ("A71KeysDxe Power=Enter verified", "Power ="),
        ("VolUp previous / VolDown next", "Volume Up = previous" and "Volume Down = next entry"),
        ("black-screen recovery VolDown+Power", "Volume Down + Power"),
        ("stock FW DXB1 basis", "DXB1"),
        ("report-back: photo", "photo of the phone screen"),
        ("report-back: exact output", "exact command output lines"),
        ("Step1 temp boot command", "fastboot boot out/Mu-a71-boot.img"),
        ("Step2 pe partition warning", "mkpart pe fat32"),
        ("Step3 blockers: UFS", "UFS storage driver"),
        ("Step3 blockers: touch absent", "Touch driver: absent"),
    ]:
        check(f"[{tag}] contains: {label}", needle in text, needle)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--guide", default=str(ROOT / "TEST-GUIDE.md"))
    ap.add_argument("--seed", action="store_true",
                    help="seed: corrupt a required path in a tmp guide copy -> expect FAIL")
    a = ap.parse_args()
    guide = pathlib.Path(a.guide)
    if not guide.exists():
        print(f"BLOCKED guide missing: {guide}")
        return 2
    text = guide.read_text()
    if a.seed:
        scratch = ROOT / "tmp" / "phase-testguide"
        scratch.mkdir(parents=True, exist_ok=True)
        seed = scratch / "TEST-GUIDE-seed.md"
        needle = "out/Mu-a71-boot.img"
        if needle not in text:
            print(f"BLOCKED seed needle not in guide: {needle}")
            return 2
        seed.write_text(text.replace(needle, "out/Mu-a71-boot-MISSING.img"))
        print(f"seed: {guide} -> {seed} (path {needle} corrupted)")
        run_checks(seed.read_text(), "seed")
        print("RESULT " + ("FAIL (seed, expected)" if FAILURES else "PASS (seed UNEXPECTED)"))
        return 1 if FAILURES else 0
    run_checks(text, "guide")
    print("RESULT " + ("PASS" if not FAILURES else "FAIL"))
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
