#!/usr/bin/env python3
"""FINGERPRINTLANE54 harness: TrEE INF service-binary existence re-proof.
Pins verbatim: ServiceBinary %13%\\QcTrEE7150.sys L81, DisplayName SVCDESC,
CopyFiles/SourceDisksFiles x6 all exist on disk (sys+5 mbn), absent mbns x3
(apttestapp/dxhdcp2/pr_3_wp) not in CopyFiles, SYS PE machine 0xaa64.
Fuzz Random(0xF154) mutated scratch INF copies <=2s/case, baseline verbatim.
Seed --seed flips ServiceBinary filename expectation -> FAIL rc1.
Scratch tmp/phase-fingerprintlane54/ only, removed all modes. No compiling."""
import hashlib, pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane54"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE54-SVCBINARY-EXISTS-REPROOF"
COPY6 = ["rtic.mbn", "hdcpsrm.mbn", "hdcp2p2.mbn", "hdcp1.mbn", "fingerpr.mbn", "QcTrEE7150.sys"]

def check_live(flip=False):
    inf_b = (BASE/"QcTrEE7150.inf").read_bytes(); inf = inf_b.decode("utf-16"); lines = inf.splitlines()
    exp_bin = r"ServiceBinary  = %13%\QcTrEE8150.sys" if flip else r"ServiceBinary  = %13%\QcTrEE7150.sys"
    assert lines[80].strip() == exp_bin, (lines[80], "seed flips ServiceBinary stem 7150->8150")
    assert lines[76].strip() == "DisplayName    = %QcTrEE.SVCDESC%"
    copysec = [l.strip() for l in lines[46:53] if l.strip()]
    assert copysec == COPY6, copysec
    for f in COPY6: assert (BASE/f).exists(), f
    for absent in ("apttestapp.mbn", "dxhdcp2.mbn", "pr_3_wp.mbn"):
        assert absent not in copysec and not (BASE/absent).exists(), absent
    print(f"TASK1 service-binary verbatim L81 %13%\\QcTrEE7150.sys; CopyFiles x6 all exist on disk {COPY6}; absent mbns x3 absent disk+CopyFiles")
    sysb = (BASE/"QcTrEE7150.sys").read_bytes()
    pe = struct.unpack_from("<I", sysb, 0x3C)[0]
    assert struct.unpack_from("<H", sysb, pe+4)[0] == 0xAA64
    print(f"TASK1 SYS PE verbatim: machine 0xaa64 ARM64, size {len(sysb)}B sha={hashlib.sha256(sysb).hexdigest()[:8]} (binary at ServiceBinary target exists)")
    print("TASK2 FUZZ rng=random.Random(0xF154) mutated scratch INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.inf").write_bytes(inf_b)
    def cnt(bb):
        t = bb.decode("utf-16", errors="ignore")
        return t.count("ServiceBinary"), t.count("QcTrEE7150.sys")
    assert cnt(inf_b) == (1, 3), cnt(inf_b)
    print("  BASELINE verbatim INF ServiceBinary x1 QcTrEE7150.sys x3")
    rng = random.Random(0xF154); cases = []
    for i in range(6): cases.append((f"trunc{i}", inf_b[:rng.randrange(1024, len(inf_b))]))
    for i in range(6):
        mm = bytearray(inf_b)
        for _ in range(rng.randrange(1, 6)): mm[rng.randrange(len(mm))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(mm)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.inf"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 3 and c[1] <= 6, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} svcbinary->{c[0]} sysname->{c[1]} (base(1,3)) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: ServiceBinary stem expectation\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
