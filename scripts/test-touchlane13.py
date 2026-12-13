#!/usr/bin/env python3
"""TOUCHLANE13 harness (no compiling): SEC Y771 spec-not-driver text pinning.

Re-derives every spec token from upstream single-file fetches (sm7150-kernel
input-common dtsi node block + sec_ts.c irq/fod lines, a71-kernel manifest
firmware presence) and asserts vendor/drivers/touchspecs/sec-y771-spec.txt
matches exactly on the pinned fields. Asserts SPEC-NOT-DRIVER marker, _HID
TBD-UNTRACED, pin9-conflict line, NO reset prop upstream, and that the spec
adds zero .inf files under vendor/drivers (total stays 110).
Fuzz: Random(0x7A0D) scratch SYS tmp/phase-touchlane13/, 10 cases <2s/case,
baseline (SYS+INF-after7+spec sha) verbatim; --seed FAIL rc1.
Scratch removed all modes. Driver binaries/ACPI read-only; spec is text only.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane13"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPEC = ROOT / "vendor" / "drivers" / "touchspecs" / "sec-y771-spec.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE13-SEC-SPEC-NOT-DRIVER-PINNED-SYS6CABB780-FUZZ10OK"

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
    print("TASK1 upstream SEC node derivation (single-file git show)")
    ic = show("sm7150-kernel", "arch/arm64/boot/dts/samsung/common/sm7150-sec-a71-input-common.dtsi")
    assert "&qupv3_se7_i2c" in ic
    blk = node_block(ic, "touchscreen")
    # first touchscreen@48 is SEC (imagis is @50 earlier by name touchscreen@50: node_block regex name@\w+ matches first touchscreen@50)
    blk48 = None
    for m in re.finditer(r"touchscreen@48\s*\{", ic):
        j = ic.index("{", m.start()); d = 0
        for k in range(j, len(ic)):
            if ic[k] == "{": d += 1
            elif ic[k] == "}":
                d -= 1
                if d == 0: blk48 = ic[m.start():k + 1]; break
        break
    assert blk48, "sec touchscreen@48 block"
    derived = {
        "compatible": re.search(r'compatible = "([^"]+)"', blk48).group(1),
        "reg": re.search(r"reg = <(0x[0-9a-fA-F]+)>", blk48).group(1),
        "irq_type": re.search(r"sec,irq_type = <(0x[0-9a-fA-F]+)>", blk48).group(1),
        "irq_gpio": re.search(r"sec,irq_gpio = <&tlmm (\d+) (0x[0-9a-fA-F]+)>", blk48).groups(),
        "dvdd_gpio": re.search(r"sec,dvdd_gpio = <&pm6150_gpios (\d+) (\d+)>", blk48).groups(),
        "max_coords": re.search(r"sec,max_coords = <(\d+) (\d+)>", blk48).groups(),
        "firmware": re.findall(r'"(tsp_sec/[^"]+)"', blk48),
        "project": re.findall(r'sec,project_name = "([^"]+)", "([^"]+)"', blk48)[0],
        "has_reset": "reset" in blk48.lower(),
        "has_fod": ("support_fod;" in blk48, "support_fod_gesture;" in blk48),
    }
    print(f"  DERIVED: {derived}")
    assert derived["compatible"] == "sec,sec_ts" and derived["reg"] == "0x48"
    assert derived["irq_type"] == "0x2008" and derived["irq_gpio"] == ("9", "0x2008")
    assert derived["dvdd_gpio"] == ("4", "0")
    assert derived["max_coords"] == ("4096", "4096")
    assert derived["firmware"] == ["tsp_sec/y771_a71_1l.bin", "tsp_sec/y771_a71.bin"]
    assert derived["project"] == ("A71", "A715")
    assert derived["has_reset"] is False and derived["has_fod"] == (True, True)
    man = (ROOT / "tmp" / "srcdiff-manifests" / "a71-kernel.files.txt").read_text().splitlines()
    assert all(f"firmware/{fw}" in man for fw in derived["firmware"])
    print("  firmware tsp_sec/y771_a71(+1l) present in a71-kernel manifest")
    c = show("sm7150-kernel", "drivers/input/touchscreen/sec_ts/y771/sec_ts.c")
    assert '{ .compatible = "sec,sec_ts",}' in c
    assert "pdata->irq_type = IRQF_TRIGGER_LOW | IRQF_ONESHOT;" in c
    assert "DEVICE_ATTR(fod_pressed, S_IRUGO, sec_ts_fod_pressed_show, NULL);" in c
    print("  driver: compat sec,sec_ts; irq fallback TRIGGER_LOW|ONESHOT; fod_pressed attr present")
    print("TASK2 spec file pinning")
    spec = SPEC.read_text()
    ssha = sha_bytes(spec.encode())
    print(f"  SPEC {SPEC.relative_to(ROOT)} sha256={ssha} size={len(spec.encode())}")
    for s in ("SPEC-NOT-DRIVER", 'compatible      = "sec,sec_ts"', "i2c_addr        = 0x48",
              "irq_type 0x2008", "TLMM gpio9", "reset           = NONE",
              "dvdd            = pm6150_gpios gpio4", 'avdd            = "tsp_ldo_avdd"',
              "4096 x 4096", '"tsp_sec/y771_a71_1l.bin" first', '"A71", "A715"',
              "ACPI _HID       = TBD-UNTRACED", "pin9 conflict", "TSC1 _CRS already claims TLMM9",
              "must never be staged"):
        assert s in spec, f"spec missing {s!r}"
    # every derived token appears verbatim in spec
    for tok in (derived["compatible"], derived["reg"], derived["irq_type"],
                derived["firmware"][0], derived["firmware"][1], derived["project"][0], derived["project"][1]):
        assert tok in spec, f"derived token {tok!r} not in spec"
    n_inf = len(list((ROOT / "vendor" / "drivers").rglob("*.inf")))
    n_spec_inf = len(list(SPEC.parent.glob("*.inf")))
    print(f"  vendor .inf total={n_inf} (expect 110); touchspecs .inf x{n_spec_inf}")
    assert n_inf == 110 and n_spec_inf == 0, "spec adds no INF"
    print("TASK3 FUZZ rng=random.Random(0x7A0D) base=scratch SYS; 10 cases <2s/case")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA, "SYS lane1 exact"
    assert sha_bytes(infb) == INF_SHA_AFTER7, "INF lane7-after exact"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} spec_sha256={ssha}")
    rng = random.Random(0x7A0D); cases = []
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
