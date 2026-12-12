#!/usr/bin/env python3
"""test-shafix75.py — stdlib harness for SHAFIX75-AUDIT.md.

default   validate SHAFIX75-AUDIT.md (TRANSIENT-RACE verdicts, HEALTH146
          rc1 lines verbatim, stable sha/size/mtime, rerun results).
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern)",
    "FAIL",
    " - MISSING token: STOCKSESS25-AUDIT.md",
    " - MISSING token: DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED",
    " - MISSING token: Execution stays gated (spec-ready ≠ executed)",
    "rc 1",
    "FAIL 139 start margin in audit :: missing '538951680'",
    "FAIL 139 end margin in audit :: missing '542367744'",
    "RESULT FAIL 1077/1079",
    "Traceback count: 0.",
    "PASS hangsynth109: chain PASS-L5, D109-01 PITGATE21-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed",
    "RESULT PASS 1079/1079",
    "a978ebad7b1bcfffa6ca84c35cf84f5949951e99",
    "253b0e49796818e2684e4449d04b18ab2a030281",
    "9b82943028066302ccad63b343d586807c9932da",
    "7f3518d551ebfdac8bacccdd9d093e1ec905cf2761651084b4c76e5843fa6b09",
    "80831504dbd869a0920e6cad780a37824440bc57d06da9c4d88bbb03f1a428e3",
    "2bc2a9b7dc5ce9a84f5d9222c6cce2740b0ab0762a702c9435abefa7c5bd0733",
    "5c2f4b5a4da201aa8df79edfe99730710bca0e2073898ebb4990ad8afaa73e4c",
    "95d2949e74e1204d9e939f2cce6365d7b4951332889c5347a7289e20932f50ba",
    "c8e90d4ea1f8af3913106367bf0affb59ae022cd5b91d2d1c4a06c8afa6d4345",
    "00b5c259e1eb03a5851865a9b2df99ef019eb3053d7a469ecc4f67a68257e869",
    "7f5a6bc0410195bf19e34290015f0ae5a8559d917aef1e36554e9881a0034c41",
    "eae671038204b4d970674df674e126f0a209f4e295756b01e0b73c06b9e779f5",
    "10166 B",
    "10320 B",
    "53276 B",
    "33480 B",
    "49383 B",
    "19573 B",
    "1261 B",
    "50384 B",
    "1021 B",
    "1020 B",
    "1797050467706822268",
    "1797050442661572359",
    "1797050469907293197",
    "1797050469905660720",
    "1797050576946912169",
    "1797050463308428164",
    "1797050463843447252",
    "4398394104",
    "6062213468",
    "6063845945",
    "2171021662",
    "scripts/test-hangsynth109.py:57-58",
    "scripts/test-hangsynth109.py:61",
    'if tok not in t: errs.append(f"MISSING token: {tok}")',
    'if "STOCKSESS25-FOLDED" in t: errs.append("BAD stocksess25 folded token at v109 (absent)")',
    "STOCKSESS25 disposition (ABSENT at snapshot) likewise adds no harness to either set",
    "scripts/test-assets141.py:17",
    "scripts/test-assets141.py:70-75",
    "['139 start', 7980871680, 538951680], ['139 end', 7984287744, 542367744],",
    "pairs.append((str(margin), f'{label} margin'))",
    'for tok, name in pairs: check(f"{name} in audit", tok in t, f"missing {tok!r}")',
    "139 start margin +538951680; 139 end margin +542367744;",
    "TRANSIENT-RACE` flipped to `TRANSIENT-RACX",
    "tmp/phase-shafix75/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX75-AUDIT.md",
    "scripts/test-shafix75.py",
    "logs/phase-shafix75-rerun1-hangsynth109.log",
    "logs/phase-shafix75-rerun2-hangsynth109.log",
    "logs/phase-shafix75-stable1-hangsynth109.log",
    "logs/phase-shafix75-stable2-hangsynth109.log",
    "logs/phase-shafix75-rerun1-assets141.log",
    "logs/phase-shafix75-rerun2-assets141.log",
    "logs/phase-shafix75-stable1-assets141.log",
    "logs/phase-shafix75-stable2-assets141.log",
    "logs/phase-shafix75-diag.log",
    "logs/phase-shafix75-prerun.log",
    "logs/phase-shafix75-poll.log",
    "logs/phase-shafix75-seed.log",
    "logs/phase-shafix75-seed-hangsynth109.log",
    "logs/phase-shafix75-seed-assets141.log",
    "tmp/phase-shafix75/seed-HANGSYNTH109-AUDIT.md",
    "tmp/phase-shafix75/proj-assets141/ASSETS141-AUDIT.md",
    "DF_FREE 7970516992` flipped to `DF_FREE 7970516993",
    "FAIL df token as found in audit :: missing 'DF_FREE 7970516992'",
    "RESULT FAIL 1078/1079",
    "logs/phase-shafix75-postcleanup.log",
    "logs/phase-health146-test-hangsynth109.py.log",
    "logs/phase-health146-test-assets141.py.log",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX75-AUDIT.md"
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
