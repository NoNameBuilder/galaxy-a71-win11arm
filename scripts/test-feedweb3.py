#!/usr/bin/env python3
"""FEEDWEB3 harness (stdlib only, bounded reads; seed writes tmp copy).

Asserts audit tokens: 3 search queries verbatim, verdict GENERIC-ONLY,
3 fetch URLs, F1 devices-page sweet/SM7150 row, F2 -D placeholder lines +
UNIXNU_DEVICE sentence, F3 devices.toml sweet/gta4l lines, revision-hash
a71 example, absent tokens, section 6 disentangled hits, sibling snapshots.
--seed: flip verdict GENERIC-ONLY -> A71-REPO-FOUND in tmp audit copy
under tmp/phase-feedweb3/; must FAIL rc1, production audit untouched
(sha before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-feedweb3"
AUDIT = ROOT / "FEEDWEB3-AUDIT.md"
VERDICT = "GENERIC-ONLY"


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    for tok in (
        "UniXNU a71 device github",
        "UniXNU devices.toml device repository",
        "NoNameBuilder UniXNU a71 SM-A715F",
        f"FEEDWEB3_VERDICT={VERDICT}",
        VERDICT,
        "https://unixnu.com/devices/",
        "https://raw.githubusercontent.com/UniXNU/UniXNU/main/docs/building.md",
        "https://raw.githubusercontent.com/UniXNU/UniXNU/main/devices.toml",
        "https://unixnu.com/porting/device-repository",
        "Find device documentation and porting records by codename.",
        "UniXNU/UniXNU-sheng",
        "sweet | SM7150 | 2",
        "DEVICE_REPOSITORY=https://github.com/your-org/UniXNU-myboard",
        'git clone --recurse-submodules "$DEVICE_REPOSITORY" UniXNU-device',
        './unixnu defconfig "$DEFCONFIG" -D ../UniXNU-device',
        "./unixnu defconfig <name> -D ../UniXNU-<device>",
        './unixnu defconfig bootstrap_defconfig -D "$DEVICE_DIR"',
        "`-D DIR` | Device repository. Remembered after the first use.",
        "The environment variables `UNIXNU_DEVICE`, `UNIXNU_OUT`, `UNIXNU_UEFI`, `UNIXNU_EDK2`, `UNIXNU_KERNELCACHE`, `UNIXNU_DTB`, `UNIXNU_IPSW`, `UNIXNU_UNIQUE_CHIP_ID` and `JOBS` supply the same values.",
        'schema_version = 2',
        'name = "sweet"',
        'repository = "CrackerCat/UniXNU-sweet"',
        'title = "Redmi Note 10 Pro (sweet)"',
        'soc = "SM7150"',
        'name = "sweet-zeroninevibedslop"',
        'repository = "zeroninevibedslop/UniXNU-sweet"',
        'name = "gta4l"',
        'repository = "NoNameBuilder/UniXNU-gta4l"',
        'title = "Samsung Galaxy Tab A7 10.4 (gta4l)"',
        'soc = "SM6115"',
        'revision = "65ac5fa6d0c370661187770e2a71dbb4209c2104"',
        'No `name = "a71"` entry',
        "a71-repo-absent-in-fetched-pages",
        "no-a71-D-value-in-fetched-pages",
        "samsung-sm6150-devs/android_device_samsung_a71",
        "rvbeakz/AxionAOSP-OTA",
        "| **Galaxy A71 4G** | `a71` |",
        "SM7150-AA Snapdragon 730",
        "SM-A715F",
        "DEVICE-LIST-ONLY",
        "devices-dir-absent",
        "arg-form-absent-in-fetched-pages",
        "pass -D DIR (or set UNIXNU_DEVICE)",
        "`devices.toml`",
        "`examples/device`",
        "STOP-NEGATIVE-NO-A71-DEVICE-TOKEN",
        "FETCH_ATTEMPT=0",
        "FEEDTOML-AUDIT.md` ABSENT",
        "FEEDTOML_VERDICT=A71-ABSENT",
        "tmp/phase-feedtoml/",
        "This lane proposes evidence only; coordinator decides use.",
        "No clone/fetch",
    ):
        chk(tok in text, f"audit missing token {tok!r}")
    chk(text.count("FEEDWEB3_VERDICT=") == 2, "verdict token count != 2")
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace(VERDICT, "A71-REPO-FOUND")
        flipped = seed_text != text and VERDICT not in seed_text
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else [
                f"seed flip {VERDICT}->A71-REPO-FOUND did not apply"]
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
    print("PASS: 3 queries verbatim, verdict GENERIC-ONLY, 3 fetch URLs, "
          "F1 sweet SM7150 row, F2 generic -D placeholders, F3 devices.toml "
          "sweet+gta4l lines, no a71 repo/-D value in fetched pages (scoped)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
