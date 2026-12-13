#!/usr/bin/env python3
"""FINGERPRINTLANE29 harness: fingerprint sysfs DEVICE_ATTR census vs init rc.
Read-only git show a71-kernel et5xx-spi.c/et7xx-spi.c/gw9558x_common.c DEVICE_ATTR
lines+modes, vs local a71-common init rc chown node sets (both files x11).
Pins: et5xx x7 (base5+intcnt/resetcnt 0664, no position/rb), et7xx x7 (base5+
position/rb 0444, no intcnt/resetcnt), gw9558 x9 (union); rc x11 = gw union +
{cbgecnt,wuhbtest} defined by NONE of the 3 drivers (orphan chowns plainly).
Fuzz Random(0xF129) mutated scratch fetched et7xx-spi.c copies <=2s/case, baseline verbatim.
Seed --seed flips et7xx attr count 7->8 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane29/ only, removed all modes. No compiling."""
import pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane29"
A71 = ROOT / "tmp/srcdiff/a71-kernel"; C = ROOT / "tmp/srcdiff/a71-common"
VERDICT = "FINGERPRINTLANE29-SYSFS-ATTR-UNION-RC11-ORPHAN-CBGE-WUHB"
EXPECT = {
 "drivers/fingerprint/et5xx-spi.c": {"bfs_values": "0444", "type_check": "0444", "vendor": "0444", "name": "0444", "adm": "0444", "intcnt": "0664", "resetcnt": "0664"},
 "drivers/fingerprint/et7xx-spi.c": {"bfs_values": "0444", "type_check": "0444", "vendor": "0444", "name": "0444", "adm": "0444", "position": "0444", "rb": "0444"},
 "drivers/fingerprint/gw9558x_common.c": {"bfs_values": "0444", "type_check": "0444", "vendor": "0444", "name": "0444", "adm": "0444", "intcnt": "0664", "resetcnt": "0664", "position": "0444", "rb": "0444"}}

def show(path):
    r = subprocess.run(["git", "-C", str(A71), "show", f"HEAD:{path}"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, f"git show {path} rc={r.returncode}: {r.stderr[:200]}"
    return r.stdout

def attrs(txt):
    return {m.group(1): m.group(2) for m in re.finditer(r"DEVICE_ATTR\((\w+),\s*(\d{4}),", txt)}

def check_live(flip=False):
    got = {}
    for path, want in EXPECT.items():
        g = attrs(show(path))
        exp_n = len(want) + 1 if (flip and "et7xx" in path) else len(want)
        assert len(g) == exp_n, f"{path} attrs {len(g)} baseline{len(want)} (seed flips et7xx)"
        assert g == want, (path, g)
        got[path] = g
        print(f"TASK1 {path.split('/')[-1]} DEVICE_ATTR x{len(g)} verbatim modes {g}")
    union = set().union(*[set(g) for g in got.values()])
    assert union == {"bfs_values", "type_check", "vendor", "name", "adm", "intcnt", "resetcnt", "position", "rb"}, union
    print(f"TASK1 3-driver union x{len(union)} verbatim; et5xx lacks position/rb, et7xx lacks intcnt/resetcnt, gw9558x has union x9 plainly")
    rcsets = {}
    for rc in ("init/fingerprint_common.rc", "init/init.fingerprint.rc"):
        nodes = set(re.findall(r"/sys/class/fingerprint/fingerprint/(\w+)", (C/rc).read_text(errors="ignore")))
        rcsets[rc] = nodes
    assert rcsets["init/fingerprint_common.rc"] == rcsets["init/init.fingerprint.rc"] and len(rcsets["init/fingerprint_common.rc"]) == 11
    orphan = rcsets["init/fingerprint_common.rc"] - union
    assert orphan == {"cbgecnt", "wuhbtest"}, orphan
    print(f"TASK1 rc chown sets x11 identical both files verbatim == union9 + orphan {{cbgecnt,wuhbtest}}: defined by NONE of et5xx/et7xx/gw9558x in a71-kernel tree plainly (other/older driver source unknown host-side; init chown of absent node is no-op-tolerated presumably)")
    print("TASK2 FUZZ rng=random.Random(0xF129) mutated scratch fetched et7xx-spi.c copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    et = show("drivers/fingerprint/et7xx-spi.c")
    (TMP/"fetched.c").write_text(et)
    def cnt(txt): return len(attrs(txt))
    assert cnt(et) == 7
    print("  BASELINE verbatim et7xx DEVICE_ATTR x7")
    rng = random.Random(0xF129); cases = []
    for i in range(6): cases.append((f"trunc{i}", et[:rng.randrange(4096, len(et))]))
    for i in range(6):
        mm = bytearray(et.encode())
        for _ in range(rng.randrange(1, 5)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", mm.decode(errors="ignore")))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.c"; cp.write_text(data, errors="ignore"); ts = time.monotonic()
        c = cnt(cp.read_text(errors="ignore")); el = time.monotonic() - ts
        assert el < 2.0 and c <= 10, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} attrs->{c} (base7) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: et7xx attr expectation 7->8\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
