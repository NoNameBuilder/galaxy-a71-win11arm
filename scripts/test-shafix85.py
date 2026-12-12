#!/usr/bin/env python3
"""test-shafix85.py — stdlib harness for SHAFIX85-AUDIT.md.

default   validate SHAFIX85-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH198 rc1 FAIL verbatim, stable sha/size/mtime) + run
          scripts/test-hangsynth149.py live asserts rc0 PASS hangsynth149.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE-STOP-no-edit",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth149.py",
    "acpi/HANGSYNTH149-AUDIT.md",
    " - MISSING token: versions folded STOCKREADY38-at-v148+STOCKSESS36-at-v148",
    " - MISSING token: RELEASE179-snapshot",
    " - MISSING token: DEVSESS36-carried",
    " - MISSING token: 68977 B",
    " - MISSING token: 411 lines",
    " - MISSING token: 19787 B",
    " - MISSING token: PITGATE33-carried",
    "Traceback count: 0",
    "Traceback 0",
    "PASS hangsynth149: chain PASS-L5",
    "rc=1",
    "rc=0",
    "284f6d29fdc953532a21600ef5806147f109bac4",
    "28093 B",
    "27889 B",
    "86267 B",
    "2d986054e5b781e21d9bfd4841858a94b572fd78e53cbca8777e383108fcebda",
    "de5f4f7890aec2d816faa614d91b58bde70aea54b76209ae3d65aeccf3ecaac7",
    "563c7f61d8c232ee68349725b133ff5eb46fe331c87fb907eaeaba503a66e381",
    "1797057863690427989",
    "1797057859322611173",
    "1797057854264745318",
    "5057865855",
    "4367816816",
    "9425682471",
    "successor to HANGSYNTH148",
    "FAIL-STATE cleared",
    "PASS-live",
    "logs/phase-health198-test-hangsynth149.py.log",
    "logs/phase-shafix85-repro.log",
    "logs/phase-shafix85-seed.log",
    "logs/phase-shafix85-postcleanup.log",
    "logs/phase-shafix85-cleanup.log",
    "tmp/phase-shafix85/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX85-AUDIT.md",
    "scripts/test-shafix85.py",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX85-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace("TRANSIENT-RACE-STOP-no-edit", "TRANSIENT-RACE-STOP-no-ediX")):
        print("ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    try:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test-hangsynth149.py")],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        live_ok = r.returncode == 0 and "PASS hangsynth149" in r.stdout
        print(f"{'ok  ' if live_ok else 'FAIL'}  live hangsynth149 PASS-live rc={r.returncode} PASS={'PASS hangsynth149' in r.stdout}")
        if not live_ok:
            fails.append("live-hangsynth149")
            print(r.stdout[-2000:])
            print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live hangsynth149 ({e})")
        fails.append("live-hangsynth149")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
