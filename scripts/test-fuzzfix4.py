#!/usr/bin/env python3
"""FUZZFIX4 harness. Stdlib only.

default                 validate FUZZFIX4-AUDIT.md + logs + live sha256 tokens,
                        rebuild FUZZ4 minimized representative cases in
                        tmp/phase-fuzzfix4/ from FUZZ4-AUDIT MINIMIZED_HEX,
                        run both fixed scripts live (no Traceback, clean rc;
                        baselines rc0), then remove scratch and assert absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token audit copy under tmp/phase-fuzzfix4/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup;
                        remove tmp/phase-fuzzfix4/ before default PASS run).
Exit 0=PASS 1=FAIL.
"""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix4"
WINPE = ROOT / "scripts/make-winpe-image.py"
REH = ROOT / "scripts/make-image-rehearsal.py"
NEEDLES = [
    "winpe_cases=100 reh_cases=100 total_cases=200",
    "violations_total=0",
    "VERDICT NONE-FOUND",
    "fuzz_cases_wall_s=27.1",
    "winpe-copytree-self-recursion",
    "winpe-copytree ",
    "winpe-workdir-mkdir",
    "winpe-screen-rmtree",
    "reh-input-sha256-dir",
    "reh-input-sha256-unreadable",
    "reh-workinput-mkdir",
    "reh-readme-write",
    "reh-outparent-mkdir",
    "size=41943040",
    "size=9471488",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix4-run.log": ["violations_total=0", "VERDICT NONE-FOUND",
                                     "fuzz_cases_wall_s=27.1"],
    "logs/phase-fuzzfix4-repro-prefix.log": ["repro winpe#001 group=winpe-copytree-self-recursion rc=1 traceback=True",
                                             "repro reh#035 group=reh-outparent-mkdir rc=1 traceback=True"],
    "logs/phase-fuzzfix4-repro-postfix.log": ["repro winpe#001 group=winpe-copytree-self-recursion rc=1 traceback=False",
                                              "repro reh#035 group=reh-outparent-mkdir rc=1 traceback=False"],
    "logs/phase-fuzzfix4-baseline.log": ["baseline winpe rc=0 traceback=False",
                                         "baseline reh rc=0 traceback=False"],
}
CASES = ["winpe#001", "winpe#002", "winpe#003", "reh#003", "reh#004", "winpe#005",
         "reh#007", "reh#011", "winpe#015", "reh#034", "reh#035"]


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


def run(args):
    try:
        p = subprocess.run(["nice", "-n", "10", "python3"] + [str(a) for a in args],
                           capture_output=True, text=True, timeout=30)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "TIMEOUT"


def parse(argv):
    d, i = {}, 0
    while i + 1 < len(argv):
        if argv[i].startswith("--"):
            d[argv[i]] = argv[i + 1]; i += 2
        else:
            i += 1
    return d


def seed_winpe(pe):
    for rel in ("EFI/Microsoft/Boot/bootmgfw.efi", "EFI/Microsoft/Boot/BCD", "sources/boot.wim"):
        f = pe / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(b"A" * 128)


def seed_reh(ind):
    ind.mkdir(parents=True, exist_ok=True)
    (ind / "seed.fd").write_bytes(b"F" * 128)
    (ind / "man.json").write_bytes(b'{"seed":"fuzz4"}'.ljust(105, b" "))


