#!/usr/bin/env python3
"""GUIDE35 harness: r09rev PASS fold-in SPEC tokens (stdlib only).

Pre-fold-in spec harness: audit carries real 1564672 B / 10cd638f tokens,
live docs still pending-build. Seed --seed flips 1564672->1564673 in a
tmp/phase-guide35/ audit copy only; seeded verify must FAIL rc1.
Production untouched; seed scratch self-cleans.
"""
import hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG_SHA = "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d"
FD_SHA = "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa"
CANON = "R08\u2192R11\u2192R09"
fails = passes = 0

def check(name, ok, detail=""):
    global fails, passes
    if ok:
        passes += 1; print(f"PASS {name} {detail}".rstrip())
    else:
        fails += 1; print(f"FAIL {name} {detail}".rstrip())

def find(path, needle):
    p = ROOT / path
    if not p.exists(): return ""
    for ln in p.read_text(errors="replace").splitlines():
        if needle in ln: return ln
    return ""

def verify(audit_text):
    global fails, passes
    fails = passes = 0
    # Real tokens in audit (1564672 token, 10cd638f-prefix token, full shas)
    check("audit-size-token", "1564672" in audit_text)
    check("audit-img-prefix-token", "10cd638f" in audit_text)
    check("audit-img-full-sha", IMG_SHA in audit_text)
    check("audit-fd-full-sha", FD_SHA in audit_text)
    check("audit-fd-size", "3145728" in audit_text)
    check("audit-desc-87", "87 desc" in audit_text and "87/87" in audit_text)
    check("audit-heap", "Heap 2/1" in audit_text)
    check("audit-oversize-token", "1533952" in audit_text and "oversize" in audit_text)
    check("audit-sequence", CANON in audit_text)
    check("audit-guide34-landed", "GUIDE34-AUDIT.md" in audit_text and "LANDED" in audit_text)
    check("audit-no-doc-edits", "NO doc edits" in audit_text)
    check("audit-prefix-form", "10cd638f\u202699dd0d" in audit_text)
    for ref in ["OUTCOME-AUDIT.md:48", "OUTCOME-AUDIT.md:96",
                "OUTCOME-AUDIT.md:130", "OUTCOME-AUDIT.md:169",
                "BISECT-PROTOCOL.md:25", "TEST-GUIDE.md:644",
                "PHOTO-INTAKE.md:48"]:
        check(f"audit-ref:{ref}", ref in audit_text)
    check("audit-apply-order", "Apply order" in audit_text)
    check("audit-harness-rerun", "Harness re-run" in audit_text)
    # Current-line fragments quoted (pre-fold-in state)
    check("audit-current-oc48", "ABSENT pending-build, no size/sha claimed" in audit_text)
    check("audit-current-oc130", "oversize-flag pending-build (fit NOT claimed)" in audit_text)
    check("audit-current-tg644", "pending-build (no FD claimed)" in audit_text)
    check("audit-current-ph48", "`r09rev` pending-build" in audit_text)
    check("audit-current-bi25", "pending-build/feed-blocked" in audit_text)
    # Replacement fragments spec'd
    check("audit-repl-oc96", "present, 1564672 B, sha256 `10cd638f\u202699dd0d`" in audit_text)
    check("audit-repl-tg644", "1564672 B \u26a0 oversize" in audit_text)
    check("audit-repl-embedded-fd", "r09rev `" + FD_SHA + "` (embedded only)" in audit_text)
    check("audit-repl-diagnostic-kept", "quoted diagnostic order, distinct from flash sequence" in audit_text)
    # Live pre-fold-in pending state in the four docs
    r26 = find("OUTCOME-AUDIT.md", "| R26 |")
    check("live-oc-r26-pending", "pending-build" in r26 and "no size/sha claimed" in r26)
    check("live-oc-r26-sequence", "sequence " + CANON in r26)
    b = find("BISECT-PROTOCOL.md", "2-B1c")
    check("live-bi-pending", "pending-build" in b and "no size/sha claimed" in b)
    t = find("TEST-GUIDE.md", "Mu-a71-boot-r09rev.img")
    check("live-tg-pending", t.count("pending-build") >= 3, f"count={t.count('pending-build')}")
    ph = find("PHOTO-INTAKE.md", "R09-split next-step")
    check("live-ph-pending", "`r09rev` pending-build" in ph and "(sequence " + CANON + ")" in ph)
    # Live img re-hash vs pinned tokens
    img = ROOT / "out" / "Mu-a71-boot-r09rev.img"
    ok = img.exists()
    if ok:
        data = img.read_bytes()
        ok = len(data) == 1564672 and hashlib.sha256(data).hexdigest() == IMG_SHA
    check("live-img-sha-size", ok)
    print(f"RESULT passes={passes} fails={fails}")
    return fails

def main():
    audit_path = ROOT / "GUIDE35-AUDIT.md"
    if "--seed" in sys.argv:
        if not audit_path.exists():
            print("FAIL audit-exists GUIDE35-AUDIT.md missing"); return 1
        tmpdir = ROOT / "tmp" / "phase-guide35"
        tmpdir.mkdir(parents=True, exist_ok=True)
        seed = tmpdir / "audit-seed.md"
        seed.write_text(audit_path.read_text().replace("1564672", "1564673"))
        print(f"SEED tmp={seed} flipped 1564672->1564673 (production untouched)")
        n = verify(seed.read_text())
        try: seed.unlink()
        except FileNotFoundError: pass
        try: tmpdir.rmdir()
        except OSError: pass
        print(f"SEED-RESULT fails={n} scratch_absent={not tmpdir.exists()}")
        return 1 if n else 0
    if not audit_path.exists():
        print("FAIL audit-exists GUIDE35-AUDIT.md missing"); return 1
    return 1 if verify(audit_path.read_text()) else 0

if __name__ == "__main__":
    sys.exit(main())
