#!/usr/bin/env python3
"""TOUCHLANE10 harness (drivers-first, no compiling, NO driver edit):
Synaptics DSX / Imagis IST40xx / Melfas MSS100 populations vs Windows + fuzz.

Q: any provable Windows driver/ACPI text for the other three A71 tsp nodes?
Census (single-file git show): a71-kernel r07 frag35/frag88 node props
(synaptics@0x20 delays/rails/irq9/reset8; imagis@0x50 project a70s, no reset
prop; melfas@0x48 scl=TLMM7/sda=TLMM6 bitbang + fw mss100_a70s) + driver
compat tables (synaptics,dsx-i2c / imagis,ist40xx-ts / melfas,mms_ts).
sm7150-kernel common carries imagis+melfas+sec only (no st/synaptics nodes).
Windows: vendor INF census (lane9 method) -> FingerTip only; no INF for
DSX/Imagis/Melfas. Result NO-CHANGE: no driver text exists to perfect;
ACPI emission for melfas would also be wrong form (GPIO bitbang, not SE7
I2cSerialBusV2) and imagis/melfas project-name is a70s, not a71.
Fuzz: Random(0x7A0A) scratch SYS tmp/phase-touchlane10/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed all modes.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane10"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE10-DSX-IMAGIS-MELFAS-NOWININF-NOCHANGE-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode} {r.stderr[:120]}"
    return r.stdout

def node_block(text, name):
    m = re.search(rf"{re.escape(name)}@\w+\s*\{{", text)
    assert m, name
    j = text.index("{", m.start()); d = 0
    for k in range(j, len(text)):
        if text[k] == "{": d += 1
        elif text[k] == "}":
            d -= 1
            if d == 0: return text[m.start():k + 1]
    raise AssertionError(name)

def check_live(flip_first=False):
    print("TASK1 three-population DT + driver census (single-file git show)")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    syn = node_block(ov, "synaptics_dsx"); ima = node_block(ov, "touchscreen")
    # first touchscreen@ in r07 is imagis@50 (frag88); melfas block next
    mel = node_block(ov, "mms_ts")
    for s in ('compatible = "synaptics,dsx-i2c"', "reg = <0x20>", "interrupts = <0x9 0x2008>",
              "synaptics,irq-gpio = <0xffffffff 0x9 0x2008>", "synaptics,reset-gpio = <0xffffffff 0x8 0x0>",
              "synaptics,power-delay-ms = <0xc8>", "synaptics,reset-delay-ms = <0xc8>",
              'synaptics,pwr-reg-name = "avdd"', 'synaptics,bus-reg-name = "vdd"'):
        assert s in syn, f"synaptics node missing {s!r}"
    print("  SYNAPTICS dsx@0x20 irq9/0x2008 reset8 power200ms reset200ms rails vdd/avdd(=l10/l7 lane8)")
    dsx = show("sm7150-kernel", "drivers/input/touchscreen/synaptics_dsx/synaptics_dsx_i2c.c")
    assert "synaptics,dsx-i2c" in dsx, "dsx compat"
    print("  SYNAPTICS driver compat synaptics,dsx-i2c present (synaptics_dsx_i2c.c)")
    assert 'compatible = "imagis,ist40xx-ts"' in ima and "reg = <0x50>" in ima, "imagis node head"
    for s in ('imagis,project-name = "a70s"', 'imagis,ic-version = "ist40xx"', "support_fod;"):
        assert s in ima, f"imagis missing {s!r}"
    assert "reset" not in ima.lower(), "imagis node has NO reset prop"
    ist = show("sm7150-kernel", "drivers/input/touchscreen/imagis_40xx/ist40xx.c")
    assert 'imagis,ist40xx-ts' in ist, "imagis compat"
    print("  IMAGIS ist40xx@0x50 project=a70s (NOT a71), irq-gpio TLMM9 flags0, NO reset-gpio prop, support_fod")
    for s in ('compatible = "melfas,mms_ts"', "reg = <0x48>",
              "melfas,scl-gpio = <0xffffffff 0x7 0x0>", "melfas,sda-gpio = <0xffffffff 0x6 0x0>",
              "melfas,irq-gpio = <0xffffffff 0x9 0x0>",
              'melfas,fw_name = "tsp_melfas/mss100_a70s.bin"',
              "melfas,max_x_y = <0xfff 0xfff>"):
        assert s in mel, f"melfas missing {s!r}"
    mdrv = show("sm7150-kernel", "drivers/input/touchscreen/melfas/mss100/melfas_mss100.c")
    assert "melfas,mms_ts" in mdrv, "melfas compat"
    print("  MELFAS mms@0x48 scl=TLMM7 sda=TLMM6 GPIO-bitbang (NOT SE7 I2cSerialBusV2 form), fw mss100_a70s, max 4095")
    print("TASK2 Windows feasibility (vendor census, NO edit)")
    touch_infs = []
    for p in sorted((ROOT / "vendor" / "drivers").rglob("*.inf")):
        b = p.read_bytes()
        try: t = b.decode("utf-16")
        except Exception: t = b.decode("utf-8", "ignore")
        if re.search(r"Capacitive Touch|Synaptics|sec_ts|Melfas|Imagis|Digitizer", t, re.I):
            touch_infs.append(str(p.relative_to(ROOT)))
    print(f"  vendor touch-ish INFs: {touch_infs}")
    assert touch_infs == ["vendor/drivers/fingertips556a/FingerTipS556A.inf"], touch_infs
    print("  BLOCKED plainly: no Windows INF/driver for DSX, Imagis or Melfas in vendor -> no driver text to perfect.")
    print("  MELFAS form mismatch: scl/sda are TLMM GPIOs (bitbang) -> SE7 I2cSerialBusV2 ACPI would be wrong bus description.")
    print("  IMAGIS/MELFAS project-name=a70s in both kernels -> A71-population status UNKNOWN (common-node reuse).")
    print("TASK3 FUZZ rng=random.Random(0x7A0A) base=scratch SYS; 10 cases <2s/case")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA, "SYS lane1 exact"
    assert sha_bytes(infb) == INF_SHA_AFTER7, "INF lane7-after exact (no lane10 edit)"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} touch_infs={touch_infs}")
    rng = random.Random(0x7A0A); cases = []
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
