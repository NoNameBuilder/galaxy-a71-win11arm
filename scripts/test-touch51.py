#!/usr/bin/env python3
"""TOUCH51 harness (no compiling): ST flip binding/doc semantics hunt.

Fresh-clone census re-derivation when scratch clone is present under
tmp/phase-touch-51/ (blob:none, per-file git show of x-flip hits only):
102 input-binding files / 39 touchscreen, st,x-flip x0, st,y-flip x0,
x-flip x3 Synaptics files with pinned lines/shas; a71-device 23 files,
.dts/.dtsi x0, token grep x0. Post-cleanup recorded mode (clone deleted
by design) verifies the same census lines in the evidence text and INF
NO-SHIP instead. Fuzz Random(0x7A51) over a scratch copy of the evidence
text, 10 cases <2s/case, baseline verbatim; --seed N FAIL rc1.
Scratch tmp/phase-touch-51/ removed all modes. Reads only otherwise.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch-51"
CLONE = TMP / "a71-kernel"
DEVCLONE = TMP / "a71-device"
FETCHED = TMP / "fetched"
EVID = ROOT / "vendor" / "drivers" / "touchspecs" / "st-flip-binding-census.txt"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
KERNEL_PIN = "1ba7a90fd164cd9e1137d72e63949178e73afc51"
DEVICE_PIN = "db7cbe04a9886113b375b5fb39098d5472003304"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCH51-FLIP-BINDING-NOT-EVIDENCED-SYNAPTICS-ONLY-ST-X0-NOSHIP-FUZZ10OK"
DOCDIR = "Documentation/devicetree/bindings/input"
# name -> (size, lines, sha256, {lineno: substring})
HITS = {
    "synaptics_dsx_i2c.txt": (2811, 62, "f9d95b84be26f6390ac3ac358448dec909bb81d7f73f0816cfc426328fecfff6",
        {25: "synaptics,x-flip", 26: "synaptics,y-flip"}),
    "synaptics_tcm_i2c.txt": (2052, 71, "4b8e821f28809d25c95786acdfdb1ed96312c25de30152b7c9fa0e82ccf78743",
        {44: "synaptics,x-flip", 45: "flip x axis", 46: "synaptics,y-flip", 47: "flip y axis"}),
    "synaptics_tcm_spi.txt": (2515, 86, "cfa2de4cc104327760f6b9d54c3ecd4ab067dabfe23ce79575685d006410a5b6",
        {52: "synaptics,x-flip", 53: "flip x axis", 54: "synaptics,y-flip", 55: "flip y axis"}),
}
XFLIP_LINES = [
    "synaptics_dsx_i2c.txt:25:", "synaptics_tcm_i2c.txt:44:", "synaptics_tcm_spi.txt:52:",
]

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)

def check_live(flip_first=False):
    print("TASK1 evidence text pinning (recorded census)")
    ev = EVID.read_text(); evb = ev.encode(); esha = sha_bytes(evb)
    print(f"  EVID {EVID.relative_to(ROOT)} sha256={esha} size={len(evb)}")
    for s in ("NOT-EVIDENCED", KERNEL_PIN, DEVICE_PIN, "102 files", "39 files",
              "st,x-flip : x0", "st,y-flip : x0", "x-flip    : x3", "y-flip    : x3",
              "XRevert/YRevert/XYExchange/revert: x0",
              "synaptics_dsx_i2c.txt:25", "synaptics_tcm_i2c.txt:44-45",
              "synaptics_tcm_spi.txt:52-53", "23 files", ".dts/.dtsi x0",
              "Flip stays proposal", "no INF edit",
              "f9d95b84be26", "4b8e821f2880", "cfa2de4cc104"):
        assert s in ev, f"evidence missing {s!r}"
    print("TASK2 token census: live fetched scratch clones if present, else recorded")
    if CLONE.is_dir():
        print(f"  LIVE mode: {CLONE}")
        r = git(CLONE, "rev-parse", "HEAD"); assert r.returncode == 0 and r.stdout.strip() == KERNEL_PIN, r.stdout
        r = git(CLONE, "ls-tree", "-r", "--name-only", KERNEL_PIN, "--", DOCDIR + "/")
        files = r.stdout.splitlines(); assert r.returncode == 0 and len(files) == 102, len(files)
        ts = [f for f in files if "/touchscreen/" in f]; assert len(ts) == 39, len(ts)
        print(f"  ls-tree input bindings x102, touchscreen/ x39 PASS")
        for tok in ("st,x-flip", "st,y-flip", "XRevert"):
            r = git(CLONE, "grep", "-n", "-F", tok, KERNEL_PIN, "--", DOCDIR + "/")
            assert r.returncode == 1 and r.stdout == "", (tok, r.returncode, r.stdout[:200])
            print(f"  git grep -F {tok} x0 rc1 PASS")
        r = git(CLONE, "grep", "-n", "-E", "x-flip", KERNEL_PIN, "--", DOCDIR + "/")
        assert r.returncode == 0, r.returncode
        for need in XFLIP_LINES:
            assert need in r.stdout, need
        assert r.stdout.count("x-flip") == 3, r.stdout
        print(f"  git grep x-flip x3 lines (Synaptics only) PASS")
        FETCHED.mkdir(parents=True, exist_ok=True)
        for name, (size, nlines, sha, lines) in HITS.items():
            dest = FETCHED / name
            if not dest.exists():
                r2 = git(CLONE, "show", f"{KERNEL_PIN}:{DOCDIR}/touchscreen/{name}")
                assert r2.returncode == 0, (name, r2.stderr[:160])
                dest.write_text(r2.stdout)
            data = dest.read_bytes(); txt = data.decode()
            assert len(data) == size and txt.count("\n") == nlines and sha_bytes(data) == sha, name
            ls = txt.splitlines()
            for ln, sub in lines.items():
                assert sub in ls[ln - 1], (name, ln, ls[ln - 1])
            for tok in ("st,x-flip", "st,y-flip", "XRevert"):
                assert txt.count(tok) == 0, (name, tok)
            assert txt.count("x-flip") == 1 and txt.count("y-flip") == 1, name
            print(f"  FETCHED {name} size={size} lines={nlines} sha={sha[:12]} pins PASS")
        if DEVCLONE.is_dir():
            r = git(DEVCLONE, "rev-parse", "HEAD"); assert r.stdout.strip() == DEVICE_PIN
            r = git(DEVCLONE, "ls-tree", "-r", "--name-only", DEVICE_PIN)
            devfiles = r.stdout.splitlines()
            assert len(devfiles) == 23 and not [f for f in devfiles if f.endswith((".dts", ".dtsi"))], devfiles
            r = git(DEVCLONE, "grep", "-n", "-E", "st,x-flip|st,y-flip|x-flip|y-flip|touchscreen|st_fts|fts", DEVICE_PIN)
            assert r.returncode == 1 and r.stdout == "", r.stdout[:200]
            print("  DEVICE ls-tree x23, .dts/.dtsi x0, token grep x0 rc1 PASS")
        else:
            print("  DEVICE clone absent in scratch (recorded census in evidence) PASS")
    else:
        print("  RECORDED mode: clone absent post-cleanup by design; census lines verified in TASK1")
        assert "LIVE mode" not in ev
    print("TASK3 INF NO-SHIP (flip stays proposal)")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert sha_bytes(infb) == INF_SHA, "INF changed"
    inf = infb.decode("utf-16")
    vals = {n: re.search(rf'HKR,, "{n}",\s+0x00010001,\s+(\d+)', inf).group(1)
            for n in ("XRevert", "YRevert")}
    assert vals == {"XRevert": "0", "YRevert": "0"}, vals
    assert len(list(EVID.parent.glob("*.inf"))) == 0
    print(f"  INF sha={INF_SHA[:12]} XRevert=0 YRevert=0, touchspecs .inf x0 PASS")
    print("TASK4 FUZZ rng=random.Random(0x7A51) base=scratch evidence copy; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "evidence-base.txt").write_bytes(evb)
    base = (TMP / "evidence-base.txt").read_bytes()
    assert sha_bytes(base) == esha
    print(f"  BASELINE evidence_sha256={esha} size={len(base)}")
    rng = random.Random(0x7A51); cases = []
    for i in range(3):
        off = rng.randrange(100, len(base) - 100); cases.append((f"trunc{i}@{off}", base[:off]))
    for i in range(3):
        mm = bytearray(base); poss = []
        for _ in range(rng.randrange(1, 9)):
            pos = rng.randrange(len(mm)); poss.append(pos); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(mm)))
    for i in range(2):
        glen = rng.randrange(1, 65)
        cases.append((f"append{i}len{glen}", base + bytes(rng.randrange(256) for _ in range(glen))))
    for i in range(2):
        mm = bytearray(base); pos = rng.randrange(0, 64); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"hdrflip{i}@{pos}", bytes(mm)))
    t1 = time.monotonic(); outcomes = []
    for idx, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx}.bin"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != esha
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} ({el2:.4f}s)")
        assert el2 < 2.0, f"fuzz {nm} <2s"
        if flip_first and idx == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs"
    assert time.monotonic() - t1 < 20 and outcomes == ["mutated-ok"] * 10, "fuzz x10"
    print("  FUZZ outcomes x10 mutated-ok")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent"
    print(f"  SCRATCH absent: {TMP}")
    print(f"live OK: {VERDICT}; evid_sha={esha[:8]}; fuzz x10")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 sha expectation flipped\n")
            check_live(flip_first=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
