#!/usr/bin/env python3
"""FUZZFIX34 live-spot harness for scripts/wim-stage.py (post-fix guards).

Spots: index-oob refuse (token), WIM symlink-member apply leaves outside
sentinel intact (member parsing is wimlib-owned), inject repo-symlink
escape refuse, dest-symlink REPLACE, fifo-package refuse, update
index-oob leaves no --out-wim copy, baseline test-wim-stage.py
--seed-only. --seed flips the index-oob expectation so the harness must
FAIL rc1 (seed token). Scratch tmp/phase-fuzzfix34/harness-work only,
removed on exit. The full SUITEFIX2 test-preinjected-wim.py baseline
(~40s+) is rerun separately, logged in FUZZFIX34 audits, not embedded.
"""
import hashlib, os, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-fuzzfix34" / "harness-work"
WSTAGE = ROOT / "scripts" / "wim-stage.py"
SEED = "--seed" in sys.argv[1:]
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def snap(root):
    out = {}
    root = Path(root)
    if not root.exists() and not root.is_symlink():
        return out
    for p in sorted(root.rglob("*")):
        rel = str(p.relative_to(root))
        if p.is_symlink():
            out[rel] = ("link", os.readlink(p))
        elif p.is_dir():
            out[rel] = ("dir", "")
        elif p.is_file():
            out[rel] = ("file", sha(p))
        else:
            out[rel] = ("other", "")
    return out


def run(args, timeout=5):
    r = subprocess.run([sys.executable, str(WSTAGE)] + [str(a) for a in args],
                       capture_output=True, text=True, timeout=timeout, cwd=str(WORK))
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def wimlib(*a):
    r = subprocess.run(["wimlib-imagex"] + [str(x) for x in a], capture_output=True, text=True, timeout=15)
    assert r.returncode == 0, (a, r.stdout[-400:], r.stderr[-400:])


def main():
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    t0 = time.time()
    try:
        # fixtures
        tree = WORK / "srctree"
        (tree / "Windows/System32").mkdir(parents=True)
        (tree / "Windows/System32/kernel32.dll").write_bytes(b"FAKE-KERNEL-" + b"K" * 1024)
        wim = WORK / "one.wim"
        wimlib("capture", tree, wim, "Img1", "--compress=none")
        sent = WORK / "sentinel"; sent.mkdir(); (sent / "keep.txt").write_bytes(b"KEEP")
        st = WORK / "symtree"; (st / "Windows/System32").mkdir(parents=True)
        (st / "Windows/System32/kernel32.dll").write_bytes(b"FAKE-KERNEL-" + b"K" * 1024)
        os.symlink(sent, st / "Windows/System32/absesc")
        os.symlink("../../../sentinel", st / "Windows/System32/relesc")
        sym_wim = WORK / "sym.wim"
        wimlib("capture", st, sym_wim, "Sym", "--compress=none")

        def applied(name):
            t = WORK / name
            wimlib("apply", wim, 1, t, "--no-acls")
            return t

        def drivers(name="drivers"):
            d = WORK / name; p = d / "PkgA"; p.mkdir(parents=True)
            (p / "x.inf").write_text("; i\n"); (p / "x.sys").write_bytes(b"SYS")
            return d

        sent0 = snap(sent)

        # 1) index-oob refuse token (seed flips expectation -> FAIL rc1)
        out = WORK / "oob-out"
        rc, o = run(["apply", "--wim", wim, "--index", 999, "--out", out])
        if SEED:
            check("seed-index-oob-flipped-expectation", rc == 0, "seed token: want rc0, tool must refuse")
        else:
            check("index-oob-refuse", rc == 1 and "Traceback" not in o and not out.exists(),
                  f"rc={rc} out_exists={out.exists()}")
            check("index-zero-refuse", run(["apply", "--wim", wim, "--index", 0, "--out", WORK / "z-out"])[0] == 1, "")

        # 2) traverse: symlink members in WIM apply -> outside sentinel intact
        rc, o = run(["apply", "--wim", sym_wim, "--index", 1, "--out", WORK / "sym-out"])
        check("wim-symlink-member-sentinel-intact", rc in (0, 1) and "Traceback" not in o and snap(sent) == sent0,
              f"rc={rc} (member extraction is wimlib-owned; tool must not write through)")

        # 3) traverse: inject through symlinked FileRepository -> refuse
        t3 = applied("t3"); ds = t3 / "Windows/System32/DriverStore"; ds.mkdir(parents=True)
        os.symlink(sent, ds / "FileRepository")
        rc, o = run(["inject", "--tree", t3, "--drivers", drivers("d3")])
        check("inject-repo-escape-refuse", rc == 1 and "Traceback" not in o and snap(sent) == sent0, f"rc={rc}")

        # 4) dest entry is a symlink -> REPLACE unlinks link, sentinel intact
        t4 = applied("t4"); repo4 = t4 / "Windows/System32/DriverStore/FileRepository"
        repo4.mkdir(parents=True); os.symlink(sent, repo4 / "PkgA")
        rc, o = run(["inject", "--tree", t4, "--drivers", drivers("d4")])
        check("inject-dest-symlink-replace", rc == 0 and (repo4 / "PkgA/x.inf").is_file() and snap(sent) == sent0,
              f"rc={rc}")

        # 5) fifo inside package -> clean refuse, no partial pkg
        t5 = applied("t5"); d5 = drivers("d5"); os.mkfifo(d5 / "PkgA/pipe")
        rc, o = run(["inject", "--tree", t5, "--drivers", d5])
        repo5 = t5 / "Windows/System32/DriverStore/FileRepository"
        check("inject-fifo-package-refuse", rc == 1 and "Traceback" not in o and not (repo5 / "PkgA").exists(), f"rc={rc}")

        # 6) update index-oob with --out-wim -> no copy left, source unchanged
        t6 = applied("t6"); repo6 = t6 / "Windows/System32/DriverStore/FileRepository"
        (repo6 / "PkgA").mkdir(parents=True); (repo6 / "PkgA/x.inf").write_text("; i\n")
        w6 = WORK / "w6.wim"; shutil.copy2(wim, w6); h6 = sha(w6)
        rc, o = run(["update", "--tree", t6, "--wim", w6, "--index", 999, "--out-wim", WORK / "o6.wim"])
        check("update-index-oob-no-copy", rc == 1 and "Traceback" not in o
              and not (WORK / "o6.wim").exists() and sha(w6) == h6, f"rc={rc}")

        # 7) baseline spot: test-wim-stage.py --seed-only (~1s measured)
        b0 = time.time()
        r = subprocess.run([sys.executable, str(ROOT / "scripts/test-wim-stage.py"), "--seed-only"],
                           capture_output=True, text=True, timeout=120, cwd=str(ROOT))
        bout = (r.stdout or "") + (r.stderr or "")
        check("baseline-test-wim-stage-seedonly", r.returncode == 0 and "ALL PASS" in bout,
              f"rc={r.returncode} wall={time.time()-b0:.1f}s")
        shutil.rmtree(ROOT / "tmp" / "phase-wimstage", ignore_errors=True)
        check("baseline-preinjected-skipped-note", True,
              "full SUITEFIX2 test-preinjected-wim.py rerun separately (logs/phase-fuzzfix34-baseline-preinjected2.log), not embedded: wall >30s")
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
    print(f"INFO wall={time.time()-t0:.1f}s seed={SEED} scratch-clean={not WORK.exists()}")
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
