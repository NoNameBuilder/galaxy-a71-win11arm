#!/usr/bin/env python3
"""test-photorec27.py — stdlib harness for PHOTOREC27-AUDIT.md.

Asserts PHOTOREC27-AUDIT.md tokens (PHOTO-CURRENT, OUTCOME-CURRENT,
SPEC-CURRENT, PRESENT (landed, 48 lines), BOOT-SIZE-NOT-FOUND,
MemoryBaseAddress=, Exception at, SEC era, DXE era, 47-line,
67108864, DEVSESS29 HEAD 74dc6b1..., HEAD 178e774...,
PHOTO sha 3ea90e22..., boot12-fd12 img + 5b82dc20…ae5db15,
r08rev/r11rev/r09rev + 10cd638f…99dd0d) plus live checks:
PHOTO == 48 lines + sha, §1 PIT gate, §2 discriminators, §3/§4
FD2 A/B/C/D branches, §5 A2/A1a/A1b/B1/B2 + R08/R11/R09,
fd12 absent in PHOTO + standalone (A1) absent in §5
(gaps-not-stale), 67108864 absent in PHOTO, OUTCOME 48-line
token + R27 fd12, BISECT 3-FD12, OUTCOMERC7 OUTCOME-CURRENT,
DEVSESS29 SPEC-CURRENT @74dc6b1, PHOTOREC26 PHOTO-CURRENT.
--seed: copies PHOTOREC27-AUDIT.md to tmp/phase-photorec27/, flips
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
SCRATCH = ROOT / "tmp" / "phase-photorec27"
AUDIT_PATH = ROOT / "PHOTOREC27-AUDIT.md"
PHOTO_PATH = ROOT / "PHOTO-INTAKE.md"
OUTCOME_PATH = ROOT / "OUTCOME-AUDIT.md"
OUTCOMERC7_PATH = ROOT / "OUTCOMERC7-AUDIT.md"
PHOTOREC26_PATH = ROOT / "PHOTOREC26-AUDIT.md"
DEVSESS29_PATH = ROOT / "DEVSESS29-AUDIT.md"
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
    "74dc6b17baab25dfb168ef098eaaa00c2b8c5807",
    "74dc6b1",
    "9a483dfe1cec786fc26dc355e25907ff7e03d99b",
    "9a483df",
    "178e77456dd6293acb52d7cb56d6aca2bd24464a",
    "178e774",
    "e4a84422b318396791844ca5145c050a64f6d06d",
    "e4a8442",
    "48d610439d81755b8c3f5e5fc09e04e59b72aecb",
    "48d6104",
    "debe2b90149ce9f3cb9ed2e55775b64c36700bc6",
    "debe2b9",
    "21075aadaf61351bb5a35ae4a086986483411e1b",
    "21075aa",
    "cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "cfdbd53",
    "2a64f82874cc876a5285328833c4f2f6d7e3f73a",
    "2a64f82",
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
    "PHOTOREC26",
    "OUTCOMERC7",
    "DEVSESS29",
    "tmp/phase-photorec27/",
    "test-photorec27",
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
    check("(A1) pristine passes DxeCore lines (MemoryBaseAddress)" in bis,
          "live BISECT (A1) table definition")
    check("OUTCOME-CURRENT" in OUTCOMERC7_PATH.read_text(errors="replace"),
          "live OUTCOMERC7 OUTCOME-CURRENT token")
    dev29 = DEVSESS29_PATH.read_text(errors="replace")
    check("SPEC-CURRENT" in dev29, "live DEVSESS29 SPEC-CURRENT token")
    check("74dc6b17baab25dfb168ef098eaaa00c2b8c5807" in dev29 and "74dc6b1" in dev29,
          "live DEVSESS29 HEAD 74dc6b1 token")
    check("PHOTO-CURRENT" in PHOTOREC26_PATH.read_text(errors="replace"),
          "live PHOTOREC26 PHOTO-CURRENT token")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    needed = [AUDIT_PATH, PHOTO_PATH, OUTCOME_PATH, OUTCOMERC7_PATH,
              PHOTOREC26_PATH, DEVSESS29_PATH, BISECT_PATH]
    if not all(p.exists() for p in needed):
        print(f"BLOCKED missing inputs: {[str(p) for p in needed if not p.exists()]}")
        cleanup()
        return 2
    try:
        audit_text = AUDIT_PATH.read_text(errors="replace")
        if seed:
            if "PHOTO-CURRENT" not in audit_text:
                print("FAIL seed token PHOTO-CURRENT not in PHOTOREC27-AUDIT")
                return 1
            before = hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "PHOTOREC27-AUDIT.md"
            flipped = audit_text.replace("PHOTO-CURRENT", "PHOTO-STALE")
            copy_path.write_text(flipped)
            print(f"seed: flipped PHOTO-CURRENT -> PHOTO-STALE in {copy_path.relative_to(ROOT)}")
            validate_audit(flipped, prefix="seed ")
            check(hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest() == before,
                  "seed production PHOTOREC27-AUDIT untouched")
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
