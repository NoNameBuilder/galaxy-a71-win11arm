#!/usr/bin/env python3
"""FEEDWEB4 harness (stdlib only, bounded reads; seed writes tmp copy).

Asserts audit tokens: verdict SWEET-REPO-FOUND, sweet URL token, local
devices.toml sweet block L5113-L5124 (repository/revision/board, no
path/url field), secondary zeroninevibedslop entry, target_exists False,
3 fetch URLs + F3 404, F1 About/tree/README -D lines, F2 board.toml
quotes, feeds.toml ABSENT tokens, FEEDTOML2 caveat tokens, FEEDRESTORE4
spec + pre-gates.
--seed: flip verdict SWEET-REPO-FOUND -> NOT-FOUND in tmp audit copy
under tmp/phase-feedweb4/; must FAIL rc1, production audit untouched
(sha before/after), seed copy removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-feedweb4"
AUDIT = ROOT / "FEEDWEB4-AUDIT.md"
VERDICT = "SWEET-REPO-FOUND"
URL = "https://github.com/CrackerCat/UniXNU-sweet"


def verify(text):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    for tok in (
        f"FEEDWEB4_VERDICT={VERDICT}",
        VERDICT,
        URL,
        'repository = "CrackerCat/UniXNU-sweet"',
        'L5115: repository = "CrackerCat/UniXNU-sweet"',
        'L5114: name = "sweet"',
        'name = "sweet"',
        'title = "Redmi Note 10 Pro (sweet)"',
        'soc = "SM7150"',
        'L5120: soc = "SM7150"',
        "repository_id = 1427736295",
        'revision = "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e"',
        'L5123: revision = "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e"',
        'board = "sweet"',
        'L5124: board = "sweet"',
        "No `url` field and no `path` field",
        'name = "sweet-zeroninevibedslop"',
        'repository = "zeroninevibedslop/UniXNU-sweet"',
        "record_state = \"missing\"",
        "target_exists False",
        "/home/signalss/a71/UniXNU-sweet",
        "https://raw.githubusercontent.com/CrackerCat/UniXNU-sweet/main/board.toml",
        "https://raw.githubusercontent.com/CrackerCat/UniXNU-sweet/main/feeds.toml",
        "404 GET https://raw.githubusercontent.com/CrackerCat/UniXNU-sweet/main/feeds.toml",
        "StatusCode: non 2xx status code",
        "UniXNU device port for Redmi Note 10 Pro (sweet, SM7150 / Adreno 618). Bring-up in progress.",
        "[6 Commits](/CrackerCat/UniXNU-sweet/commits/main/)",
        '[board.toml](/CrackerCat/UniXNU-sweet/blob/main/board.toml "board.toml")',
        "feeds.toml ABSENT at root",
        "no `local.toml`",
        "# UniXNU on Redmi Note 10 Pro (sweet)",
        "## Device repository integration",
        "python3 ../UniXNU/unixnu defconfig sweet_defconfig -D . --out out/driver",
        "python3 ../UniXNU/unixnu status -D . --out out/driver",
        "`board.toml` intentionally omits those unqualified stages.",
        "# Platform-stage device port. Read NOTES.md before building a phone image.",
        "[board]",
        'description = "Xiaomi Redmi Note 10 Pro"',
        'kit = "sweet"',
        'defconfig = "sweet_defconfig"',
        "raise Error(f'{self.device} has no board.toml')",
        "('refer', 'edk2')",
        "feeds.py:57,60",
        "GENERIC-ONLY",
        "A71-ABSENT",
        "DEVICE-INDEPENDENT-FEED",
        "-D ../UniXNU-sweet",
        "./unixnu fetch -D ../UniXNU-sweet",
        "FEEDRESTORE4",
        "coordinator approves separately",
        "git clone https://github.com/CrackerCat/UniXNU-sweet /home/signalss/a71/UniXNU-sweet",
        "No clone this lane regardless",
        "`logs/phase-feedweb4-fetch.log`",
        "`logs/phase-feedweb4-diag.log`",
    ):
        chk(tok in text, f"audit missing token {tok!r}")
    chk(text.count("FEEDWEB4_VERDICT=") == 2, "verdict token count != 2")
    chk(URL in text, "sweet url token missing")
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
    print("PASS: verdict SWEET-REPO-FOUND, sweet url token, toml L5113-L5124 "
          "repository/revision/board (no path/url), F1 repo tree+README -D, "
          "F2 board.toml, feeds.toml ABSENT (F1+404), FEEDRESTORE4 spec")
    return 0


if __name__ == "__main__":
    sys.exit(main())
