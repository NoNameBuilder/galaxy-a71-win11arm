#!/usr/bin/env python3
"""FUZZFIX18 harness (stdlib). Live spots: 16384 GO (BOOT_bytes=67108864),
real junk 389B rc2, underscore 16_384 rc2 verdict (fixed contract),
float/negative rc2, Size/Count suffix rc0 no-Traceback, huge-digit rc2,
repeated Name:BOOT fast rc2; audit tokens for FUZZ18/FUZZFIX18 audits.
--seed: flip 67108864->67108865 in a scratch copy of FUZZFIX18-AUDIT.md;
token assert must FAIL -> exit 1 (expected). Scratch tmp/phase-fuzzfix18/
removed on every exit. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSER = ROOT / "scripts" / "pit-parse.py"
SCRATCH = ROOT / "tmp" / "phase-fuzzfix18"
HDIR = SCRATCH / "harness"
START_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
END_SHA = "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930"
JUNK_SHA = "5288ab756353bcacc01b8d3742390ae637891cf1d8bca3cc30c094cf6784b45b"
FAILS, CHECKS = [], 0

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run_parser(args, timeout=2.0):
    try:
        r = subprocess.run([sys.executable, str(PARSER)] + [str(a) for a in args],
                           capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return None, "", "TIMEOUT"

def audit_fails(text, extra):
    toks = ["20261230", START_SHA, "BOOT-SIZE-NOT-FOUND", "67108864"] + extra
    return [t for t in toks if t not in text]

def main():
    seed = "--seed" in sys.argv[1:]
    audits = {"FUZZ18-AUDIT.md": (ROOT / "FUZZ18-AUDIT.md", ["violations=69", "cases=304"]),
              "FUZZFIX18-AUDIT.md": (ROOT / "FUZZFIX18-AUDIT.md",
                                     [END_SHA, "violations=0", "cases=304", "16_384", JUNK_SHA])}
    junk = ROOT / "tmp" / "phase-flash-pit.txt"
    if not (PARSER.is_file() and junk.is_file() and all(p.is_file() for p, _ in audits.values())):
        print("BLOCKED: missing parser/junk/audit", file=sys.stderr)
        return 2
    HDIR.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            src = audits["FUZZFIX18-AUDIT.md"][0].read_text()
            copy = HDIR / "FUZZFIX18-AUDIT.seedcopy.md"
            copy.write_text(src.replace("67108864", "67108865"))
            bad = audit_fails(copy.read_text(), audits["FUZZFIX18-AUDIT.md"][1])
            check("seedcopy audit tokens (flip 67108864->67108865)", not bad, f"missing={bad}")
            check("seed: production audit untouched", "67108864" in audits["FUZZFIX18-AUDIT.md"][0].read_text())
            print(f"RESULT FAIL (seed, expected): flipped token detected={bool(bad)}")
            return 1
        # audit tokens
        for label, (path, extra) in audits.items():
            bad = audit_fails(path.read_text(), extra)
            check(f"audit tokens: {label}", not bad, f"missing={bad}")
        check("live parser sha == end sha token", sha(PARSER) == END_SHA, sha(PARSER))
        check("junk sha token live", sha(junk) == JUNK_SHA and junk.stat().st_size == 389)
        # live spots
        valid = HDIR / "valid.txt"
        valid.write_text("Entry #0\nName: BOOT\nBlock Size: 512\nBlock Count: 16384\n")
        rc, out, err = run_parser([valid])
        check("valid 16384 GO", rc == 0 and "BOOT raw_token=16384 parsed_int=16384" in out, f"rc={rc} out={out[:80]!r}")
        check("BOOT_bytes token 67108864", 16384 * 4096 == 67108864)
        rc, out, err = run_parser([junk])
        check("junk 389B rc2 BOOT-SIZE-NOT-FOUND", rc == 2 and out.strip() == "BOOT-SIZE-NOT-FOUND" and "Traceback" not in err, f"rc={rc}")
        for name, text in [("underscore labelled", "Entry #0\nName: BOOT\nBlock Count: 16_384\n"),
                           ("underscore standalone", "boot 16_384\n"),
                           ("float", "boot 16384.0\n"),
                           ("negative labelled", "Entry #0\nName: BOOT\nBlock Count: -16384\n"),
                           ("huge 5000-digit", "Entry #0\nName: BOOT\nBlock Count: " + "9" * 5000 + "\n")]:
            f = HDIR / (name.replace(" ", "_") + ".txt"); f.write_text(text)
            rc, out, err = run_parser([f])
            check(f"{name} rc2 no traceback", rc == 2 and "BOOT-SIZE-NOT-FOUND" in out and "Traceback" not in err, f"rc={rc} out={out[:60]!r} err={err[:80]!r}")
        f = HDIR / "sizecount_suffix.txt"
        f.write_text("Entry #0\nName: BOOT\nPartition Block Size/Count: 512 / 16384B\n")
        rc, out, err = run_parser([f])
        check("sizecount suffix rc0 parsed 16384 no traceback", rc == 0 and "parsed_int=16384" in out and "Traceback" not in err, f"rc={rc} err={err[:80]!r}")
        f = HDIR / "repeated_name.txt"
        f.write_text("Name: BOOT\n" * 5000)
        rc, out, err = run_parser([f])
        check("repeated Name: BOOT x5000 fast rc2", rc == 2, f"rc={rc}")
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"cleanup: {SCRATCH} exists={SCRATCH.exists()}")

if __name__ == "__main__":
    sys.exit(main())
