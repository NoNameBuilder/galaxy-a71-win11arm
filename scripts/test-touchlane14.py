#!/usr/bin/env python3
"""TOUCHLANE14 harness (no compiling): Synaptics DSX spec-not-driver pinning.

Re-derives spec tokens from a71-kernel r07 overlay synaptics_dsx@20 block +
synaptics_dsx_i2c.c compat + manifest tsp_synaptics absence; asserts
vendor/drivers/touchspecs/synaptics-dsx-spec.txt matches. Asserts
SPEC-NOT-DRIVER marker, TBD-UNTRACED _HID, dual pin9+pin8 conflict vs TSC1,
zero new .inf under vendor (total 110).
Fuzz: Random(0x7A0E) scratch SYS tmp/phase-touchlane14/, 10 cases <2s/case,
baseline (SYS+INF-after7+spec sha) verbatim; --seed FAIL rc1.
Scratch removed all modes. Spec is text only; binaries/ACPI read-only.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane14"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPEC = ROOT / "vendor" / "drivers" / "touchspecs" / "synaptics-dsx-spec.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE14-DSX-SPEC-NOT-DRIVER-PINNED-SYS6CABB780-FUZZ10OK"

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
    print("TASK1 upstream DSX node derivation (single-file git show)")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    assert 'qcom,i2c-touch-active = "st,fts"' in ov and "fragment@35" in ov
    blk = node_block(ov, "synaptics_dsx")
    derived = {
        "compatible": re.search(r'compatible = "([^"]+)"', blk).group(1),
        "reg": re.search(r"reg = <(0x[0-9a-fA-F]+)>", blk).group(1),
        "interrupts": re.search(r"interrupts = <(0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+)>", blk).groups(),
        "irq_gpio": re.search(r"synaptics,irq-gpio = <0xffffffff (0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+)>", blk).groups(),
        "reset_gpio": re.search(r"synaptics,reset-gpio = <0xffffffff (0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+)>", blk).groups(),
        "power_delay": re.search(r"synaptics,power-delay-ms = <(0x[0-9a-fA-F]+)>", blk).group(1),
        "reset_delay": re.search(r"synaptics,reset-delay-ms = <(0x[0-9a-fA-F]+)>", blk).group(1),
        "reset_active": re.search(r"synaptics,reset-active-ms = <(0x[0-9a-fA-F]+)>", blk).group(1),
        "ub_addr": re.search(r"synaptics,ub-i2c-addr = <(0x[0-9a-fA-F]+)>", blk).group(1),
        "max_y_2d": re.search(r"synaptics,max-y-for-2d = <(0x[0-9a-fA-F]+)>", blk).group(1),
        "pwr_reg": re.search(r'synaptics,pwr-reg-name = "([^"]+)"', blk).group(1),
        "bus_reg": re.search(r'synaptics,bus-reg-name = "([^"]+)"', blk).group(1),
        "has_fod": "fod" in blk.lower(),
    }
    print(f"  DERIVED: {derived}")
    assert derived["compatible"] == "synaptics,dsx-i2c" and derived["reg"] == "0x20"
    assert derived["interrupts"] == ("0x9", "0x2008") == derived["irq_gpio"]
    assert derived["reset_gpio"] == ("0x8", "0x0")
    assert derived["power_delay"] == derived["reset_delay"] == "0xc8" and derived["reset_active"] == "0x14"
    assert derived["ub_addr"] == "0x20" and derived["max_y_2d"] == "0x86f"
    assert (derived["pwr_reg"], derived["bus_reg"]) == ("avdd", "vdd")
    assert derived["has_fod"] is False, "no fod prop in DSX node"
    for s in ('pm6150_l10 = "/fragment@35/__overlay__/st_fts@49:vdd-supply:0", "/fragment@35/__overlay__/synaptics_dsx@20:vdd-supply:0";',
              'pm6150l_l7 = "/fragment@35/__overlay__/st_fts@49:avdd-supply:0", "/fragment@35/__overlay__/synaptics_dsx@20:avdd-supply:0", "/fragment@123:target:0";'):
        assert s in ov, f"rail symbol missing {s[:50]!r}"
    print("  rail symbols: synaptics vdd->pm6150_l10, avdd->pm6150l_l7 (lane8 defs)")
    drv = show("sm7150-kernel", "drivers/input/touchscreen/synaptics_dsx/synaptics_dsx_i2c.c")
    assert "synaptics,dsx-i2c" in drv, "dsx compat string"
    print("  driver compat synaptics,dsx-i2c present in synaptics_dsx_i2c.c")
    for repo in ("a71-kernel", "sm7150-kernel"):
        man = (ROOT / "tmp" / "srcdiff-manifests" / f"{repo}.files.txt").read_text().splitlines()
        tsp = [l for l in man if l.startswith("firmware/tsp_synaptics")]
        print(f"  {repo} manifest firmware/tsp_synaptics x{len(tsp)}")
        assert tsp == [], tsp
    print("TASK2 spec file pinning")
    spec = SPEC.read_text(); ssha = sha_bytes(spec.encode())
    print(f"  SPEC {SPEC.relative_to(ROOT)} sha256={ssha} size={len(spec.encode())}")
    for s in ("SPEC-NOT-DRIVER", 'compatible      = "synaptics,dsx-i2c"', "i2c_addr        = 0x20",
              "irq             = TLMM gpio9 flags 0x2008", "reset           = TLMM gpio8 flags 0x0",
              "power-delay 200ms (0xc8)", "reset-active 20ms (0x14)",
              '"vdd" -> pm6150_l10', '"avdd" -> pm6150l_l7', "0x86f (2159",
              "ACPI _HID       = TBD-UNTRACED", "TLMM8", "GpioIo Exclusive",
              "must never be staged"):
        assert s in spec, f"spec missing {s!r}"
    for tok in (derived["compatible"], derived["reg"], derived["max_y_2d"], derived["ub_addr"]):
        assert tok in spec, f"derived token {tok!r} not in spec"
    n_inf = len(list((ROOT / "vendor" / "drivers").rglob("*.inf")))
    print(f"  vendor .inf total={n_inf} (expect 110); touchspecs .inf x{len(list(SPEC.parent.glob(chr(42)+'.inf')))}")
    assert n_inf == 110 and len(list(SPEC.parent.glob("*.inf"))) == 0, "spec adds no INF"
    print("TASK3 FUZZ rng=random.Random(0x7A0E) base=scratch SYS; 10 cases <2s/case")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA, "SYS lane1 exact"
    assert sha_bytes(infb) == INF_SHA_AFTER7, "INF lane7-after exact"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} spec_sha256={ssha}")
    rng = random.Random(0x7A0E); cases = []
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
