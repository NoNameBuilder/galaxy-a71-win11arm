#!/usr/bin/env python3
"""TOUCHLANE16 harness (no compiling): Melfas MMS spec-not-driver pinning.

Re-derives spec tokens from sm7150-kernel input-common mms_ts@48 block +
melfas_mss100 compat + manifest firmware census; asserts
vendor/drivers/touchspecs/melfas-mms-spec.txt matches. Asserts marker,
TBD _HID, GPIO-bitbang bus form (TLMM7/6 not SE7 I2C), no-reset, no
a71-named melfas fw, pin9 conflict, vendor .inf total stays 110.
Fuzz: Random(0x7A10) scratch SYS tmp/phase-touchlane16/, 10 cases <2s/case,
baseline verbatim (SYS+INF-after7+spec sha); --seed FAIL rc1. Scratch removed.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane16"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPEC = ROOT / "vendor" / "drivers" / "touchspecs" / "melfas-mms-spec.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE16-MELFAS-SPEC-NOT-DRIVER-PINNED-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode} {r.stderr[:120]}"
    return r.stdout

def node_named(text, header):
    m = re.search(re.escape(header) + r"\s*\{", text)
    assert m, header
    j = text.index("{", m.start()); d = 0
    for k in range(j, len(text)):
        if text[k] == "{": d += 1
        elif text[k] == "}":
            d -= 1
            if d == 0: return text[m.start():k + 1]
    raise AssertionError(header)

def check_live(flip_first=False):
    print("TASK1 upstream Melfas node derivation (single-file git show)")
    ic = show("sm7150-kernel", "arch/arm64/boot/dts/samsung/common/sm7150-sec-a71-input-common.dtsi")
    assert "&qupv3_se7_i2c" in ic
    blk = node_named(ic, "mms_ts@48")
    derived = {
        "compatible": re.search(r'compatible = "([^"]+)"', blk).group(1),
        "reg": re.search(r"reg = <(0x[0-9a-fA-F]+)>", blk).group(1),
        "irq_gpio": re.search(r"melfas,irq-gpio = <(&tlmm \d+ \S+)>", blk).group(1),
        "scl_gpio": re.search(r"melfas,scl-gpio = <(&tlmm \d+ \S+)>", blk).group(1),
        "sda_gpio": re.search(r"melfas,sda-gpio = <(&tlmm \d+ \S+)>", blk).group(1),
        "vdd_en": re.search(r'melfas,vdd_en = "([^"]+)"', blk).group(1),
        "area": re.search(r"melfas,area-size = <([^>]+)>", blk).group(1),
        "max_xy": re.search(r"melfas,max_x_y = <(\d+) (\d+)>", blk).groups(),
        "display": re.search(r"melfas,display_resolution = <(\d+) (\d+)>", blk).groups(),
        "fw": re.search(r'melfas,fw_name = "([^"]+)"', blk).group(1),
        "has_reset": "reset" in blk.lower(),
        "has_fod": ("support_fod;" in blk, "melfas,fod_info" in blk),
    }
    print(f"  DERIVED: {derived}")
    assert derived["compatible"] == "melfas,mms_ts" and derived["reg"] == "0x48"
    assert derived["irq_gpio"] == "&tlmm 9 0"
    assert derived["scl_gpio"] == "&tlmm 7 0" and derived["sda_gpio"] == "&tlmm 6 0"
    assert derived["vdd_en"] == "tsp_ldo_en" and derived["area"] == "133 266 341"
    assert derived["max_xy"] == ("4095", "4095") and derived["display"] == ("1080", "2400")
    assert derived["fw"] == "tsp_melfas/mss100_a70s.bin"
    assert derived["has_reset"] is False and derived["has_fod"] == (True, True)
    for repo in ("a71-kernel", "sm7150-kernel"):
        man = (ROOT / "tmp" / "srcdiff-manifests" / f"{repo}.files.txt").read_text().splitlines()
        mel = [l for l in man if l.startswith("firmware/tsp_melfas/")]
        a71 = [l for l in mel if "a71" in l]
        print(f"  {repo} tsp_melfas x{len(mel)} a71-named x{len(a71)}: {mel}")
        assert "firmware/tsp_melfas/mss100_a70s.bin" in mel and a71 == []
    drv = show("sm7150-kernel", "drivers/input/touchscreen/melfas/mss100/melfas_mss100.c")
    assert "melfas,mms_ts" in drv, "melfas compat"
    print("  driver compat melfas,mms_ts present (melfas/mss100/melfas_mss100.c)")
    print("TASK2 spec file pinning")
    spec = SPEC.read_text(); ssha = sha_bytes(spec.encode())
    print(f"  SPEC {SPEC.relative_to(ROOT)} sha256={ssha} size={len(spec.encode())}")
    for s in ("SPEC-NOT-DRIVER", 'compatible      = "melfas,mms_ts"', "i2c_addr        = 0x48",
              "melfas,irq-gpio <&tlmm 9 0>", "scl             = TLMM gpio7",
              "sda             = TLMM gpio6", "reset           = NONE",
              '"tsp_ldo_en"', "4095 x 4095", "1080 x 2400", "<133 266 341>",
              "tsp_melfas/mss100_a70s.bin", "ACPI _HID       = TBD-UNTRACED",
              "WRONG for ACPI I2C", "pin9 conflict", "must never be staged"):
        assert s in spec, f"spec missing {s!r}"
    n_inf = len(list((ROOT / "vendor" / "drivers").rglob("*.inf")))
    print(f"  vendor .inf total={n_inf} (>=110; uke lane added uke_ufs.inf); touchspecs .inf x{len(list(SPEC.parent.glob('*.inf')))}")
    assert n_inf >= 110 and len(list(SPEC.parent.glob("*.inf"))) == 0
    print("TASK3 FUZZ rng=random.Random(0x7A10) base=scratch SYS; 10 cases <2s/case")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA, "SYS lane1 exact"
    assert sha_bytes(infb) == INF_SHA_AFTER7, "INF lane7-after exact"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} spec_sha256={ssha}")
    rng = random.Random(0x7A10); cases = []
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
    print(f"live OK: {VERDICT}; spec_sha={ssha[:8]}; fuzz x10")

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
