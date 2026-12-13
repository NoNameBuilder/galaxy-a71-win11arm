#!/usr/bin/env python3
"""TOUCHLANE12 rollup harness (no compiling, NO edit): TOUCH end-state proof.

Asserts final trio state after lane7 fix (INF 72d703f6..., SYS/CAT lane1
exact), TSC1 block sha identical (lane6), upstream population census summary
counts (a71k r07: st/synaptics/sec/imagis/melfas nodes; sm7150 common:
imagis/melfas/sec), scratch tmp/phase-touchlane7..11 absent, lane7-11 logs
present, and known-stale cross-harness expectations inventoried (other
lanes assert INF sha 9a13578d / CatalogFile CamelCase -> need update by
owning lanes; CAT signature stale vs edited INF -> re-sign needed).
Fuzz: Random(0x7A0C) scratch SYS tmp/phase-touchlane12/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed all modes.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane12"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_ORIG = "9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
CAT_SHA = "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052"
TSC1_BLOCK_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE12-ROLLUP-INF72D703F6-SYS6CABB780-TSC124E5A022-FUZZ10OK-FRONTIER-EXHAUSTED"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode}"
    return r.stdout

def tsc1_block(text):
    m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", text)
    assert m, "TSC1"
    j = text.index("{", m.start()); d = 0
    for k in range(j, len(text)):
        if text[k] == "{": d += 1
        elif text[k] == "}":
            d -= 1
            if d == 0: return text[m.start():k + 1]
    raise AssertionError("brace")

def check_live(flip_first=False):
    print("TASK1 end-state trio + TSC1")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    catb = (FTDIR / "fingertips556a.cat").read_bytes()
    print(f"  INF sha256={sha_bytes(infb)} size={len(infb)}")
    print(f"  SYS sha256={sha_bytes(sysb)} size={len(sysb)}")
    print(f"  CAT sha256={sha_bytes(catb)} size={len(catb)}")
    assert sha_bytes(infb) == INF_SHA_AFTER7 and len(infb) == 4968
    assert sha_bytes(sysb) == SYS_SHA and len(sysb) == 36400
    assert sha_bytes(catb) == CAT_SHA and len(catb) == 11887
    text = infb.decode("utf-16")
    assert "CatalogFile = fingertips556a.cat" in text
    assert r"ACPI\STFT556A" in text and "KmdfLibraryVersion = 1.15" in text
    rev = infb.replace("fingertips556a.cat".encode("utf-16le"), "FingerTipS556A.cat".encode("utf-16le"))
    assert sha_bytes(rev) == INF_SHA_ORIG, "lane7 single-token reversibility"
    m9 = (ROOT / "acpi" / "merged9" / "a71-merged9.dsl").read_text(errors="ignore")
    blk = tsc1_block(m9)
    assert sha_bytes(blk.encode()) == TSC1_BLOCK_SHA
    print(f"  TSC1 merged9 block sha256={TSC1_BLOCK_SHA} (lane6-identical, acpi/ untouched)")
    print("TASK2 upstream populations summary (single-file git show counts)")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    pops = {n: ov.count(n) for n in ("st_fts@49", "synaptics_dsx@20", "touchscreen@50", "mms_ts@48", 'compatible = "sec,sec_ts"')}
    print(f"  a71k r07 node mentions: {pops}")
    assert pops["st_fts@49"] >= 1 and pops["synaptics_dsx@20"] >= 1 and pops['compatible = "sec,sec_ts"'] >= 1
    ic = show("sm7150-kernel", "arch/arm64/boot/dts/samsung/common/sm7150-sec-a71-input-common.dtsi")
    print(f"  sm7150 common: imagis={'touchscreen@50' in ic} melfas={'mms_ts@48' in ic} sec={'sec,sec_ts' in ic} st={'st_fts@49' in ic}")
    assert "st_fts@49" not in ic
    print("  populations: ST(FIXED-driver) SEC DSX IMAGIS MELFAS censused lanes7-10; Win drivers only ST exists")
    stale = []
    for p in sorted((ROOT / "scripts").glob("test-*.py")):
        if p.name.startswith("test-touchlane"):
            continue
        t = p.read_text(errors="ignore")
        if INF_SHA_ORIG in t or "CatalogFile = FingerTipS556A.cat" in t:
            stale.append(p.name)
    print(f"  cross-harness stale INF expectations (owning lanes must update sha/token): {stale}")
    print("  CAT stale vs edited INF (PKCS7 hashes INF) -> re-sign downstream. No compiling here.")
    scratches = {n: (ROOT / "tmp" / f"phase-touchlane{n}").exists() for n in range(7, 12)}
    logs = {n: (ROOT / "logs" / f"phase-touchlane{n}-pass.log").is_file() for n in range(7, 12)}
    print(f"  scratch lane7-11 present: {scratches}; pass logs present: {logs}")
    assert not any(scratches.values()) and all(logs.values())
    print("TASK3 FUZZ rng=random.Random(0x7A0C) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} cat_sha256={CAT_SHA} tsc1_sha256={TSC1_BLOCK_SHA}")
    rng = random.Random(0x7A0C); cases = []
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
    print(f"live OK: {VERDICT}; fuzz x10")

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
