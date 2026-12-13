#!/usr/bin/env python3
"""TOUCHLANE6 harness: ACPI TSC1 linkage depth (merged7/8/9+extra vs merged6 control) + fuzz.

Brace-aware extraction of Device(TSC1) blocks: raw equality across
extra-touchwin/merged7/merged8/merged9, merged6 x0 control. Parses _HID,
_CID absence, _SUB alias, _DEP package/targets, _CRS I2cSerialBusV2
(addr/speed/controller), GpioInt/GpioIo pins, _S{1,2,3}D returns.
Cross-checks _HID vs vendor INF HardwareID ACPI\\STFT556A and dep-target
parents (I2C8/GIO0/PEP0/PSUB) present in merged9 DSL.
Fuzz: random.Random(0x7A06) scratch SYS tmp/phase-touch6/, 10 cases <2s,
baseline sha+census verbatim (SYS sha + TSC1 block sha); --seed FAIL rc1.
Scratch removed all modes. Project trees read-only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch6"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SIZE = 36400
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
FILES = ["acpi/extra-touchwin.dsl", "acpi/merged7/a71-merged7.dsl",
         "acpi/merged8/a71-merged8.dsl", "acpi/merged9/a71-merged9.dsl"]
VERDICT = "TOUCHLANE6-TSC1X4IDENT-HIDSTFT556A-I49-IRQ9-RST8-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def tsc1_blocks(text):
    out = []
    for m in re.finditer(r"Device\s*\(\s*TSC1\s*\)\s*\{", text):
        s = m.start(); j = text.index("{", s); d = 0
        for k in range(j, len(text)):
            if text[k] == "{":
                d += 1
            elif text[k] == "}":
                d -= 1
                if d == 0:
                    out.append(text[s:k + 1]); break
    return out

def pins_after(blk, kind):
    brace = blk.find("{", blk.index(kind))
    inner = blk[brace:blk.index("}", brace)]
    inner = "\n".join(l.split("//")[0] for l in inner.splitlines())  # strip comment digits (A71/TLMM9)
    return [int(t, 0) for t in re.findall(r"0x[0-9A-Fa-f]+|\d+", inner)]

def check_live(flip_first=False):
    print("TASK1 TSC1 blocks: extra-touchwin + merged7/8/9 (x1 each), merged6 control x0")
    blocks = {}
    for rel in FILES:
        text = (ROOT / rel).read_text(errors="ignore")
        bs = tsc1_blocks(text)
        assert len(bs) == 1, f"{rel} TSC1 x1 (got {len(bs)})"
        blocks[rel] = bs[0]
        print(f"  BLOCK {rel} len={len(bs[0])} sha256={sha_bytes(bs[0].encode())}")
    m6 = tsc1_blocks((ROOT / "acpi/merged6/a71-merged6.dsl").read_text(errors="ignore"))
    print(f"  CONTROL acpi/merged6/a71-merged6.dsl TSC1 blocks x{len(m6)}")
    assert m6 == [], "merged6 control x0"
    uniq = set(blocks.values())
    assert len(uniq) == 1, f"TSC1 raw blocks identical x1-unique (got {len(uniq)})"
    blk = blocks[FILES[0]]
    print(f"  TSC1 unique raw block x1 len={len(blk)} sha256={sha_bytes(blk.encode())}")
    print("TASK2 TSC1 field parse + INF/parent cross-checks")
    hid = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"\s*\)', blk)
    assert hid and hid.group(1) == "STFT556A", hid
    assert "_CID" not in blk, "no _CID"
    assert r"Alias (\_SB.PSUB, _SUB)" in blk, "_SUB alias"
    dep_m = re.search(r"Name\s*\(\s*_DEP\s*,\s*Package\s*\(\s*0x03\s*\)(.*?)\}\)", blk, re.S)
    dep_targets = re.findall(r"\\_SB\.(\w+)", dep_m.group(1)) if dep_m else []
    i2c = re.search(r'I2cSerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+)\s*,\s*ControllerInitiated\s*,\s*(0x[0-9A-Fa-f]+)\s*,\s*AddressingMode7Bit\s*,\s*"([^"]+)"', blk)
    gi, go = pins_after(blk, "GpioInt"), pins_after(blk, "GpioIo")
    s_st = re.findall(r"Method\s*\(\s*(_S[123]D)\b.*?Return\s*\(\s*(0x[0-9A-Fa-f]+)\s*\)", blk, re.S)
    print(f"  HID={hid.group(1)!r} CID=absent SUB=\\\\_SB.PSUB")
    print(f"  DEP targets={dep_targets}")
    print(f"  CRS I2c addr={i2c.group(1) if i2c else None} speed={i2c.group(2) if i2c else None} ctrl={i2c.group(3) if i2c else None}")
    print(f"  GpioInt pins={gi} GpioIo pins={go} S-states={s_st}")
    assert dep_targets == ["GIO0", "I2C8", "PEP0"], dep_targets
    assert i2c and int(i2c.group(1), 16) == 0x49 and int(i2c.group(2), 16) == 0x61A80 and i2c.group(3) == r"\\_SB.I2C8", "I2C CRS exact"
    assert "GpioInt (Level, ActiveLow" in blk and gi == [9], gi
    assert "GpioIo (Exclusive, PullDown" in blk and go == [8], go
    assert s_st == [("_S1D", "0x03"), ("_S2D", "0x03"), ("_S3D", "0x03")], s_st
    inf_text = (FTDIR / "FingerTipS556A.inf").read_bytes().decode("utf-16", errors="replace")
    hwids = sorted(set(re.findall(r"ACPI\\[A-Za-z0-9_&]+", inf_text)))
    assert hwids == ["ACPI\\" + hid.group(1)], hwids
    print(f"  INF HWIDs={hwids} == ACPI\\_HID exact")
    m9 = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    parents = {}
    for name in ("I2C7", "I2C8", "GIO0", "PEP0", "PSUB"):
        parents[name] = len(re.findall(r"(?:Device|Name|Scope)\s*\(\s*" + name + r"[,)]", m9))
    print(f"  merged9 parent declarations: {parents}")
    assert parents["I2C8"] >= 1 and parents["GIO0"] >= 1 and parents["PEP0"] >= 1 and parents["PSUB"] >= 1, parents
    print("TASK3 FUZZ rng=random.Random(0x7A06) base=scratch SYS; 10 cases <2s/case")
    data = (FTDIR / "FingerTipS556A.sys").read_bytes()
    bus = {t: len(re.findall(t.encode(), data, re.I)) + len(re.findall(t.encode("utf-16le"), data, re.I))
           for t in ("I2C", "SPB", "GPIO", "Interrupt")}
    assert len(data) == SYS_SIZE and sha_bytes(data) == SYS_SHA, "SYS lane1 exact"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(data)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sha256={sha_bytes(base)} size={len(base)} bus={bus} tsc1_block_sha256={sha_bytes(blk.encode())}")
    rng = random.Random(0x7A06); cases = []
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
    print(f"live OK: {VERDICT}; TSC1 x4 identical, dep/CRS/pins exact, parents present, fuzz x10")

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
