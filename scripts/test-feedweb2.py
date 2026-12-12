#!/usr/bin/env python3
"""FEEDWEB2 harness (stdlib only, bounded reads; seed writes tmp copy).

Asserts audit tokens: 4 fetch URLs, verdict DEVICE-LIST-ONLY, devices entry
names devices.toml + examples/device, absent tokens (devices-dir-absent,
a71-entry-absent-in-fetched-listings, arg-form-absent-in-fetched-pages),
local -D DIR / UNIXNU_DEVICE quote, unixnu wrapper delegation, F2 + README
verbatim lines. --seed: flip verdict DEVICE-LIST-ONLY -> NOT-FOUND in tmp
audit copy under tmp/phase-feedweb2/; must FAIL rc1, production audit
untouched (sha before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-feedweb2"
AUDIT = ROOT / "FEEDWEB2-AUDIT.md"
VERDICT = "DEVICE-LIST-ONLY"


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    for tok in (
        "https://github.com/UniXNU/UniXNU",
        "https://github.com/UniXNU/UniXNU/tree/main/examples/device",
        "https://raw.githubusercontent.com/UniXNU/UniXNU/main/README.md",
        "https://raw.githubusercontent.com/UniXNU/UniXNU/main/unixnu",
        f"FEEDWEB2_VERDICT={VERDICT}",
        VERDICT,
        "`devices.toml`",
        "`examples/device`",
        "devices-dir-absent",
        "a71-entry-absent-in-fetched-listings",
        "arg-form-absent-in-fetched-pages",
        "`-D`/`UNIXNU_DEVICE` absent in fetched pages",
        "unixnu: no device repository: pass -D DIR (or set UNIXNU_DEVICE); it is remembered afterwards",
        "-D DIR (or set UNIXNU_DEVICE)",
        "from unixnu.cli import main",
        "main()",
        "Copy this directory to UniXNU-<device> and read AGENTS.md.",
        "python3 scripts/porting-record.py check --device ../UniXNU-example",
        "Update your device repository for shared SoC support and canonical component names.",
        "device repositories supply board configuration and hardware integration.",
        "Clone with `--recurse-submodules`.",
        "FEEDRESTORE2-AUDIT.md` ABSENT",
        "tmp/phase-feedrestore2/",
        "FEEDRESTORE-AUDIT.md",
        "FEEDWEB-AUDIT.md",
        "This lane proposes evidence only; FEEDRESTORE2/coordinator decides use.",
    ):
        chk(tok in text, f"audit missing token {tok!r}")
    chk(text.count("FEEDWEB2_VERDICT=") == 2, "verdict token count != 2")
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace(VERDICT, "NOT-FOUND")
        flipped = seed_text != text and VERDICT not in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else [
                f"seed flip {VERDICT}->NOT-FOUND did not apply"]
            after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if after != before:
                fails.append("production audit changed during seed")
            if fails:
                print(f"SEED FAIL as required ({len(fails)} failures):")
                for f in fails:
                    print(f"  FAIL {f}")
                return 1
            print("SEED UNEXPECTEDLY PASSED")
            return 2
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
    fails = verify(text)
    if fails:
        print(f"FAIL ({len(fails)} failures):")
        for f in fails:
            print(f"  FAIL {f}")
        return 1
    print("PASS: 4 fetch URLs, verdict DEVICE-LIST-ONLY, devices.toml + "
          "examples/device present, devices-dir + a71 + arg-form absent "
          "in fetched pages (scoped), local -D DIR quote recorded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
