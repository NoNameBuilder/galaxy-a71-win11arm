#!/usr/bin/env python3
"""FUZZFIX25 harness. Stdlib only.

default                 validate FUZZFIX25-AUDIT.md + logs + live sha256 tokens,
                        run live spots in tmp/phase-fuzzfix25/ (baselines rc0
                        sizes, alias-overlap refuse, fifo no-hang refuse,
                        argparse rc1, rehearsal same-basename staging intact),
                        then remove scratch and assert absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token audit copy under tmp/phase-fuzzfix25/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup;
                        remove tmp/phase-fuzzfix25/ before default PASS run).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix25"
WINPE = ROOT / "scripts/make-winpe-image.py"
REH = ROOT / "scripts/make-image-rehearsal.py"
NEEDLES = [
    "winpe_cases=100 reh_cases=100 total_cases=200",
    "violations_total=0",
    "VERDICT NONE-FOUND",
    "size=41943040",
    "size=9471488",
    "argparse-rc2",
    "out-alias",
    "fifo-open",
    "staging-collision",
    "size-lie",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix25-run-winpe-postfix.log": ["cases=100 violations=0", "realout unchanged=True"],
    "logs/phase-fuzzfix25-run-reh-postfix.log": ["cases=100 violations=0", "realout unchanged=True"],
    "logs/phase-fuzzfix25-baseline.log": ["baseline winpe rc=0", "baseline reh rc=0"],
}


def validate(text):
    fails = [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]
    for script in (WINPE, REH):
        try:
            digest = hashlib.sha256(script.read_bytes()).hexdigest()
        except Exception as e:
            fails.append(f"sha256 unreadable {script.name}: {e}")
            continue
        if digest not in text:
            fails.append(f"missing sha256 token for {script.name}: {digest[:16]}...")
    return fails


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run(args, timeout=30):
    try:
        p = subprocess.run(["/usr/bin/nice", "-n", "10", "python3"] + [str(a) for a in args],
                           capture_output=True, text=True, timeout=timeout, cwd=str(ROOT))
        return p.returncode, p.stdout or "", p.stderr or ""
    except subprocess.TimeoutExpired:
        return -1, "", "TIMEOUT"


def seed_winpe(pe):
    for rel in ("EFI/Microsoft/Boot/bootmgfw.efi", "EFI/Microsoft/Boot/BCD", "sources/boot.wim"):
        f = pe / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b"A" * 128)


def seed_reh(ind):
    ind.mkdir(parents=True, exist_ok=True)
    (ind / "seed.fd").write_bytes(b"F" * 128)
    (ind / "man.json").write_bytes(b'{"seed":"fuzzfix25"}'.ljust(105, b" "))


def check(fails, tag, args, want_rc, want_sub=None, want_size=None, timeout=30):
    rc, out, err = run(args, timeout=timeout)
    ok = rc == want_rc and "Traceback" not in (err or "")
    if want_sub is not None:
        ok = ok and want_sub in out + err
    if want_size is not None:
        outp = [a for a in args if str(a).endswith("out.img")]
        ok = ok and bool(outp) and Path(outp[0]).exists() and Path(outp[0]).stat().st_size == want_size
    print(f"{'ok  ' if ok else 'FAIL'} live {tag}: rc={rc} traceback={'Traceback' in err} timeout={err == 'TIMEOUT'}")
    if not ok:
        fails.append(f"live:{tag}:rc={rc}:err={(err.strip().splitlines() or [''])[0][:100]}")
    return rc, out, err


def live_cases(fails):
    bdir = SCRATCH / "live"
    bdir.mkdir(parents=True, exist_ok=True)
    # baselines: smallest valid invocations per FUZZ4/FUZZFIX4, rc0 exact sizes
    pe = bdir / "winpe/pe"
    seed_winpe(pe)
    check(fails, "baseline-winpe", [WINPE, "--pe-dir", pe, "--out", bdir / "winpe/out.img",
          "--size-mib", 40, "--esp-mib", 16, "--work-dir", bdir / "winpe/work"],
          0, want_size=41943040)
    ind = bdir / "reh/in"
    seed_reh(ind)
    check(fails, "baseline-reh", [REH, "--out", bdir / "reh/out.img", "--fd", ind / "seed.fd",
          "--manifest", ind / "man.json", "--esp-mib", 8, "--win-mib", 1,
          "--work-dir", bdir / "reh/work"], 0, want_size=9471488)
    # argparse leaks rc2 pre-fix -> rc1 post-fix, --help stays rc0
    check(fails, "argparse-winpe-bad", [WINPE, "--pe-dir", pe, "--bogus", "x"], 1, "error")
    check(fails, "argparse-reh-badint", [REH, "--out", bdir / "reh/out2.img", "--esp-mib", "abc"], 1, "error")
    check(fails, "argparse-winpe-help", [WINPE, "--help"], 0, "WinPE GPT image builder")
    # alias-overlap refuse: --out == --fd must refuse and leave fd byte-identical
    fdw = bdir / "alias-winpe/fd.bin"
    fdw.parent.mkdir(parents=True, exist_ok=True)
    fdw.write_bytes(b"D" * 128)
    pew = bdir / "alias-winpe/pe"
    seed_winpe(pew)
    check(fails, "alias-winpe-out-eq-fd", [WINPE, "--pe-dir", pew, "--out", fdw, "--fd", fdw,
          "--size-mib", 40, "--esp-mib", 16, "--work-dir", bdir / "alias-winpe/work"],
          1, "overlaps")
    if fdw.read_bytes() != b"D" * 128:
        print("FAIL live alias-winpe: fd content changed")
        fails.append("live:alias-winpe-fd-changed")
    else:
        print("ok   live alias-winpe: fd unchanged")
    fdr = bdir / "alias-reh/seed.fd"
    fdr.parent.mkdir(parents=True, exist_ok=True)
    fdr.write_bytes(b"F" * 128)
    manr = bdir / "alias-reh/man.json"
    manr.write_bytes(b'{"alias":1}'.ljust(105, b" "))
    check(fails, "alias-reh-out-eq-fd", [REH, "--out", fdr, "--fd", fdr, "--manifest", manr,
          "--esp-mib", 8, "--win-mib", 1, "--work-dir", bdir / "alias-reh/work"], 1, "overlaps")
    if fdr.read_bytes() != b"F" * 128:
        print("FAIL live alias-reh: fd content changed")
        fails.append("live:alias-reh-fd-changed")
    else:
        print("ok   live alias-reh: fd unchanged")
    # fifo no-hang tokens (timeout guard: a hang returns rc=-1/TIMEOUT and FAILs)
    fifodir = bdir / "fifo-winpe"
    fifodir.mkdir(parents=True, exist_ok=True)
    pef = fifodir / "pe"
    seed_winpe(pef)
    fifo_out = fifodir / "out.img"
    os.mkfifo(fifo_out)
    check(fails, "fifo-winpe-out", [WINPE, "--pe-dir", pef, "--out", fifo_out,
          "--size-mib", 40, "--esp-mib", 16, "--work-dir", fifodir / "work"],
          1, "not a single-link regular file", timeout=10)
    indfifo = bdir / "fifo-reh/in"
    indfifo.mkdir(parents=True, exist_ok=True)
    fd_fifo = indfifo / "seed.fd"
    os.mkfifo(fd_fifo)
    (indfifo / "man.json").write_bytes(b'{"fifo":1}'.ljust(105, b" "))
    check(fails, "fifo-reh-fd", [REH, "--out", bdir / "fifo-reh/out.img", "--fd", fd_fifo,
          "--manifest", indfifo / "man.json", "--esp-mib", 8, "--win-mib", 1,
          "--work-dir", bdir / "fifo-reh/work"], 1, "not a regular file", timeout=10)
    # rehearsal staging collision: same basename, distinct contents -> both staged intact
    d1, d2 = bdir / "samebase/in1", bdir / "samebase/in2"
    d1.mkdir(parents=True, exist_ok=True)
    d2.mkdir(parents=True, exist_ok=True)
    (d1 / "same.bin").write_bytes(b"F" * 128)
    (d2 / "same.bin").write_bytes(b"M" * 105)
    rc, out, err = check(fails, "reh-same-basename", [REH, "--out", bdir / "samebase/out.img",
          "--fd", d1 / "same.bin", "--manifest", d2 / "same.bin", "--esp-mib", 8, "--win-mib", 1,
          "--work-dir", bdir / "samebase/work"], 0, want_size=9471488)
    staged = bdir / "samebase/work/input"
    contents = []
    if staged.is_dir():
        contents = [q.read_bytes() for q in sorted(staged.iterdir()) if q.is_file()]
    if b"F" * 128 in contents and b"M" * 105 in contents:
        print("ok   live reh-same-basename: fd+manifest staged contents intact")
    else:
        print(f"FAIL live reh-same-basename: staged contents={len(contents)} file(s), fd/man intact missing")
        fails.append("live:reh-same-basename-contents")


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX25-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(text.replace("violations_total=0", "violations_total=9"))
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total=0->9 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        print("FAIL")
        return 1
    fails = []
    text = read_or_fail(ROOT / "FUZZFIX25-AUDIT.md")
    if text is None:
        print("FAIL")
        return 1
    fails += validate(text)
    if validate(text.replace("violations_total=0", "violations_total=9")):
        print("ok   seed(internal): flipped violations_total=0->9 rejected")
    else:
        print("FAIL seed(internal): flipped violations_total accepted")
        fails.append("seed-internal")
    if validate(text.replace("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND")):
        print("ok   seed(internal): flipped verdict NONE-FOUND->VIOLATIONS-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    live_cases(fails)
    shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        subprocess.run(["chmod", "-R", "u+rwX", str(SCRATCH)], capture_output=True)
        subprocess.run(["rm", "-rf", str(SCRATCH)], capture_output=True)
    if SCRATCH.exists():
        print(f"FAIL scratch still present after cleanup: {SCRATCH}")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
