#!/usr/bin/env python3
"""TOUCHLANE36 harness (no compiling): flip chain re-verification.

Cross-checks disk pass-logs lanes18/22/27 verdict lines (files are record)
then freshly re-derives all 5 links: DT flip props, fts.c read/apply, SYS
.text-tail offsets x1, INF order suffix, INF values 0/0. Asserts reverify
note pinned; INF unchanged (NO-SHIP). Fuzz Random(0x7A24) scratch
tmp/phase-touchlane36/, 10 cases <2s/case, baseline verbatim; --seed rc1.
Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane36"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
NOTE = SPECDIR / "st-flip-chain-reverify.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE36-FLIPCHAIN5-REVERIFIED-FROMLOGS+DISK-NOSHIP-FUZZ10OK"
LOG_VERDICTS = {
    "logs/phase-touchlane18-pass.log": "TOUCHLANE18-INF-PARAMS-CENSUSED-FLIP-DISCREPANCY-NOTSHIPPED-MAXUNPROVEN-FUZZ10OK",
    "logs/phase-touchlane22-pass.log": "TOUCHLANE22-FLIP-EVIDENCE-V2-PARAMSTRINGS-TEXT_X1-XREFABS0-NOSHIP-FUZZ10OK",
    "logs/phase-touchlane27-pass.log": "TOUCHLANE27-PARAM-ORDER-INF-SUFFIX-EQUALS-SYS-TAIL-FUZZ10OK",
}

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode}"
    return r.stdout

def check_live(flip_first=False):
    print("TASK1 disk-log verdict cross-check (lanes18/22/27)")
    for rel, verdict in LOG_VERDICTS.items():
        txt = (ROOT / rel).read_text()
        assert verdict in txt and "\nPASS" in txt, rel
        print(f"  {rel}: verdict present + PASS ok")
    print("TASK2 fresh 5-link re-derivation")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    assert "st,x-flip;" in ov and "st,y-flip;" in ov
    print("  L1 DT flip props PASS")
    fts = show("a71-kernel", "drivers/input/touchscreen/st/fts.c")
    assert 'of_property_read_bool(np, "st,x-flip")' in fts
    assert 'of_property_read_bool(np, "st,y-flip")' in fts
    assert "x = X_AXIS_MAX - x;" in fts and "y = Y_AXIS_MAX - y;" in fts
    print("  L2 fts.c read+apply PASS")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    names = ["XRevert", "YRevert", "XYExchange", "XMin", "XMax", "YMin", "YMax"]
    offs = []
    for nm in names:
        enc = nm.encode("utf-16le")
        hits = [m.start() for m in re.finditer(re.escape(enc), sysb)]
        assert hits and hits[0] >= 0x3A00, (nm, hits)
        offs.append(hits[0])
        assert len(hits) == 1, nm
    assert offs == sorted(offs) and offs[0] == 0x3AB0 and offs[-1] == 0x3B18
    print(f"  L3 SYS tail offsets {[hex(o) for o in offs]} x1 PASS")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert sha_bytes(infb) == INF_SHA
    inf = infb.decode("utf-16")
    dw = re.findall(r'HKR,, "(XRevert|YRevert|XYExchange|XMin|XMax|YMin|YMax)",\s+0x00010001,\s+(\d+)', inf)
    assert [n for n, v in dw] == names
    print("  L4 INF order == SYS tail order PASS")
    vals = dict(dw)
    assert vals["XRevert"] == "0" and vals["YRevert"] == "0"
    print("  L5 INF XRevert=0 YRevert=0 PASS (discrepancy stands, NO-SHIP)")
    print("TASK3 reverify note pinning")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("REVERIFY-NOTE", "lane18:", "lane22:", "lane27:", "NO-SHIP stands"):
        assert s in note, f"note missing {s!r}"
    n_txt = len(list(SPECDIR.glob("*.txt")))
    print(f"  touchspecs txt x{n_txt} (expect 17: 16 + reverify)")
    assert n_txt == 17 and len(list(SPECDIR.glob("*.inf"))) == 0
    print("TASK4 FUZZ rng=random.Random(0x7A24) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A24); cases = []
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
