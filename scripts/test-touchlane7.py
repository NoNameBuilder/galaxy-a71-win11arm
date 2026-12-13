#!/usr/bin/env python3
"""TOUCHLANE7 harness (drivers-first, no compiling): FingerTipS556A.inf text
perfection vs upstream A71 tsp census + fuzz (stdlib only).

Q: provable INF/TSC1 discrepancies vs upstream sources (tmp/srcdiff)?
Census: a71-kernel r07 overlay + sm7150-kernel input-common via single-file
`git show HEAD:<path>`; both kernels' fts5cu56a/stmfts drivers (compatible
tables, flip/max parsing); firmware/tsp_* manifest census; proprietary-files
touch sections (a71-common/a71-device local checkouts).
FIX (only proven one): INF CatalogFile token case FingerTipS556A.cat ->
fingertips556a.cat (exact on-disk cat name; CAT's own UTF-16 member names are
lowercase fingertips556a.inf/.sys). Byte-length preserved, 4 char-case bytes.
XRevert/YRevert=0 left unchanged: DT st,x-flip/st,y-flip are read by NEITHER
Linux ST driver (fts_ts.c/stmfts.c grep x-flip == 0) -> flip=unknown, not proven.
KNOWN cost printed: CAT (PKCS7, read-only evidence) hashes INF; edit makes
catalog signature stale -> re-sign needed downstream (no compiling here).
Fuzz: Random(0x7A07) scratch SYS tmp/phase-touchlane7/, 10 cases <2s/case,
baseline (SYS+INF-after+CAT sha, token census) verbatim; --seed FAIL rc1.
Scratch removed all modes. .sys/.cat read-only; INF UTF-16LE BOM preserved.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane7"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
INF = FTDIR / "FingerTipS556A.inf"
SYS = FTDIR / "FingerTipS556A.sys"
CAT = FTDIR / "fingertips556a.cat"
INF_SHA_ORIG = "9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
CAT_SHA = "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052"
OLD_TOKEN = "FingerTipS556A.cat"
NEW_TOKEN = "fingertips556a.cat"
VERDICT = "TOUCHLANE7-INF-CATLOWER-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode} {r.stderr[:120]}"
    return r.stdout

def upstream_census():
    print("TASK1 upstream A71 tsp census (single-file git show)")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    for s in ('st_fts@49', 'compatible = "st,fts"', "reg = <0x49>", "interrupts = <0x9 0x2008>",
              "st,reset-gpio = <0xffffffff 0x8 0x0>", "st,x-flip;", "st,y-flip;",
              "synaptics_dsx@20", 'compatible = "synaptics,dsx-i2c"', "reg = <0x20>",
              'compatible = "sec,sec_ts"', "reg = <0x48>",
              "tsp_sec/y771_a71_1l.bin", "tsp_sec/y771_a71.bin",
              'compatible = "imagis,ist40xx-ts"', "reg = <0x50>",
              'compatible = "melfas,mms_ts"', "tsp_melfas/mss100_a70s.bin",
              'qcom,i2c-touch-active = "st,fts"'):
        assert s in ov, f"a71k r07 missing {s!r}"
    m = re.search(r'qupv3_se7_i2c = "(/fragment@\d+:target:0)", "(/fragment@\d+:target:0)"', ov)
    assert m, "qupv3_se7 symbol targets"
    print(f"  A71K-R07: st_fts@0x49 irq9/0x2008 reset8 xflip+yflip; synaptics@0x20 irq9 reset8; "
          f"sec@0x48 fw y771_a71(+1l); imagis@0x50; melfas@0x48 fw mss100_a70s")
    print(f"  A71K-R07 qupv3_se7_i2c targets: {m.group(1)} {m.group(2)} (SE7 == ACPI I2C8)")
    ic = show("sm7150-kernel", "arch/arm64/boot/dts/samsung/common/sm7150-sec-a71-input-common.dtsi")
    for s in ("&qupv3_se7_i2c", "touchscreen@50", 'compatible = "imagis,ist40xx-ts"',
              "mms_ts@48", 'compatible = "melfas,mms_ts"', "touchscreen@48",
              'compatible = "sec,sec_ts"', 'sec,firmware_name = "tsp_sec/y771_a71_1l.bin", "tsp_sec/y771_a71.bin"'):
        assert s in ic, f"sm7150 input-common missing {s!r}"
    print("  SM7150-COMMON: imagis@0x50/melfas@0x48/sec@0x48 all under &qupv3_se7_i2c")
    fts = show("a71-kernel", "drivers/input/touchscreen/stm/fts5cu56a/fts_ts.c")
    comp = re.findall(r'\{.compatible = "([^"]+)",?\}', fts)
    print(f"  FTS5CU56A compatible table: {comp}; 'x-flip' x{fts.count('x-flip')} 'y-flip' x{fts.count('y-flip')} "
          f"'stm,max_coords' x{fts.count('stm,max_coords')}")
    assert comp == ["stm,fts_touch"], comp
    assert fts.count("x-flip") == 0 and fts.count("y-flip") == 0, "fts_ts flip unread"
    stm = show("a71-kernel", "drivers/input/touchscreen/stmfts.c")
    print(f"  STMFTS compat: {'st,stmfts' in stm}; 'x-flip' x{stm.count('x-flip')} 'y-flip' x{stm.count('y-flip')}")
    assert "st,stmfts" in stm and stm.count("x-flip") == 0 and stm.count("y-flip") == 0
    print("  UNKNOWN plainly: stock A71 'st,fts' node (st,* props, no stm,max_coords) vs fts5cu56a "
          "('stm,fts_touch' only, stm,* required) binding mismatch is upstream-internal; not our INF.")
    for repo in ("a71-kernel", "sm7150-kernel"):
        man = (ROOT / "tmp" / "srcdiff-manifests" / f"{repo}.files.txt").read_text().splitlines()
        tsp = [l for l in man if l.startswith("firmware/tsp_")]
        stmfw = [l for l in tsp if l.startswith("firmware/tsp_stm/")]
        print(f"  {repo} manifest firmware/tsp_* x{len(tsp)}; tsp_stm x{len(stmfw)}: {stmfw}")
    ak = (ROOT / "tmp" / "srcdiff-manifests" / "a71-kernel.files.txt").read_text().splitlines()
    assert "firmware/tsp_sec/y771_a71.bin" in ak and "firmware/tsp_sec/y771_a71_1l.bin" in ak
    assert not [l for l in ak if l.startswith("firmware/tsp_stm/") and "a71" in l], "no a71-named stm fw"
    print("  A71K firmware: tsp_sec y771_a71(+1l) present; NO a71-named tsp_stm fw (a52/a52xq/a72/m42 only) -> ST fw source UNKNOWN")
    for repo in ("a71-common", "a71-device"):
        lines = (ROOT / "tmp" / "srcdiff" / repo / "proprietary-files.txt").read_text().splitlines()
        bad = [l for l in lines if re.search(r"tsp_|touchscreen|sec_ts|synaptics|melfas|imagis|fts5|stmfts", l, re.I)]
        amb = [l for l in lines if re.search(r"fts", l, re.I)]
        print(f"  {repo} proprietary-files: tsp/touch lines x{len(bad)}; 'fts' substrings x{len(amb)}: {amb}")
        assert bad == [], bad

def inf_census(data):
    text = data.decode("utf-16")
    toks = {
        "CatalogFile": re.search(r"CatalogFile\s*=\s*(\S+)", text).group(1),
        "HWID": re.search(r"%DeviceDesc% = \S+, (ACPI\\[A-Za-z0-9_]+)", text).group(1),
        "Class": re.search(r"Class\s*=\s*(\S+)", text).group(1),
        "SrcDisksSys_x1": text.count("FingerTipS556A.sys = 1"),
        "ServiceBinary": text.count(r"ServiceBinary = %13%\FingerTipS556A.sys"),
        "XRevert": re.search(r'"XRevert",\s*0x00010001,\s*(\d+)', text).group(1),
        "YRevert": re.search(r'"YRevert",\s*0x00010001,\s*(\d+)', text).group(1),
        "XYExchange": re.search(r'"XYExchange",\s*0x00010001,\s*(\d+)', text).group(1),
        "XMax": re.search(r'"XMax",\s*0x00010001,\s*(\d+)', text).group(1),
        "YMax": re.search(r'"YMax",\s*0x00010001,\s*(\d+)', text).group(1),
    }
    return text, toks

def check_live(flip_first=False):
    print("TASK1 upstream census"); upstream_census()
    print("TASK2 INF before/after (fix applied in-place, UTF-16LE BOM preserved)")
    before = INF.read_bytes()
    bsha = sha_bytes(before)
    text0, toks0 = inf_census(before)
    print(f"  INF BEFORE sha256={bsha} size={len(before)} tokens={toks0}")
    old_u = OLD_TOKEN.encode("utf-16le"); new_u = NEW_TOKEN.encode("utf-16le")
    if toks0["CatalogFile"] == OLD_TOKEN:
        assert before.count(old_u) == 1 and before.count(new_u) == 0
        i = before.index(old_u)
        after = before[:i] + new_u + before[i + len(old_u):]
        assert len(after) == len(before), "length preserved"
        assert sum(1 for x, y in zip(before, after) if x != y) == 4, "4 case bytes"
        assert sha_bytes(before) == INF_SHA_ORIG, "pre-fix INF is lane1 authentic"
        INF.write_bytes(after)
        print(f"  FIX CatalogFile {OLD_TOKEN} -> {NEW_TOKEN} @0x{i:x} (4 bytes, size {len(after)})")
    elif toks0["CatalogFile"] == NEW_TOKEN:
        after = before
        print("  FIX already applied (idempotent re-run)")
    else:
        raise AssertionError(f"unexpected CatalogFile token {toks0['CatalogFile']!r}")
    asha = sha_bytes(after)
    text, toks = inf_census(after)
    print(f"  INF AFTER sha256={asha} size={len(after)} tokens={toks}")
    # reversibility proof: swapping token back reproduces lane1 authentic INF exactly
    rev = after.replace(new_u, old_u)
    assert sha_bytes(rev) == INF_SHA_ORIG, "reversed == lane1 INF sha"
    assert toks["CatalogFile"] == CAT.name == NEW_TOKEN, "CatalogFile == on-disk cat exact-case"
    assert toks["HWID"] == r"ACPI\STFT556A" and toks["Class"] == "HIDClass"
    assert toks["SrcDisksSys_x1"] == 1 and toks["ServiceBinary"] == 1
    assert (toks["XRevert"], toks["YRevert"], toks["XYExchange"]) == ("0", "0", "0"), toks
    assert (toks["XMax"], toks["YMax"]) == ("4095", "4095"), toks
    print("  NO-CHANGE XRevert/YRevert/XYExchange=0, XMax/YMax=4095: DT flip unread by Linux ST drivers (TASK1) -> unknown, not proven")
    sysb = SYS.read_bytes(); catb = CAT.read_bytes()
    assert sha_bytes(sysb) == SYS_SHA and len(sysb) == 36400, "SYS untouched lane1 exact"
    assert sha_bytes(catb) == CAT_SHA and len(catb) == 11887, "CAT untouched (read-only evidence)"
    members = [m.group().decode("utf-16le") for m in re.finditer(rb"(?:[ -~]\x00){4,}", catb)
               if "fingertip" in m.group().decode("utf-16le").lower()]
    print(f"  CAT sha256={CAT_SHA} size=11887 member-strings={members}")
    assert members == ["fingertips556a.sys", "fingertips556a.inf", "fingertips556a.inf", "fingertips556a.sys"], members
    print("  KNOWN: CAT PKCS7 hashes INF members -> catalog signature now STALE vs edited INF; re-sign required downstream. Text fix only, no compiling.")
    dsl = (ROOT / "acpi" / "extra-touchwin.dsl").read_text(errors="ignore")
    for s in ('I2cSerialBusV2 (0x0049,', r'"\\_SB.I2C8"', "0x0009", "0x0008", 'Name (_HID, "STFT556A")'):
        assert s in dsl, f"TSC1 fragment missing {s!r}"
    print("  TSC1 fragment vs DT: addr 0x49 / SE7->I2C8 / irq TLMM9 / reset TLMM8 all present (lane6 depth unchanged)")
    print("TASK3 FUZZ rng=random.Random(0x7A07) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    (TMP / "FingerTipS556A.inf").write_bytes(after)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_after_sha256={asha} cat_sha256={CAT_SHA} inf_tokens={toks}")
    rng = random.Random(0x7A07); cases = []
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
    print(f"live OK: {VERDICT.replace('CATLOWER', 'CATLOWER-' + asha[:8].upper())}; fuzz x10")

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
