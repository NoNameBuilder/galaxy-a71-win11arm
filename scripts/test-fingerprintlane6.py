#!/usr/bin/env python3
"""FINGERPRINTLANE6 harness: QcTrEE7150.inf SecureApp inventory (.mbn FileName/AppName
pairs demanded vs present in TrEE dir; SourceDisksFiles copy set). INF UTF-16 decoded.
Fuzz Random(0xF106) mutated scratch INF copies <=2s/case, baseline verbatim.
Seed --seed flips present-.mbn expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-fingerprint6/ only, removed all modes. Stdlib only. No audit doc."""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint6"
INF = ROOT / "vendor/drivers/Drivers/SOC/TrEE/QcTrEE7150.inf"
VERDICT = "FINGERPRINTLANE6-INF-MBN8-PRESENT5-FINGERPR-PRESENT-FUZZ12"
INF_SHA, INF_SIZE = "e794391f7881d6f55284e4a17c2fd2b242b56e654788c6aa286ce0c8f291b97a", 28308
MBN8 = ["apttestapp.mbn", "dxhdcp2.mbn", "fingerpr.mbn", "hdcp1.mbn", "hdcp2p2.mbn",
        "hdcpsrm.mbn", "pr_3_wp.mbn", "rtic.mbn"]
SIZES = {"fingerpr.mbn": 5364384, "hdcp1.mbn": 45124, "hdcp2p2.mbn": 115462, "hdcpsrm.mbn": 36610, "rtic.mbn": 304543}
APPNAMES = ["qcom.tz.winsecapp", "qcom.tz.apttestapp", "rtic", "playread", "qcom.tz.hdcp2p2",
            "hdcp1", "hdcpsrm", "fingerpr", "qcom.tz.tpm", "dxhdcp2"]
HEADERS12 = ["; PASSTHROUGH SECURE SERVICE", "; UEFIVAR SECURE APP SERVICE", "; WINSECAPP SECURE APP SERVICE",
             "; APTTESTAPP SECURE APP SERVICE", "; RTIC SECURE APP SERVICE", "; PLAYREADY SECURE APP SERVICE",
             "; HDCP v2.2 SECURE APP SERVICE", "; HDCP v1 SECURE APP SERVICE", "; HDCP SRM SECURE APP SERVICE",
             "; BIOMETRIC SECURE APP SERVICE", "; TPM SECURE SERVICE", "; DX HDCP SECURE APP SERVICE"]

def decode(b): return b.decode("utf-16", errors="ignore") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", errors="ignore")
def census(text):
    mbns = sorted(set(m.lower() for m in re.findall(r"[A-Za-z0-9_.\-]+\.mbn", text)))
    apps = re.findall(r'AppName,[^"\n]*"([^"]+)"', text)
    heads = [l.strip() for l in text.splitlines() if "SECURE APP SERVICE" in l or "; PASSTHROUGH SECURE SERVICE" in l or l.strip() == "; TPM SECURE SERVICE"]
    # TPM header is '; TPM SECURE SERVICE' (no APP), PASSTHROUGH handled above
    return mbns, apps, heads

def check_live(flip=False):
    b = INF.read_bytes()
    assert len(b) == INF_SIZE and hashlib.sha256(b).hexdigest() == INF_SHA, "inf sha/size MATCH"
    text = decode(b)
    mbns, apps, heads = census(text)
    exp_p = 6 if flip else 5
    present = [m for m in mbns if (INF.parent / m).is_file()]
    assert len(present) == exp_p, f"present .mbn {len(present)} != expect {exp_p} baseline5 (seed flips)"
    assert mbns == MBN8, f"mbn distinct x8 {mbns}"
    assert present == ["fingerpr.mbn", "hdcp1.mbn", "hdcp2p2.mbn", "hdcpsrm.mbn", "rtic.mbn"]
    absent = [m for m in mbns if not (INF.parent / m).is_file()]
    assert absent == ["apttestapp.mbn", "dxhdcp2.mbn", "pr_3_wp.mbn"], absent
    for m, sz in SIZES.items(): assert (INF.parent / m).stat().st_size == sz, f"{m} size"
    print(f"TASK1 INF sha256={INF_SHA[:8]} size={INF_SIZE} MATCH; .mbn distinct x8 verbatim {MBN8}")
    print(f"TASK1 demanded-vs-present: PRESENTx5 {present} sizes={SIZES}; ABSENTx3 {absent} plainly (registry FileName refs, not in SourceDisksFiles copy set)")
    assert apps == APPNAMES, f"AppName values x10 {apps}"
    assert '"fingerpr"' in text and '"fingerpr.mbn"' in text
    print(f"TASK1 AppName values x10 verbatim {APPNAMES}; biometric pair AppName=\"fingerpr\" FileName=\"fingerpr.mbn\" PRESENT")
    # SourceDisksFiles copy set = present 5 + sys only
    sdf = []
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.strip() == "[SourceDisksFiles]":
            for l2 in lines[i + 1:]:
                if l2.strip().startswith("["): break
                m = re.match(r"\s*([A-Za-z0-9_.\-]+)\s*=", l2)
                if m: sdf.append(m.group(1))
            break
    assert sorted(x.lower() for x in sdf) == sorted([x.lower() for x in present + ["QcTrEE7150.sys"]]), sdf
    print(f"TASK1 SourceDisksFiles x{len(sdf)} verbatim {sdf} == present5+sys (absent3 not copied)")
    hdrs = [l.strip() for l in lines if l.strip() in HEADERS12]
    assert hdrs == HEADERS12, f"service headers x12 {hdrs}"
    print(f"TASK1 secure-service headers x12 verbatim in order; BIOMETRIC at position 10/12 (line168)")
    assert lines[167].strip() == "; BIOMETRIC SECURE APP SERVICE"
    print("TASK2 FUZZ rng=random.Random(0xF106) mutated scratch INF copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    cp0 = TMP / "baseline.inf"; cp0.write_bytes(b)
    m0, a0, h0 = census(decode(cp0.read_bytes()))
    assert m0 == MBN8 and a0 == APPNAMES and len(h0) >= 11, "baseline census verbatim"
    print(f"  BASELINE verbatim mbn8 app10 headers{len(h0)}")
    rng = random.Random(0xF106); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(512, len(b))]))
    for i in range(6):
        m = bytearray(b)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.inf"; cp.write_bytes(data); ts = time.monotonic()
        mm, aa, hh = census(decode(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and len(mm) <= 20 and len(aa) <= 20, f"fuzz {nm} bounded mbn={len(mm)} app={len(aa)}"
        print(f"  FUZZ {nm} len={len(data)} mbn->{len(mm)} app->{len(aa)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: present-.mbn expectation 5->6\n")
            check_live(flip=True)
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
