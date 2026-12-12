#!/usr/bin/env python3
"""test-shafix81.py — stdlib harness for SHAFIX81-AUDIT.md.

default   validate SHAFIX81-AUDIT.md (TRANSIENT-RACE verdict, HEALTH165
          rc1 TOKEN_FAILS verbatim, stable sha/size/mtime, reruns).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-80 pattern)",
    "Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.",
    "scripts/test-assets166.py",
    "TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']",
    "| scripts/test-assets166.py | 1 | TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913'] | logs/phase-health165-test-assets166.py.log |",
    "RESULT FAIL",
    "RESULT PASS",
    "9a483dfe1cec786fc26dc355e25907ff7e03d99b",
    "4b64b47b2230d71e1e9ef6ba7768b5342b7ca53f5213f59f110866d990cda9f4",
    "06e19eafe4e99c5f2fc63ff034e7fc8ea742aeef045a582eef5cd30480ef57df",
    "14e0619ac1794a6a254604ed2ebd687af07b12abcda650579838946f9d75fbef",
    "4e23b234408f101a06e736b10854bec0b66b0a9d54163befb264b193f5b30085",
    "a7d7159571b1f0b8bda5835b09e80a24468c0aa4976479001a4963a04ff9ec29",
    "3e767dce5926633ea9272b5bcd6a5112706ebd46681260bb7541a24a9f23027f",
    "6239 B",
    "19013 B",
    "20610 B",
    "638 B",
    "415 B",
    "18910 B",
    "1797053286098179379",
    "1797053330073613962",
    "1797053356750877763",
    "1797053286516183508",
    "418004129",
    "43557430454",
    "43975434583",
    "26677263801",
    "88435970",
    "89725035",
    "1797053395913155199",
    "1797053396075735112",
    "tmp/phase-shafix81/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX81-AUDIT.md",
    "scripts/test-shafix81.py",
    "logs/phase-shafix81-rerun1.log",
    "logs/phase-shafix81-rerun2.log",
    "logs/phase-shafix81-prerun.log",
    "logs/phase-shafix81-poll.log",
    "logs/phase-shafix81-seed.log",
    "logs/phase-shafix81-postcleanup.log",
    "logs/phase-shafix81-cleanup.log",
    "logs/phase-health165-test-assets166.py.log",
    "ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX81-AUDIT.md"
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
