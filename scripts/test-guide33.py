#!/usr/bin/env python3
"""GUIDE33 harness: r09rev pending-build census tokens (stdlib only)."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["OUTCOME-AUDIT.md", "BISECT-PROTOCOL.md", "TEST-GUIDE.md",
         "PHOTO-INTAKE.md", "SPECX2-AUDIT.md"]
fails = 0
passes = 0

def check(name, ok, detail=""):
    global fails, passes
    if ok:
        passes += 1
        print(f"PASS {name} {detail}".rstrip())
    else:
        fails += 1
        print(f"FAIL {name} {detail}".rstrip())

def lines_of(name):
    p = ROOT / name
    return p.read_text().splitlines() if p.exists() else []

def find_line(name, needle):
    for ln in lines_of(name):
        if needle in ln:
            return ln
    return ""

def verify(audit_path):
    global fails, passes
    fails = 0; passes = 0
    for f in FILES + ["GUIDE33-AUDIT.md"]:
        check(f"exists:{f}", (ROOT / f).exists())

    # Source tokens: R26 token + pending-build token + sequence token
    r26 = find_line("OUTCOME-AUDIT.md", "| R26 |")
    check("outcome-r26-token", "| R26 |" in r26 and "(B1-split R09-only)" in r26)
    check("outcome-r26-pending", "pending-build" in r26 and "no size/sha claimed" in r26)
    check("outcome-r26-sequence", "sequence R08→R11→R09" in r26)
    check("outcome-r26-img", "`out/Mu-a71-boot-r09rev.img`" in r26)

    b = find_line("BISECT-PROTOCOL.md", "2-B1c")
    check("bisect-2b1c-token", "r09rev B1-split R09-only" in b)
    check("bisect-pending", "pending-build" in b and "no size/sha claimed" in b)
    check("bisect-sequence", "(R08→R11→R09)" in b and "after r11rev" in b)

    t = find_line("TEST-GUIDE.md", "Mu-a71-boot-r09rev.img")
    check("testguide-pending", t.count("pending-build") >= 3, f"count={t.count('pending-build')}")
    check("testguide-sequence", "(R08→R11→R09)" in t and "V-R09only" in t)

    ph = find_line("PHOTO-INTAKE.md", "R09-split next-step")
    check("photo-r26-token", "(R26, B1-split R09-only, after R11)" in ph)
    check("photo-pending", "`r09rev` pending-build" in ph and "no size/sha claimed" in ph)
    check("photo-sequence", "(sequence R08→R11→R09)" in ph)

    sx = re.sub(r"\s+", " ", "\n".join(lines_of("SPECX2-AUDIT.md")))
    check("specx2-zero-invented", "zero invented size/sha digits on any r09rev line" in sx)

    # Invented-digit guard + census recount over the five files
    occ = 0; lcount = 0; bad = []
    for f in FILES:
        for i, ln in enumerate(lines_of(f), 1):
            c = ln.count("r09rev")
            if c:
                occ += c; lcount += 1
                if re.search(r"[0-9a-f]{64}", ln) or re.search(r"\b\d{6,}\b", ln):
                    bad.append(f"{f}:{i}")
    check("no-invented-digits", not bad, f"bad={bad}")
    print(f"CENSUS occ={occ} lines={lcount}")

    # Audit tokens (normal path: GUIDE33-AUDIT.md; seed path: tmp copy)
    ap = Path(audit_path)
    atxt = ap.read_text() if ap.exists() else ""
    check("audit-pending-token", atxt.count("pending-build") >= 5,
          f"count={atxt.count('pending-build')}")
    check("audit-r26-token", "| R26 |" in atxt)
    check("audit-verdict", "DRIFT-list" in atxt)
    check("audit-r09fd4-token", "R09FD4-AUDIT.md" in atxt and "ABSENT" in atxt)
    for ref in ["OUTCOME-AUDIT.md:96", "OUTCOME-AUDIT.md:25", "OUTCOME-AUDIT.md:48",
                "OUTCOME-AUDIT.md:130", "OUTCOME-AUDIT.md:169",
                "BISECT-PROTOCOL.md:25", "TEST-GUIDE.md:644",
                "PHOTO-INTAKE.md:48", "SPECX2-AUDIT.md:18"]:
        check(f"audit-ref:{ref}", ref in atxt)
    m_occ = re.search(r"TOTAL-OCC: (\d+)", atxt)
    m_lin = re.search(r"TOTAL-LINES: (\d+)", atxt)
    check("audit-census-occ", bool(m_occ) and int(m_occ.group(1)) == occ,
          f"audit={m_occ.group(1) if m_occ else '?'} live={occ}")
    check("audit-census-lines", bool(m_lin) and int(m_lin.group(1)) == lcount,
          f"audit={m_lin.group(1) if m_lin else '?'} live={lcount}")
    check("audit-zero-invented", "zero invented size/sha digits on any r09rev line" in atxt)
    print(f"RESULT passes={passes} fails={fails}")
    return fails

def main():
    if "--seed" in sys.argv:
        src = ROOT / "GUIDE33-AUDIT.md"
        tmpdir = ROOT / "tmp" / "phase-guide33"
        tmpdir.mkdir(parents=True, exist_ok=True)
        seed = tmpdir / "audit-seed.md"
        seed.write_text(src.read_text().replace("pending-build", "pendingbuild"))
        print(f"SEED tmp={seed} flipped pending-build->pendingbuild (production untouched)")
        n = verify(seed)
        try:
            seed.unlink()
        except FileNotFoundError:
            pass
        try:
            tmpdir.rmdir()
        except OSError:
            pass
        print(f"SEED-RESULT fails={n} scratch_absent={not tmpdir.exists()}")
        return 1 if n else 0
    n = verify(ROOT / "GUIDE33-AUDIT.md")
    return 1 if n else 0

if __name__ == "__main__":
    sys.exit(main())