def setup(cid, args):
    d = parse(args)
    if cid.startswith("winpe"):
        pe = Path(d["--pe-dir"]); seed_winpe(pe); work = Path(d["--work-dir"])
        if cid == "winpe#002":
            work.mkdir(parents=True, exist_ok=True); (work / "pe-tree").write_bytes(b"x")
        elif cid == "winpe#003":
            os.symlink(pe / "missing-target", pe / "extra-link")
        elif cid == "winpe#005":
            work.parent.mkdir(parents=True, exist_ok=True); work.write_bytes(b"x")
        elif cid == "winpe#015":
            work.parent.parent.mkdir(parents=True, exist_ok=True); work.parent.write_bytes(b"x")
    else:
        seed_reh(Path(d["--fd"]).parent); work = Path(d["--work-dir"])
        if cid == "reh#003":
            (work / "input" / "README.txt").mkdir(parents=True)
        elif cid == "reh#004":
            os.chmod(d["--fd"], 0o000)
        elif cid == "reh#007":
            work.parent.parent.mkdir(parents=True, exist_ok=True); work.parent.write_bytes(b"x")
        elif cid == "reh#011":
            mp = Path(d["--manifest"])
            if mp.is_file():
                mp.unlink()
            mp.mkdir(parents=True, exist_ok=True)
        elif cid == "reh#034":
            work.mkdir(parents=True, exist_ok=True); (work / "input").write_bytes(b"x")
        elif cid == "reh#035":
            op = Path(d["--out"]).parent; op.parent.mkdir(parents=True, exist_ok=True); op.write_bytes(b"x")


def live_cases(fails):
    """Rebuild FUZZ4 minimized representatives from hex, run fixed scripts live."""
    fuzz4 = read_or_fail(ROOT / "FUZZ4-AUDIT.md")
    if fuzz4 is None:
        return
    hexmap = {}
    for line in fuzz4.splitlines():
        if line.startswith("MINIMIZED_HEX "):
            parts = line.split()
            if len(parts) == 3:
                hexmap[parts[1]] = parts[2]
    for cid in CASES:
        if cid not in hexmap:
            print(f"FAIL FUZZ4 hex missing: {cid}")
            fails.append(f"hex:{cid}")
    if any(f.startswith("hex:") for f in fails):
        return
    old = str(ROOT / "tmp/phase-fuzz4/cases") + "/"
    new = str(SCRATCH / "live/cases") + "/"

    def check(tag, args, want_rc, want_sub=None, want_size=None):
        rc, out, err = run(args)
        ok = rc == want_rc and "Traceback" not in err and (want_sub is None or want_sub in out + err)
        if want_size is not None:
            outp = [a for a in args if str(a).endswith("out.img")]
            ok = ok and bool(outp) and Path(outp[0]).exists() and Path(outp[0]).stat().st_size == want_size
        print(f"{'ok  ' if ok else 'FAIL'} live {tag}: rc={rc} traceback={'Traceback' in err}")
        if not ok:
            fails.append(f"live:{tag}:rc={rc}:err={(err.strip().splitlines() or [''])[0][:100]}")

    for cid in CASES:
        raw = bytes.fromhex(hexmap[cid]).decode()
        args = raw.replace(old, new).split()
        setup(cid, args)
        script = WINPE if cid.startswith("winpe") else REH
        check(cid, [script] + args, 1, "FAIL")
        # restore chmod-0 fd so harness cleanup can remove scratch
        if cid == "reh#004":
            try:
                os.chmod(parse(args)["--fd"], 0o644)
            except OSError:
                pass
    # baselines: smallest valid invocations per FUZZ4 method, rc0
    bdir = SCRATCH / "live/baseline"
    pe = bdir / "winpe/pe"; seed_winpe(pe)
    check("baseline-winpe", [WINPE, "--pe-dir", pe, "--out", bdir / "winpe/out.img",
          "--size-mib", 40, "--esp-mib", 16, "--work-dir", bdir / "winpe/work"], 0, want_size=41943040)
    ind = bdir / "reh/in"; seed_reh(ind)
    check("baseline-reh", [REH, "--out", bdir / "reh/out.img", "--fd", ind / "seed.fd",
          "--manifest", ind / "man.json", "--esp-mib", 8, "--win-mib", 1,
          "--work-dir", bdir / "reh/work"], 0, want_size=9471488)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX4-AUDIT.md")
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
    text = read_or_fail(ROOT / "FUZZFIX4-AUDIT.md")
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
    import shutil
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
