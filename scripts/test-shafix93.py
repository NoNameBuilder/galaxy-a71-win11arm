#!/usr/bin/env python3
"""test-shafix93.py — stdlib harness for SHAFIX93-AUDIT.md.

default   validate SHAFIX93-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH233 hangsynth174+assets242 rc1 FAILs verbatim, HEAD, sizes)
          + run scripts/test-hangsynth174.py and scripts/test-assets242.py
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
    "`scripts/test-hangsynth174.py`: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-assets242.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth174.py",
    "scripts/test-assets242.py",
    "HEALTH233-AUDIT.md",
    "acpi/HANGSYNTH174-AUDIT.md",
    "ASSETS242-AUDIT.md",
    "RESULT FAIL: 1 checks failed",
    "FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']",
    "cf409d2e149c0891a872f258aa3ba640863dab27",
    "168450908fcc009dd38e9354535186e448ae90c5",
    "19747 B",
    "71560 B",
    "26860 B",
    "38183 B",
    "71479 B",
    "38032 B",
    "logs/phase-health233-test-hangsynth174.py.log",
    "logs/phase-health233-test-assets242.py.log",
    "logs/phase-shafix93-test-hangsynth174.py.log",
    "logs/phase-shafix93-test-assets242.py.log",
    "logs/phase-shafix93-stat.log",
    "logs/phase-shafix93-seed.log",
    "logs/phase-shafix93-test-shafix93.py.log",
    "logs/phase-shafix93-postcleanup.log",
    "logs/phase-shafix93-cleanup.log",
    "RESULT PASS",
    "snapshot-or-absent PRESENT: RELEASE214-AUDIT.md",
    "rc=0",
    "ok  live hangsynth174 PASS-live rc=0 PASS=True",
    "ok  live assets242 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "tmp/phase-shafix93/",
    "SHAFIX93-AUDIT.md",
    "scripts/test-shafix93.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def live(script, ok_token):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / script)],
                       capture_output=True, text=True, timeout=60, cwd=str(ROOT))
    return r.returncode == 0 and ok_token in r.stdout, r

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX93-AUDIT.md"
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
    for name, script, tok in [("hangsynth174", "test-hangsynth174.py", "RESULT PASS"),
                              ("assets242", "test-assets242.py", "RESULT PASS")]:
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
