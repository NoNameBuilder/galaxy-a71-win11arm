#!/usr/bin/env python3
"""test-shafix80.py — stdlib harness for SHAFIX80-AUDIT.md.

default   validate SHAFIX80-AUDIT.md (TRANSIENT-RACE verdict, HEALTH163
          rc1 FAIL tokens verbatim, stable sha/size/mtime, reruns).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-79 pattern)",
    "Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.",
    "scripts/test-release142.py",
    "FAIL  token 'tmp/phase-release141/' present",
    "FAIL  token 'test-release141' present",
    "FAIL  token 'RELEASE140' present",
    "FAIL  token 'STOCKSESS28' present",
    "FAIL  token 'PHONEREADY28' present",
    "| scripts/test-release142.py | 1 | FAIL  token 'tmp/phase-release141/' present; FAIL  token 'test-release141' present; FAIL  token 'RELEASE140' present; FAIL  token 'STOCKSESS28' present; FAIL  token 'PHONEREADY28' present | logs/phase-health163-test-release142.py.log |",
    "RESULT FAIL: 5 checks failed",
    "RESULT PASS",
    "74dc6b17baab25dfb168ef098eaaa00c2b8c5807",
    "3476fe4fb591374a37d6c7d03419987e9b4dfb93a461cbc6ac9ea3f934f951da",
    "6ffce0bdbc85f272d69a1e0db16cfa86850026752316418ee9c97dd5d7e368db",
    "c2acb1659c728a5e93d2a724b77d8208f0de3d3cac41e9051d3eef75b4a21225",
    "c8f5d67c189f178a205b3766e5f232339535621a70fd7cacc71e646cb6060369",
    "be4f3cc9fc8e4259862e05168b879386baeddb189878012ad0d6890dcc820e8d",
    "cde208ab2e00f4f3c1d6579ff90c632ab0ac21548734e82e22ceb53476aa1a51",
    "14876 B",
    "27078 B",
    "21359 B",
    "8960 B",
    "14878 B",
    "8868 B",
    "1797052979703163644",
    "1797052965938028792",
    "1797053003471396646",
    "1797052976543132681",
    "10605103889",
    "3160030963",
    "13765134852",
    "23768233002",
    "236531844",
    "226333432",
    "1797053102182948555",
    "1797053102441138788",
    "tmp/phase-shafix80/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX80-AUDIT.md",
    "scripts/test-shafix80.py",
    "logs/phase-shafix80-rerun1.log",
    "logs/phase-shafix80-rerun2.log",
    "logs/phase-shafix80-prerun.log",
    "logs/phase-shafix80-poll.log",
    "logs/phase-shafix80-seed.log",
    "logs/phase-shafix80-postcleanup.log",
    "logs/phase-shafix80-cleanup.log",
    "logs/phase-health163-test-release142.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX80-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace("TRANSIENT-RACE", "TRANSIENT-RACX")):
        print("ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
