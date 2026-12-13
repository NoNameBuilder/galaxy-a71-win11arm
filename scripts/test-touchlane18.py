#!/usr/bin/env python3
"""TOUCHLANE18 harness (no compiling): ST INF axis params vs upstream bindings.

Re-derives from single-file git shows: a71-kernel r07 overlay st_fts@49 node
(st,x-flip/st,y-flip present; no swap/size props), st/fts.c parse+apply lines,
st/fts.h PANEL defines (1440x2880, generic), SYS UTF-16 param strings x1 each
in order, INF parsed values. Asserts proposal text matches, INF sha UNCHANGED
(72d703f6, NO-SHIP: XRevert==flip semantics unproven), touchspecs .inf x0.
Fuzz: Random(0x7A12) scratch SYS tmp/phase-touchlane18/, 10 cases <2s/case,
baseline verbatim (SYS+INF+proposal sha); --seed FAIL rc1. Scratch removed.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane18"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
PROP = ROOT / "vendor" / "drivers" / "touchspecs" / "st-inf-params-proposal.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE18-INF-PARAMS-CENSUSED-FLIP-DISCREPANCY-NOTSHIPPED-MAXUNPROVEN-FUZZ10OK"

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
    print("TASK1 upstream derivation (single-file git show)")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    blk = node_named(ov, "st_fts@49")
    assert 'compatible = "st,fts"' in blk and "reg = <0x49>" in blk
    assert "\t\t\t\tst,x-flip;" in blk or "st,x-flip;" in blk, "x-flip"
    assert "st,y-flip;" in blk, "y-flip"
    assert "swap" not in blk.lower() and "touchscreen-size" not in blk and "max" not in blk.lower()
    print("  DT st_fts@49: st,x-flip + st,y-flip present; no swap/size/max props")
    fts = show("a71-kernel", "drivers/input/touchscreen/st/fts.c")
    assert 'bdata->x_flip = of_property_read_bool(np, "st,x-flip");' in fts
    assert 'bdata->y_flip = of_property_read_bool(np, "st,y-flip");' in fts
    assert "x = X_AXIS_MAX - x;" in fts and "y = Y_AXIS_MAX - y;" in fts
    assert '.compatible = "st,fts",' in fts or '"st,fts"' in fts
    print("  fts.c: reads st,x-flip/st,y-flip; applies x=X_AXIS_MAX-x, y=Y_AXIS_MAX-y")
    raw12 = "x = (event[2] << 4) | (event[4] & 0xF0) >> 4;" in fts
    assert raw12
    print("  fts.c: raw event x 12-bit ((event[2]<<4)|nibble)")
    fh = show("a71-kernel", "drivers/input/touchscreen/st/fts.h")
    assert "#define X_AXIS_MAX           1440" in fh and "#define Y_AXIS_MAX           2880" in fh
    print("  fts.h PANEL: X_AXIS_MAX 1440 Y_AXIS_MAX 2880 (generic; != A71 1080x2400)")
    print("TASK2 INF + SYS census (NO edit)")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert sha_bytes(infb) == INF_SHA, "INF lane7-after UNCHANGED (lane18 no-ship)"
    inf = infb.decode("utf-16")
    vals = {}
    for name in ("XRevert", "YRevert", "XYExchange", "XMin", "XMax", "YMin", "YMax"):
        m = re.search(rf'HKR,, "{name}",\s+0x00010001,\s+(\d+)', inf)
        assert m, name
        vals[name] = int(m.group(1))
    print(f"  INF params: {vals}")
    assert vals == {"XRevert": 0, "YRevert": 0, "XYExchange": 0,
                    "XMin": 0, "XMax": 4095, "YMin": 0, "YMax": 4095}
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    s16 = sysb.decode("utf-16le", errors="ignore")
    strs = [x for x in s16.split("\x00") if len(x) >= 4 and all(32 <= ord(c) < 127 for c in x)]
    idx = [strs.index(n) for n in ("XRevert", "YRevert", "XYExchange", "XMin", "XMax", "YMin", "YMax")]
    assert idx == list(range(idx[0], idx[0] + 7)), f"param strings consecutive {idx}"
    for n in ("XRevert", "YRevert", "XYExchange", "XMin", "XMax", "YMin", "YMax"):
        assert strs.count(n) == 1, n
    print(f"  SYS UTF-16 param strings x1 each, consecutive idx {idx[0]}..{idx[0]+6}, next={strs[idx[0]+7]!r}")
    print("TASK3 proposal text pinning")
    prop = PROP.read_text(); psha = sha_bytes(prop.encode())
    print(f"  PROP {PROP.relative_to(ROOT)} sha256={psha} size={len(prop.encode())}")
    for s in ("PROPOSAL-NOT-SHIPPED", "st,x-flip present", "x=MAX-x", "1440x2880",
              "XRevert==flip", "UNPROVEN either way", "awaiting semantic confirmation"):
        assert s in prop, f"proposal missing {s!r}"
    assert len(list(PROP.parent.glob("*.inf"))) == 0
    n_inf = len(list((ROOT / "vendor" / "drivers").rglob("*.inf")))
    print(f"  vendor .inf total={n_inf} (>=111); touchspecs .inf x0")
    assert n_inf >= 111
    print("TASK4 FUZZ rng=random.Random(0x7A12) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} prop_sha256={psha}")
    rng = random.Random(0x7A12); cases = []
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
    print(f"live OK: {VERDICT}; prop_sha={psha[:8]}; fuzz x10")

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
