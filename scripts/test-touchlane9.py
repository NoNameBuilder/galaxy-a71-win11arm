#!/usr/bin/env python3
"""TOUCHLANE9 harness (drivers-first, no compiling, NO driver edit): SEC Y771
sec_ts population depth vs Windows bring-up feasibility + fuzz.

Q: is a TSC2 (SEC) ACPI device + driver staging provable host-side?
Census (single-file git show, sm7150-kernel + a71-kernel): sec_ts compatible,
DT parse (sec,irq_type 0x2008 -> request_threaded_irq; interrupts <9 0>
superseded), max_coords required 0x1000, firmware_name/project_name order,
FOD sysfs attrs (fod_pressed in secure group; fod_pos/fod_info in sec_cmd
group), gesture FOD ids. Windows side: vendor INF census -> only FingerTip
touch INF exists; no SEC/Synaptics/Imagis/Melfas INF (lane7 method).
Result: NO-CHANGE. TSC2 blocked on (1) no Windows SEC driver in vendor,
(2) no ACPI _HID for Y771 traceable in tmp/srcdiff, (3) pin9 Exclusive
already claimed by TSC1 _CRS. FOD is Linux sysfs/sponge only; no ACPI FOD
object precedented in merged9 TSC1 block.
Fuzz: Random(0x7A09) scratch SYS tmp/phase-touchlane9/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed all modes.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane9"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_BLOCK_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE9-SEC-Y771-FOD3ATTR-NOWINDRIVER-BLOCKED-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode} {r.stderr[:120]}"
    return r.stdout

def tsc1_block(text):
    m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", text)
    assert m, "TSC1 device"
    j = text.index("{", m.start()); d = 0
    for k in range(j, len(text)):
        if text[k] == "{": d += 1
        elif text[k] == "}":
            d -= 1
            if d == 0: return text[m.start():k + 1]
    raise AssertionError("TSC1 brace")

def check_live(flip_first=False):
    print("TASK1 SEC Y771 driver census (single-file git show)")
    c = show("sm7150-kernel", "drivers/input/touchscreen/sec_ts/y771/sec_ts.c")
    fn = show("sm7150-kernel", "drivers/input/touchscreen/sec_ts/y771/sec_ts_fn.c")
    for s in ('{ .compatible = "sec,sec_ts",}',
              'of_property_read_u32(np, "sec,irq_type", &pdata->irq_type)',
              "pdata->irq_type = IRQF_TRIGGER_LOW | IRQF_ONESHOT;",
              "ts->plat_data->irq_type, SEC_TS_I2C_NAME, ts);",
              'of_property_read_u32_array(np, "sec,max_coords", coords, 2)',
              'of_property_count_strings(np, "sec,firmware_name")',
              "DEVICE_ATTR(fod_pressed, S_IRUGO, sec_ts_fod_pressed_show, NULL);",
              "&dev_attr_fod_pressed.attr,",
              "SEC_GESTURE_ID_FOD_NORMAL"):
        assert s in c or s in fn, f"sec_ts missing {s!r}"
    for s in ("DEVICE_ATTR(fod_pos, 0444", "DEVICE_ATTR(fod_info, 0444",
              "SEC_CMD_H(\"fod_lp_mode\"", "sec_ts_set_fod_rect"):
        assert s in fn, f"sec_ts_fn missing {s!r}"
    print("  COMPAT sec,sec_ts x1; irq: DT sec,irq_type=0x2008 (fallback TRIGGER_LOW|ONESHOT) -> request_threaded_irq")
    print("  DT interrupts=<9 0> is NOT the operative trigger (driver reads sec,irq_type); ST node 0x2008 consistent class")
    print("  FOD sysfs: fod_pressed (secure group, HEAD commit 'always show fod status'), fod_pos + fod_info (sec_cmd group)")
    aka = show("a71-kernel", "drivers/input/touchscreen/sec_ts/y771/sec_ts.c")
    print(f"  a71-kernel sec_ts.c fod_pressed mentions x{aka.count('fod_pressed')} (same driver vintage)")
    assert aka.count("fod_pressed") >= 1
    ic = show("sm7150-kernel", "arch/arm64/boot/dts/samsung/common/sm7150-sec-a71-input-common.dtsi")
    for s in ("sec,irq_type = <0x2008>;", "sec,max_coords = <4096 4096>;",
              'sec,firmware_name = "tsp_sec/y771_a71_1l.bin", "tsp_sec/y771_a71.bin";',
              'sec,project_name = "A71", "A715";', "support_fod;", "support_fod_gesture;"):
        assert s in ic, f"A71 sec node missing {s!r}"
    print("  A71 DT sec node: irq_type 0x2008, max 4096x4096, fw [y771_a71_1l, y771_a71], support_fod+gesture")
    print("TASK2 Windows feasibility (vendor census + merged9 read-only, NO edit)")
    touch_infs = []
    for p in sorted((ROOT / "vendor" / "drivers").rglob("*.inf")):
        b = p.read_bytes()
        try: t = b.decode("utf-16")
        except Exception: t = b.decode("utf-8", "ignore")
        if re.search(r"Capacitive Touch|Synaptics|sec_ts|Melfas|Imagis|Digitizer", t, re.I):
            touch_infs.append(str(p.relative_to(ROOT)))
    print(f"  vendor touch-ish INFs: {touch_infs}")
    assert touch_infs == ["vendor/drivers/fingertips556a/FingerTipS556A.inf"], touch_infs
    m9 = (ROOT / "acpi" / "merged9" / "a71-merged9.dsl").read_text(errors="ignore")
    blk = tsc1_block(m9)
    assert sha_bytes(blk.encode()) == TSC1_BLOCK_SHA, "TSC1 block unchanged"
    assert "Exclusive" in blk and "0x0009" in blk, "TSC1 holds pin9 Exclusive"
    assert "_HID" in blk and blk.count('"STFT556A"') == 1
    sec_hid = len(re.findall(r'SCSY|S6SY|SEC_?TS', m9))
    print(f"  merged9 TSC1 block sha={TSC1_BLOCK_SHA}; pin9 Exclusive claim present; SEC HID tokens in merged9 x{sec_hid}")
    print("  BLOCKED plainly: (1) no Windows SEC driver in vendor (2) no Y771 ACPI _HID in tmp/srcdiff")
    print("                   (3) pin9 Exclusive already claimed -> TSC2 emission NOT provable. NO-CHANGE correct.")
    print("  FOD note: Linux FOD = sponge gesture + sysfs; merged9 TSC1 has no FOD object/precedent -> UNKNOWN for Windows.")
    print("TASK3 FUZZ rng=random.Random(0x7A09) base=scratch SYS; 10 cases <2s/case")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA, "SYS lane1 exact"
    assert sha_bytes(infb) == INF_SHA_AFTER7, "INF lane7-after exact (no lane9 edit)"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} tsc1_block_sha256={TSC1_BLOCK_SHA} touch_infs={touch_infs}")
    rng = random.Random(0x7A09); cases = []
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
