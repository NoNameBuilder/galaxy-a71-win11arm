#!/usr/bin/env python3
"""test-photorec14.py — stdlib harness for PHOTOREC14-AUDIT.md.

Asserts PHOTOREC14-AUDIT.md tokens (PHOTO-CURRENT, OUTCOME-CURRENT,
SPEC-CURRENT, PRESENT (landed, 48 lines), BOOT-SIZE-NOT-FOUND,
MemoryBaseAddress=, Exception at, SEC era, DXE era, 47-line,
67108864, DEVSESS16 HEAD c10d4bc..., PHOTO sha 3ea90e22...,
HEAD 8f8701d..., boot12-fd12 img + 5b82dc20…ae5db15, r08rev/r11rev/
r09rev + 10cd638f…99dd0d) plus live checks: PHOTO == 48 lines + sha,
§1 PIT gate, §2 discriminators, §3/§4 FD2 A/B/C/D branches, §5
A2/A1a/A1b/B1/B2 + R08/R11/R09, fd12 absent in PHOTO + standalone
(A1) absent in §5 (gaps-not-stale), 67108864 absent in PHOTO,
OUTCOME 48-line token + R27 fd12, BISECT 3-FD12, OUTCOMERC7
OUTCOME-CURRENT, DEVSESS16 SPEC-CURRENT, PHOTOREC13 PHOTO-CURRENT.
--seed: copies PHOTOREC14-AUDIT.md to tmp/phase-photorec14/, flips
PHOTO-CURRENT -> PHOTO-STALE in copy, validates copy -> FAIL rc1
expected; production audit untouched; scratch self-cleaned every exit.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-photorec14"
AUDIT_PATH = ROOT / "PHOTOREC14-AUDIT.md"
PHOTO_PATH = ROOT / "PHOTO-INTAKE.md"
OUTCOME_PATH = ROOT / "OUTCOME-AUDIT.md"
OUTCOMERC7_PATH = ROOT / "OUTCOMERC7-AUDIT.md"
PHOTOREC13_PATH = ROOT / "PHOTOREC13-AUDIT.md"
DEVSESS16_PATH = ROOT / "DEVSESS16-AUDIT.md"
BISECT_PATH = ROOT / "BISECT-PROTOCOL.md"

AUDIT_TOKENS = [
    "PHOTO-CURRENT",
    "OUTCOME-CURRENT",
    "SPEC-CURRENT",
    "PRESENT (landed, 48 lines)",
    "BOOT-SIZE-NOT-FOUND",
    "MemoryBaseAddress=",
    "Exception at",
    "SEC era",
    "DXE era",
    "47-line",
    "67108864",
    "cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "cfdbd53",
    "9c3d5ffa410b84f2a90885fe2502bff4c666758b",
    "9c3d5ff",
    "091054c9523f6d7ae5a0162f50cc8c838f351d98",
    "091054c",
    "093a3aec29c966d0f660da13fcca2df228e27078",
    "093a3ae",
    "d658c63bb6397e1021b272e12fea61d62c19354b",
    "d658c63",
    "43107844183c2db253e5dc80dbba13461bbedc7f",
    "4310784",
    "ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a",
    "ee07a9b",
    "af53e403713e7e749e434890088656a83caba748",
    "af53e40",
    "edfd92234d65c254de5f243a84cb297ac6d8d1f9",
    "edfd922",
    "8f8701d67909d456afa73c868cc72b939420fab1",
    "8f8701d",
    "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2",
    "c10d4bc",
    "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
    "out/Mu-a71-boot12-fd12.img",
    "5b82dc20…ae5db15",
    "1564672",
    "boot12-fd12 branches words-only, no next asset named",
    "r08rev",
    "r11rev",
    "r09rev",
    "10cd638f…99dd0d",
    "(A2)",
    "(A1a)",
    "(A1b)",
    "(B1)",
    "(B2)",
    "PHOTOREC13",
    "OUTCOMERC7",
    "DEVSESS16",
    "tmp/phase-photorec14/",
    "test-photorec14",
]

fails = []
passes = 0


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def validate_audit(text, prefix=""):
    for tok in AUDIT_TOKENS:
        check(tok in text, f"{prefix}audit token: {tok[:60]}")


def validate_live():
    pho = PHOTO_PATH.read_text(errors="replace")
    lines = pho.splitlines()
    check(len(lines) == 48, f"live PHOTO lines ==48 (got {len(lines)})")
    check(hashlib.sha256(PHOTO_PATH.read_bytes()).hexdigest()
          == "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
          "live PHOTO sha256 3ea90e22... (48-line token form as found)")
    for tok in ["BOOT-SIZE-NOT-FOUND", "img size ≤ BOOT size",
                "STOP, do not flash", "MemoryBaseAddress=", "Exception at",
                "SEC era", "DXE era", "47-line",
                "MemoryProtectionSupport.c(529)", "Gcd.c(2791)",
                "DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...",
                "only if FD2 class B",
                "Stage 1.5 pristine control only if FD2 class A",
                "Stage 2 boot11 only if FD2 passes DxeCore",
                "Stage 3 outcome-B branch gate",
                "(A2)", "(A1a)", "(A1b)", "(B1)", "(B2)",
                "r08rev", "r11rev", "r09rev", "10cd638f…99dd0d",
                "1564672", "87 desc", "R08→R11→R09"]:
        check(tok in pho, f"live PHOTO token: {tok[:50]}")
    check("fd12" not in pho.lower(),
          "live PHOTO fd12 absent (gap-not-stale, row 8)")
    s5 = "\n".join(lines[38:48])
    check(len(re.findall(r"\(A1\)(?![ab])", s5)) == 0,
          "live PHOTO §5 standalone (A1) absent (gap-not-stale, row 9)")
    check("67108864" not in pho,
          "live PHOTO 67108864 absent (web-only, correctly absent)")
    out = OUTCOME_PATH.read_text(errors="replace")
    check("PRESENT (landed, 48 lines)" in out, "live OUTCOME §0 48-line token")
    check("5b82dc20…ae5db15" in out, "live OUTCOME R27 fd12 sha-short token")
    check("boot12-fd12 branches words-only, no next asset named" in out,
          "live OUTCOME R27 branches words-only wording")
    bis = BISECT_PATH.read_text(errors="replace")
    check("3-FD12" in bis and "out/Mu-a71-boot12-fd12.img" in bis,
          "live BISECT 3-FD12 candidate row")
    check("(A1) Pristine passes DxeCore lines" in bis,
          "live BISECT (A1) definition")
    check("OUTCOME-CURRENT" in OUTCOMERC7_PATH.read_text(errors="replace"),
          "live OUTCOMERC7 OUTCOME-CURRENT token")
    dev16 = DEVSESS16_PATH.read_text(errors="replace")
    check("SPEC-CURRENT" in dev16, "live DEVSESS16 SPEC-CURRENT token")
    check("c10d4bc" in dev16, "live DEVSESS16 HEAD c10d4bc token")
    check("PHOTO-CURRENT" in PHOTOREC13_PATH.read_text(errors="replace"),
          "live PHOTOREC13 PHOTO-CURRENT token")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    needed = [AUDIT_PATH, PHOTO_PATH, OUTCOME_PATH, OUTCOMERC7_PATH,
              PHOTOREC13_PATH, DEVSESS16_PATH, BISECT_PATH]
    if not all(p.exists() for p in needed):
        print(f"BLOCKED missing inputs: {[str(p) for p in needed if not p.exists()]}")
        cleanup()
        return 2
    try:
        audit_text = AUDIT_PATH.read_text(errors="replace")
        if seed:
            if "PHOTO-CURRENT" not in audit_text:
                print("FAIL seed token PHOTO-CURRENT not in PHOTOREC14-AUDIT")
                return 1
            before = hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "PHOTOREC14-AUDIT.md"
            flipped = audit_text.replace("PHOTO-CURRENT", "PHOTO-STALE")
            copy_path.write_text(flipped)
            print(f"seed: flipped PHOTO-CURRENT -> PHOTO-STALE in {copy_path.relative_to(ROOT)}")
            validate_audit(flipped, prefix="seed ")
            check(hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest() == before,
                  "seed production PHOTOREC14-AUDIT untouched")
        else:
            validate_audit(audit_text)
            validate_live()
    finally:
        cleanup()
    print(f"RESULT passes={passes} fails={len(fails)} scratch_absent={not SCRATCH.exists()}")
    if fails:
        print("OVERALL FAIL")
        return 1
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
