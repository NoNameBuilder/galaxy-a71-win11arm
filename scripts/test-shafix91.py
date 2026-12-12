#!/usr/bin/env python3
"""test-shafix91.py — stdlib harness for SHAFIX91-AUDIT.md.

default   validate SHAFIX91-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH231 push284+hangsynth172 rc1 FAILs verbatim, HEAD, sizes)
          + run scripts/test-push284.py and scripts/test-hangsynth172.py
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
    "`scripts/test-push284.py`: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-hangsynth172.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-push284.py",
    "scripts/test-hangsynth172.py",
    "HEALTH231-AUDIT.md",
    "PUSH284-AUDIT.md",
    "acpi/HANGSYNTH172-AUDIT.md",
    "OVERALL FAIL (11 fail)",
    "FAIL show-eq-whitelist12",
    "FAIL diff-eq-expected12",
    "FAIL next-lanes-not-in-diff",
    "FAIL push282-in-diff",
    "FAIL status185-in-diff",
    "FAIL release183-in-diff",
    "FAIL health209-in-diff",
    "FAIL assets196-in-diff",
    "FAIL tmpimage184-in-diff",
    "FAIL excluded-absent-diff bad=['STATUS186-AUDIT.md', 'scripts/test-status186.py']",
    "FAIL commit-blobs-total-229006B total=214725B",
    "RESULT FAIL: 2 checks failed",
    "FAIL MISSING token: version folded PHOTOREC39 at v165",
    "FAIL MISSING token: version folded PHONEREADY41 at v165",
    "a054e7cbd894af1e6326720647ec171a6dc00c55",
    "11311 B",
    "218 lines",
    "2026-12-12 10:21:06",
    "5023 B",
    "50 lines",
    "17185 B",
    "119 lines",
    "2026-12-12 10:21:10",
    "63122 B",
    "233 lines",
    "2026-12-12 10:20:56",
    "logs/phase-health231-test-push284.py.log",
    "logs/phase-health231-test-hangsynth172.py.log",
    "logs/phase-shafix91-repro-push284.log",
    "logs/phase-shafix91-repro-hangsynth172.log",
    "logs/phase-shafix91-stat.log",
    "logs/phase-shafix91-push284-seed.log",
    "logs/phase-shafix91-hangsynth172-seed.log",
    "logs/phase-shafix91-seed.log",
    "logs/phase-shafix91-test-shafix91.py.log",
    "logs/phase-shafix91-postcleanup.log",
    "logs/phase-shafix91-cleanup.log",
    "OVERALL PASS (0 fail)",
    "RESULT PASS",
    "SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged=True",
    "RESULT FAIL (expected seed): 4 checks failed",
    "SEED config/a71.env injected into checked tree (assert-expected-absent)",
    "FAIL excluded-absent-tree bad=['config/a71.env']",
    "OVERALL FAIL (1 fail)",
    "rc=0",
    "rc=1",
    "ok  live push284 PASS-live rc=0 PASS=True",
    "ok  live hangsynth172 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "tmp/phase-shafix91/",
    "SHAFIX91-AUDIT.md",
    "scripts/test-shafix91.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def live(script, ok_token):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / script)],
                       capture_output=True, text=True, timeout=60, cwd=str(ROOT))
    return r.returncode == 0 and ok_token in r.stdout, r

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX91-AUDIT.md"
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
    for name, script, tok in [("push284", "test-push284.py", "OVERALL PASS (0 fail)"),
                              ("hangsynth172", "test-hangsynth172.py", "RESULT PASS")]:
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
