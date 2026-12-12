#!/usr/bin/env python3
"""test-shafix92.py — stdlib harness for SHAFIX92-AUDIT.md.

default   validate SHAFIX92-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH232 hangsynth173+assets241 rc1 FAILs verbatim, HEAD, sizes)
          + run scripts/test-hangsynth173.py and scripts/test-assets241.py
          live expecting rc0 PASS.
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
    "`scripts/test-hangsynth173.py`: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-assets241.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth173.py",
    "scripts/test-assets241.py",
    "HEALTH232-AUDIT.md",
    "acpi/HANGSYNTH173-AUDIT.md",
    "ASSETS241-AUDIT.md",
    "RESULT FAIL: 28 checks failed",
    "FAIL MISSING token: DEVSESS44-or-absent",
    "FAIL MISSING token: STOCKREADY45-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: STOCKSESS44-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: version folded STOCKREADY45 at v169",
    "FAIL MISSING token: version folded STOCKSESS44 at v169",
    "FAIL MISSING token: version folded PHOTOREC40 at v168",
    "FAIL MISSING token: version folded PHONEREADY42 at v168",
    "FAIL MISSING token: 5052183091236757247c70d546acdd4816f83e7a",
    "FAIL MISSING token: b8c0526d6b57ea861315a1d973c8a16d2bd278f4",
    "FAIL MISSING token: STOCK-READY.md",
    "FAIL MISSING token: 48c0dff12bbf47398384741b8a6b48fd0dbf271b",
    "FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51",
    "FAIL MISSING token: 812d238",
    "FAIL MISSING token: BL-PRESENT: YES",
    "FAIL MISSING token: 50958440",
    "FAIL MISSING token: DL_CP_CSC_ANY_COUNT=0",
    "FAIL MISSING token: SLOT-ORDER-PROVEN",
    "FAIL MISSING token: VBMETA-PRESENT: YES",
    "FAIL MISSING token: vbmeta.img.lz4:3339",
    "FAIL MISSING token: Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).",
    "FAIL MISSING token: not SPEC-STALE",
    "FAIL MISSING token: STOCKREADY45 effect",
    "FAIL MISSING token: STOCKSESS44 effect",
    "FAIL MISSING token: PHOTOREC40-folded-v168",
    "FAIL MISSING token: PHONEREADY42-folded-v168",
    "FAIL live DEVSESS44-AUDIT.md missing token: No STALE DEVSESS1 token to list",
    "RESULT FAIL missing=['046a34b9228f93cce79e75a876f78657bfd7aa2c']",
    "a054e7cbd894af1e6326720647ec171a6dc00c55",
    "cf409d2e149c0891a872f258aa3ba640863dab27",
    "17903 B",
    "64247 B",
    "26133 B",
    "37721 B",
    "2026-12-12 10:24:04",
    "2026-12-12 10:24:11",
    "2026-12-12 10:24:20",
    "2026-12-12 10:24:08",
    "logs/phase-health232-test-hangsynth173.py.log",
    "logs/phase-health232-test-assets241.py.log",
    "logs/phase-shafix92-test-hangsynth173.py.log",
    "logs/phase-shafix92-test-assets241.py.log",
    "logs/phase-shafix92-stat.log",
    "logs/phase-shafix92-hangsynth173-seed.log",
    "logs/phase-shafix92-assets241-seed.log",
    "logs/phase-shafix92-seed.log",
    "logs/phase-shafix92-test-shafix92.py.log",
    "logs/phase-shafix92-postcleanup.log",
    "logs/phase-shafix92-cleanup.log",
    "RESULT PASS",
    "snapshot-or-absent PRESENT: RELEASE213-AUDIT.md",
    "SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged=True",
    "RESULT FAIL (expected seed): 4 checks failed",
    "RESULT FAIL seed missing=['7286865920-7441920000=-155054080'",
    "rc=0",
    "rc=1",
    "ok  live hangsynth173 PASS-live rc=0 PASS=True",
    "ok  live assets241 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "tmp/phase-shafix92/",
    "SHAFIX92-AUDIT.md",
    "scripts/test-shafix92.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def live(script, ok_token):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / script)],
                       capture_output=True, text=True, timeout=60, cwd=str(ROOT))
    return r.returncode == 0 and ok_token in r.stdout, r

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX92-AUDIT.md"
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
    for name, script, tok in [("hangsynth173", "test-hangsynth173.py", "RESULT PASS"),
                              ("assets241", "test-assets241.py", "RESULT PASS")]:
        try:
            ok, r = live(script, tok)
            print(f"{'ok  ' if ok else 'FAIL'} live {name} PASS-live rc={r.returncode} PASS=True" if ok
                  else f"FAIL live {name} PASS-live rc={r.returncode} PASS=True")
            if not ok:
                fails.append(f"live-{name}")
                print(r.stdout[-2000:]); print(r.stderr[-2000:])
        except Exception as e:
            print(f"FAIL live {name} ({e})")
            fails.append(f"live-{name}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
