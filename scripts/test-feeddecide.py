#!/usr/bin/env python3
"""FEEDDECIDE harness: tokens in FEEDDECIDE-AUDIT.md + config FROM line.

--seed flips 89034cbb -> 89034cbX in a tmp audit copy; seeded verify
must FAIL rc1, production audit untouched (sha before/after), seed
copy + scratch dir removed.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT = ROOT / "FEEDDECIDE-AUDIT.md"
ENV = ROOT / "config/a71.env"
SCRATCH = ROOT / "tmp/phase-feeddecide"
SEED = SCRATCH / "seed-audit.md"

TOKENS = [
    "89034cbb",
    "8f10084c",
    "OPTION A",
    "OPTION B",
    "OPTION C",
    "FEEDHASH_VERDICT=HASH-EXPLAINED",
    'sha1("https://github.com/microsoft/mu_basecore.git\\ncfb93724a06ff86ff5ba971413368a7809ee42a5")[:8]=8f10084c',
    'sha1("https://github.com/microsoft/mu_basecore.git\\nrelease/202608")[:8]=89034cbb',
    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
    "mu_basecore-89034cbb",
    "mu_basecore-8f10084c` ABSENT",
    "BaseTools/BinWrappers/PosixLike/GenFw",
    "Trying to apply common rule",
    "Packing binaries from inf file",
    "is not same with file type",
    "2055ecdee465e3e4",
    "MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c",
    "MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb",
    "ln -s /home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c",
    "90 matching lines in 46 files",
    "G0–G10",
]


def verify(text):
    return [t for t in TOKENS if t not in text]


def main():
    seed_mode = "--seed" in sys.argv[1:]
    text = AUDIT.read_text(errors="ignore")
    fails = verify(text)
    env_ok = ENV.is_file() and (
        "MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c"
        in ENV.read_text(errors="ignore")
    )
    if not seed_mode:
        if fails or not env_ok:
            print(f"FAIL missing={[t[:40] for t in fails]} config_from_ok={env_ok}")
            return 1
        print("PASS 89034cbb+8f10084c/OPTION A/OPTION B/census/config-from ok")
        return 0

    before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
    SCRATCH.mkdir(parents=True, exist_ok=True)
    SEED.write_text(text.replace("89034cbb", "89034cbX"))
    seeded_fails = verify(SEED.read_text(errors="ignore"))
    after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
    SEED.unlink(missing_ok=True)
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    untouched = before == after and not SEED.exists()
    if seeded_fails and untouched:
        print(f"FAIL rc1 expected: seeded missing={len(seeded_fails)} untouched={untouched}")
        return 1
    print(f"FAIL seed did not fail as required: seeded_fails={seeded_fails} untouched={untouched}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
