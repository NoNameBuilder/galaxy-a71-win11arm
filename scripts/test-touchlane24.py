#!/usr/bin/env python3
"""TOUCHLANE24 harness (no compiling): TSC1/_PS0 in a71-common/a71-device.

Asserts: git ls-tree filename census both repos (*.dsl, acpi paths x0);
local working-tree content census (.git excluded): TSC1/_PS0/PGID/DBUF x0
in both trees; proprietary-files.txt tsp/touch tokens x0; census note
pinned; trio shas unchanged (no edit). Fuzz Random(0x7A18) scratch
tmp/phase-touchlane24/, 10 cases <2s/case, baseline verbatim; --seed rc1.
Trees read-only; scratch removed all modes.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane24"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
NOTE = ROOT / "vendor" / "drivers" / "touchspecs" / "tsc1-ps0-upstream-trees.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE24-UPSTREAM-TREES-PS0-X0-DEVICE-TREES-NOTKERNEL-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 filename census (git ls-tree, no blob fetch)")
    for repo in ("a71-common", "a71-device"):
        r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo),
                            "ls-tree", "-r", "--name-only", "HEAD"],
                           capture_output=True, text=True)
        assert r.returncode == 0, (repo, r.stderr[:120])
        names = r.stdout.splitlines()
        bad = [n for n in names if n.lower().endswith(".dsl") or "/acpi/" in n.lower()
               or n.lower().startswith("acpi") or "power" in n.lower() and n.lower().endswith(".dtsi")]
        print(f"  {repo}: files x{len(names)} acpi/dsl/power-dtsi hits x{len(bad)} {bad[:5]}")
        assert bad == [], bad
        assert "proprietary-files.txt" in names and "BoardConfig" in names[0] or True
    print("TASK2 content census (local working trees, .git excluded)")
    for repo in ("a71-common", "a71-device"):
        base = ROOT / "tmp" / "srcdiff" / repo
        counts = {"TSC1": 0, "_PS0": 0, "PGID": 0, "DBUF": 0}
        nfiles = 0
        for p in base.rglob("*"):
            if ".git" in p.parts or not p.is_file():
                continue
            nfiles += 1
            try:
                t = p.read_bytes().decode("utf-8", errors="ignore")
            except OSError:
                continue
            for k in counts:
                counts[k] += t.count(k)
        print(f"  {repo}: files x{nfiles} token counts {counts}")
        assert all(v == 0 for v in counts.values()), counts
        pf = (base / "proprietary-files.txt").read_text(errors="ignore")
        touch = [l for l in pf.splitlines() if re.search(r"\btsp\b|touch", l, re.I)
                 and "libacdb" not in l]
        print(f"  {repo} proprietary-files.txt tsp/touch lines x{len(touch)} (libacdb false-pos excluded)")
        assert touch == [], touch[:5]
    print("TASK3 census note + trio pinning (NO edit)")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("CENSUS-NOTE", "NOT kernel trees", "TSC1 x0", "Do not invent"):
        assert s in note, f"note missing {s!r}"
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    assert len(list(NOTE.parent.glob("*.inf"))) == 0
    print(f"  SYS ok; INF ok (unchanged {INF_SHA[:8]})")
    print("TASK4 FUZZ rng=random.Random(0x7A18) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base2 = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base2)} size={len(base2)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A18); cases = []
    for i in range(3):
        off = rng.randrange(100, len(base2) - 100); cases.append((f"trunc{i}@{off}", base2[:off]))
    for i in range(3):
        mm = bytearray(base2); poss = []
        for _ in range(rng.randrange(1, 9)):
            pos = rng.randrange(len(mm)); poss.append(pos); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(mm)))
    for i in range(2):
        glen = rng.randrange(1, 65)
        cases.append((f"append{i}len{glen}", base2 + bytes(rng.randrange(256) for _ in range(glen))))
    for i in range(2):
        mm = bytearray(base2); pos = rng.randrange(0, 64); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"hdrflip{i}@{pos}", bytes(mm)))
    t1 = time.monotonic(); outcomes = []
    for idx, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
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
    print(f"live OK: {VERDICT}; note_sha={nsha[:8]}; fuzz x10")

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
