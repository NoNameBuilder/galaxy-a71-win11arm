#!/usr/bin/env python3
"""test-photorec3.py — stdlib harness for PHOTOREC3-AUDIT.md.

Asserts PHOTOREC3-AUDIT.md tokens (PHOTO-CURRENT verdict, OUTCOME-CURRENT,
PRESENT (landed, 48 lines), BOOT-SIZE-NOT-FOUND, MemoryBaseAddress=,
Exception at, SEC era, DXE era, 47-line, 67108864, SPEC-CURRENT, DEVSESS4
HEAD 99f10af..., boot12-fd12 img + sha-short 5b82dc20…ae5db15, r08rev/
r11rev/r09rev + 10cd638f…99dd0d) plus live checks: PHOTO == 48 lines,
§1 PIT gate, §2 discriminators, §3 FD2 A/B/C/D, §4 next steps, §5
A2/A1a/A1b/B1/B2 + R08/R11/R09 rows, fd12 absent in PHOTO (context gap),
OUTCOME 48-line token + R27 fd12 short, BISECT 3-FD12 row, DEVSESS4/
BISECT3 SPEC-CURRENT, OUTCOME3 OUTCOME-CURRENT, PITGATE2 rc2 token.
--seed: copies PHOTOREC3-AUDIT.md to tmp/phase-photorec3/, flips
PHOTO-CURRENT -> PHOTO-STALE in copy, validates copy -> FAIL rc1
expected; production audit untouched; scratch self-cleaned every exit.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-photorec3"
AUDIT_PATH = ROOT / "PHOTOREC3-AUDIT.md"
PHOTO_PATH = ROOT / "PHOTO-INTAKE.md"
OUTCOME_PATH = ROOT / "OUTCOME-AUDIT.md"
OUTCOME3_PATH = ROOT / "OUTCOME3-AUDIT.md"
BISECT_PATH = ROOT / "BISECT-PROTOCOL.md"
BISECT3_PATH = ROOT / "BISECT3-AUDIT.md"
DEVSESS4_PATH = ROOT / "DEVSESS4-AUDIT.md"
PITGATE2_PATH = ROOT / "PITGATE2-AUDIT.md"

AUDIT_TOKENS = [
    "PHOTO-CURRENT",
    "OUTCOME-CURRENT",
    "PRESENT (landed, 48 lines)",
    "BOOT-SIZE-NOT-FOUND",
    "MemoryBaseAddress=",
    "Exception at",
    "SEC era",
    "DXE era",
    "47-line",
    "67108864",
    "SPEC-CURRENT",
    "99f10af58291a209d548079b0be723a8c8e86e9a",
    "out/Mu-a71-boot12-fd12.img",
    "5b82dc20…ae5db15",
    "out/Mu-a71-boot-r08rev.img",
    "out/Mu-a71-boot-r11rev.img",
    "out/Mu-a71-boot-r09rev.img",
    "10cd638f…99dd0d",
    "r08rev",
    "r11rev",
    "r09rev",
    "(A2)",
    "(A1a)",
    "(A1b)",
    "(B1)",
    "(B2)",
    "tmp/phase-photorec3/",
    "test-photorec3",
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
    check(len(pho.splitlines()) == 48, f"live PHOTO lines ==48 (got {len(pho.splitlines())})")
    for tok in ["BOOT-SIZE-NOT-FOUND", "img size ≤ BOOT size",
                "MemoryBaseAddress=", "Exception at", "SEC era", "DXE era",
                "47-line", "only if FD2 class B", "FD2 class A",
                "FD2 passes DxeCore", "(A2)", "(A1a)", "(A1b)", "(B1)",
                "(B2)", "r08rev", "r11rev", "r09rev", "10cd638f…99dd0d",
                "1564672", "87 desc", "R08→R11→R09"]:
        check(tok in pho, f"live PHOTO token: {tok[:50]}")
    check("fd12" not in pho.lower(), "live PHOTO fd12 absent (context gap, row 8)")
    check("67108864" not in pho, "live PHOTO 67108864 absent (web-only, correctly absent)")
    out = OUTCOME_PATH.read_text(errors="replace")
    check("PRESENT (landed, 48 lines)" in out, "live OUTCOME §0 48-line token")
    check("5b82dc20…ae5db15" in out, "live OUTCOME R27 fd12 sha-short token")
    check("boot12-fd12 branches words-only, no next asset named" in out,
          "live OUTCOME R27 branches words-only wording")
    bis = BISECT_PATH.read_text(errors="replace")
    check("3-FD12" in bis and "out/Mu-a71-boot12-fd12.img" in bis,
          "live BISECT 3-FD12 candidate row")
    check("(A1) Pristine passes DxeCore lines" in bis, "live BISECT (A1) definition")
    check("SPEC-CURRENT" in BISECT3_PATH.read_text(errors="replace"),
          "live BISECT3 SPEC-CURRENT token")
    check("SPEC-CURRENT" in DEVSESS4_PATH.read_text(errors="replace"),
          "live DEVSESS4 SPEC-CURRENT token")
    check("99f10af58291a209d548079b0be723a8c8e86e9a" in DEVSESS4_PATH.read_text(errors="replace"),
          "live DEVSESS4 HEAD 99f10af token")
    check("OUTCOME-CURRENT" in OUTCOME3_PATH.read_text(errors="replace"),
          "live OUTCOME3 OUTCOME-CURRENT token")
    pit = PITGATE2_PATH.read_text(errors="replace")
    check("BOOT-SIZE-NOT-FOUND" in pit and "389B" in pit,
          "live PITGATE2 STOP rc2 token")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    needed = [AUDIT_PATH, PHOTO_PATH, OUTCOME_PATH, OUTCOME3_PATH, BISECT_PATH,
              BISECT3_PATH, DEVSESS4_PATH, PITGATE2_PATH]
    if not all(p.exists() for p in needed):
        print(f"BLOCKED missing inputs: {[str(p) for p in needed if not p.exists()]}")
        return 2
    try:
        audit_text = AUDIT_PATH.read_text(errors="replace")
        if seed:
            if "PHOTO-CURRENT" not in audit_text:
                print("FAIL seed token PHOTO-CURRENT not in PHOTOREC3-AUDIT")
                return 1
            before = hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "PHOTOREC3-AUDIT.md"
            flipped = audit_text.replace("PHOTO-CURRENT", "PHOTO-STALE")
            copy_path.write_text(flipped)
            print(f"seed: flipped PHOTO-CURRENT -> PHOTO-STALE in {copy_path.relative_to(ROOT)}")
            validate_audit(flipped, prefix="seed ")
            check(hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest() == before,
                  "seed production PHOTOREC3-AUDIT untouched")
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
