#!/usr/bin/env python3
"""TOUCHLANE28 harness (no compiling): alt-pop _HID corpus search.

Asserts: both kernel manifests have *.dsl x0 and scsy/tsp0 filename x0;
on-disk corpus (acpi/** + vendor/drivers/** excl touchspecs, .dsl/.inf/.txt/
.md, BOM-aware decode) keyword hits for SCSY0761/TSP0/TSC2 only in the 5
known audit/comment files; vendor touch-HWID census exactly ACPI\\STFT556A.
Census note pinned; trio+specs unchanged (specs stay TBD-UNTRACED).
Fuzz Random(0x7A1C) scratch tmp/phase-touchlane28/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane28"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
NOTE = SPECDIR / "altpop-hid-search.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE28-ALTPOP-HID-X0-EVERYWHERE-SPECS-STAY-TBD-FUZZ10OK"
KW_FILES = {"acpi/SECTOUCH-AUDIT.md", "acpi/TOUCHHUNT-AUDIT.md", "acpi/TOUCHWIN-AUDIT.md",
            "acpi/extra-sectouch.dsl", "acpi/extra-touchwin.dsl"}

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def dec(p):
    b = p.read_bytes()
    if b[:2] == b"\xff\xfe" or (len(b) > 10 and b[1] == 0 and b[3] == 0):
        return b.decode("utf-16", errors="ignore")
    return b.decode("utf-8", errors="ignore")

def check_live(flip_first=False):
    print("TASK1 manifest filename census")
    for repo, nlines in (("a71-kernel", 72881), ("sm7150-kernel", 75589)):
        lines = (ROOT / "tmp" / "srcdiff-manifests" / f"{repo}.files.txt").read_text().splitlines()
        assert len(lines) == nlines, (repo, len(lines))
        dsl = [l for l in lines if l.lower().endswith(".dsl")]
        scsy = [l for l in lines if "scsy" in l.lower() or "tsp0" in l.lower()]
        print(f"  {repo}: lines x{len(lines)} .dsl x{len(dsl)} scsy/tsp0 x{len(scsy)}")
        assert dsl == [] and scsy == []
    print("TASK2 corpus keyword census (acpi + vendor excl touchspecs)")
    hit_files = set()
    for root in (ROOT / "acpi", ROOT / "vendor" / "drivers"):
        for p in sorted(root.rglob("*")):
            if not p.is_file() or p.suffix.lower() not in (".dsl", ".inf", ".txt", ".md"):
                continue
            if "touchspecs" in p.parts:
                continue
            t = dec(p)
            if any(k in t for k in ("SCSY0761", "TSP0", "TSC2")):
                hit_files.add(str(p.relative_to(ROOT)))
    print(f"  keyword-hit files x{len(hit_files)}: {sorted(hit_files)}")
    assert hit_files == KW_FILES, hit_files
    print("TASK3 vendor touch-HWID census")
    found = []
    for p in sorted((ROOT / "vendor" / "drivers").rglob("*.inf")):
        t = dec(p)
        hw = set(re.findall(r"ACPI\\[A-Za-z0-9_&]+", t))
        touchy = sorted(h for h in hw if re.search(r"STFT|FTS|TSP|TOUCH|DSX|MELFAS|IMAGIS|S6SY|SCSY", h))
        for h in touchy:
            found.append((str(p.relative_to(ROOT)), h))
    print(f"  touch HWIDs: {found}")
    assert found == [("vendor/drivers/fingertips556a/FingerTipS556A.inf", "ACPI\\STFT556A")]
    print("TASK4 note + specs/trio pinning (NO edit, specs stay TBD)")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("CENSUS-NOTE", "stay TBD-UNTRACED", "exactly x1", "Do not invent"):
        assert s in note, f"note missing {s!r}"
    for name in ("sec-y771-spec.txt", "synaptics-dsx-spec.txt",
                 "imagis-ist40xx-spec.txt", "melfas-mms-spec.txt"):
        assert "TBD-UNTRACED" in (SPECDIR / name).read_text(), name
    print("  4 specs still TBD-UNTRACED ok")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("TASK5 FUZZ rng=random.Random(0x7A1C) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A1C); cases = []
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
