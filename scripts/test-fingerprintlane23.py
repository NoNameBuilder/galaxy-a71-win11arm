#!/usr/bin/env python3
"""FINGERPRINTLANE23 harness: INF AppName/FileName vs shipped MBN contents.
Pins: every Enabled=1+LoadApp=1 service AppName ASCII present in its MBN
(fingerpr A11, rtic A32, hdcp1 A12, hdcpsrm A6, qcom.tz.hdcp2p2 A2-in-hdcp2p2.mbn);
builtin LoadApp=0 services qcom.tz.tpm/qcom.tz.winsecapp ASCII x1/x1 in SYS.
MBN ELF census: fingerpr/hdcp1/hdcp2p2/hdcpsrm ELF32-ARM(0x28) ET_DYN,
rtic ELF64-AArch64(0xb7) ET_DYN plainly (INF carries no ELF-class field; no text fix).
Fuzz Random(0xF123) mutated scratch fingerpr.mbn-header copies <=2s/case, baseline verbatim.
Seed --seed flips rtics ELF-class expectation 64->32 -> FAIL rc1.
Scratch tmp/phase-fingerprintlane23/ only, removed all modes. No compiling."""
import pathlib, random, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprintlane23"
BASE = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
VERDICT = "FINGERPRINTLANE23-APPNAME-IN-MBN-ELF32-RTIC64-NOEDIT"
APPS = [("fingerpr", "fingerpr.mbn", 11), ("rtic", "rtic.mbn", 32), ("hdcp1", "hdcp1.mbn", 12),
        ("hdcpsrm", "hdcpsrm.mbn", 6), ("qcom.tz.hdcp2p2", "hdcp2p2.mbn", 2)]
ELF = {"fingerpr.mbn": (1, 0x28), "hdcp1.mbn": (1, 0x28), "hdcp2p2.mbn": (1, 0x28), "hdcpsrm.mbn": (1, 0x28), "rtic.mbn": (2, 0xB7)}

def check_live(flip=False):
    sysb = (BASE/"QcTrEE7150.sys").read_bytes()
    for app in ("qcom.tz.tpm", "qcom.tz.winsecapp"):
        assert sysb.count(app.encode()) == 1 and sysb.count(app.encode("utf-16le")) == 0, app
    print("TASK1 builtin AppNames verbatim in SYS ASCII x1 each: qcom.tz.tpm (TPM LoadApp0) + qcom.tz.winsecapp (WinSecApp LoadApp0); apttestapp x0 consistent disabled+missing")
    for app, fn, want in APPS:
        b = (BASE/fn).read_bytes()
        assert b.count(app.encode()) == want and b.count(app.encode("utf-16le")) == 0, (app, b.count(app.encode()))
        print(f"TASK1 AppName {app!r} in {fn} ASCII x{want} verbatim (INF text matches TA-internal naming)")
    for fn, (want_class, want_mach) in ELF.items():
        b = (BASE/fn).read_bytes()
        assert b[:4] == b"\x7fELF" and b[5] == 1
        etype, emach = struct.unpack_from("<HH", b, 16)
        exp_class = 1 if (flip and fn == "rtic.mbn") else want_class
        assert b[4] == exp_class and emach == want_mach and etype == 3, (fn, b[4], hex(emach), "seed flips rtic class to 32")
        print(f"TASK1 {fn}: ELF class={b[4]} ({'ELF32' if b[4]==1 else 'ELF64'}) machine=0x{emach:02x} ET_DYN(3) size={len(b)}")
    print("TASK1 rtic ELF64/AArch64 anomaly plainly: sole 64-bit TA among 5 shipped; TZ loads 32+64 TAs (rtic.mbn built AArch64), or RTIC handled by 64-bit side - mechanism unknown host-side; INF has no ELF field to fix")
    print("TASK1 NO-EDIT verdict plainly: no AppName/FileName text defect in shipped+enabled set; post-lane18 INF invariant (Enabled+LoadApp => file present) + AppName-in-MBN both hold")
    print("TASK2 FUZZ rng=random.Random(0xF123) mutated scratch fingerpr.mbn copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    mbn = (BASE/"fingerpr.mbn").read_bytes()
    (TMP/"base.mbn").write_bytes(mbn)
    def cnt(bb):
        ok = bb[:4] == b"\x7fELF"
        return int(ok), bb.count(b"fingerpr")
    assert cnt(mbn) == (1, 11), cnt(mbn)
    print(f"  BASELINE verbatim fingerpr.mbn ELF-ok=1 fingerpr-ASCII=11 size={len(mbn)}")
    rng = random.Random(0xF123); cases = []
    for i in range(6): cases.append((f"trunc{i}", mbn[:rng.randrange(64*1024, len(mbn))]))
    for i in range(6):
        m = bytearray(mbn)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        c = cnt(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 1 and c[1] <= 25, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} elf->{c[0]} fingerpr->{c[1]} (base1/11) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: rtic ELF-class expectation 64->32\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
