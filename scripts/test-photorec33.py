#!/usr/bin/env python3
"""test-photorec33.py — stdlib harness for PHOTOREC33-AUDIT.md.

Asserts PHOTOREC33-AUDIT.md tokens (PHOTO-CURRENT, OUTCOME-CURRENT,
SPEC-CURRENT, PRESENT (landed, 48 lines), BOOT-SIZE-NOT-FOUND,
MemoryBaseAddress=, Exception at, SEC era, DXE era, 47-line,
67108864, HEAD 9e44f17..., DEVSESS35 HEAD 159c2d4..., PHOTO sha
3ea90e22... 48-line token form as found, boot12-fd12 img +
5b82dc20…ae5db15, r08rev/r11rev/r09rev + 10cd638f…99dd0d) plus live
checks: PHOTO == 48 lines + sha, §1 PIT gate, §2 discriminators,
§3/§4 FD2 A/B/C/D branches, §5 A2/A1a/A1b/B1/B2 + R08/R11/R09,
fd12 absent in PHOTO + standalone (A1) absent in §5 (gaps-not-stale),
67108864 absent in PHOTO, OUTCOME 48-line token + R27 fd12, BISECT
3-FD12, OUTCOMERC7 OUTCOME-CURRENT, DEVSESS35 SPEC-CURRENT @ceb62d3,
PHOTOREC32 PHOTO-CURRENT.
--seed: copies PHOTOREC33-AUDIT.md to tmp/phase-photorec33/, flips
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
SCRATCH = ROOT / "tmp" / "phase-photorec33"
AUDIT_PATH = ROOT / "PHOTOREC33-AUDIT.md"
PHOTO_PATH = ROOT / "PHOTO-INTAKE.md"
OUTCOME_PATH = ROOT / "OUTCOME-AUDIT.md"
OUTCOMERC7_PATH = ROOT / "OUTCOMERC7-AUDIT.md"
PHOTOREC32_PATH = ROOT / "PHOTOREC32-AUDIT.md"
DEVSESS35_PATH = ROOT / "DEVSESS35-AUDIT.md"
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
    "9e44f179874847c369589714d11e4745a37d5726",
    "9e44f17",
    "159c2d4fe1cc7454448015c3d9ad5a972ec7b77b",
    "159c2d4",
    "80fde4b4462bc844b062c417a60634980ff70c55",
    "80fde4b",
    "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4",
    "ceb62d3",
    "d7cae828732e1e0595b637fa171eeadd80a7375a",
    "d7cae82",
    "7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f",
    "7d53cd4",
    "922e45fc4ac9995de5bff6fe60388457b6404590",
    "922e45f",
    "cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "cfdbd53",
    "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
    "out/Mu-a71-boot12-fd12.img",
    "5b82dc20…ae5db15",
    "1564672",
    "boot12-fd12 branches words-only, no next asset named",
    "MemoryProtectionSupport.c(529)",
    "Gcd.c(2791)",
    "r08rev",
    "r11rev",
    "r09rev",
    "10cd638f…99dd0d",
    "(A2)",
    "(A1a)",
    "(A1b)",
    "(B1)",
    "(B2)",
    "PHOTOREC32",
    "OUTCOMERC7",
    "DEVSESS35",
    "tmp/phase-photorec33/",
    "test-photorec33",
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
    dev35 = DEVSESS35_PATH.read_text(errors="replace")
    check("SPEC-CURRENT" in dev35, "live DEVSESS35 SPEC-CURRENT token")
    check("159c2d4fe1cc7454448015c3d9ad5a972ec7b77b" in dev35 and "159c2d4" in dev35,
          "live DEVSESS35 HEAD 159c2d4 token")
    check("ceb62d36a35f3e13f57d17ab534cae2bcde97ac4" in dev35 and "ceb62d3" in dev35,
          "live DEVSESS35 HEAD ceb62d3 token")
    check("PHOTO-CURRENT" in PHOTOREC32_PATH.read_text(errors="replace"),
          "live PHOTOREC32 PHOTO-CURRENT token")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    needed = [AUDIT_PATH, PHOTO_PATH, OUTCOME_PATH, OUTCOMERC7_PATH,
              PHOTOREC32_PATH, DEVSESS35_PATH, BISECT_PATH]
    if not all(p.exists() for p in needed):
        print(f"BLOCKED missing inputs: {[str(p) for p in needed if not p.exists()]}")
        cleanup()
        return 2
    try:
        audit_text = AUDIT_PATH.read_text(errors="replace")
        if seed:
            if "PHOTO-CURRENT" not in audit_text:
                print("FAIL seed token PHOTO-CURRENT not in PHOTOREC33-AUDIT")
                return 1
            before = hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "PHOTOREC33-AUDIT.md"
            flipped = audit_text.replace("PHOTO-CURRENT", "PHOTO-STALE")
            copy_path.write_text(flipped)
            print(f"seed: flipped PHOTO-CURRENT -> PHOTO-STALE in {copy_path.relative_to(ROOT)}")
            validate_audit(flipped, prefix="seed ")
            check(hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest() == before,
                  "seed production PHOTOREC33-AUDIT untouched")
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
