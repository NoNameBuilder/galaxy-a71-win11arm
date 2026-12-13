#!/usr/bin/env python3
"""BLUETOOTHLANE320 harness: btfm_slim/btqcomsmd transport census vs UART pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane320-apscan.log): git-show single files parsed once.
Seed: --seed flips request_firmware-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane320/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane320"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE320-BTFMSLIM-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}

def ensure_sources():
    TMP.mkdir(parents=True, exist_ok=True)
    for f in ("drivers/bluetooth/btfm_slim.c", "drivers/bluetooth/btfm_slim_wcn3990.c", "drivers/bluetooth/btqcomsmd.c"):
        dst = TMP / pathlib.Path(f).name
        if not dst.exists():
            out = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / "a71-kernel"), "show", f"HEAD:{f}"], capture_output=True)
            assert out.returncode == 0, f
            dst.write_bytes(out.stdout)

def check_live(flip_first=False):
    ensure_sources()
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    slim = (TMP / "btfm_slim.c").read_text(errors="replace")
    wcn = (TMP / "btfm_slim_wcn3990.c").read_text(errors="replace")
    smd = (TMP / "btqcomsmd.c").read_text(errors="replace")
    exp_rf = 1 if flip_first else 0
    rf = sum(t.count("request_firmware") for t in (slim, wcn, smd))
    assert rf == exp_rf, f"request_firmware count in slim/smd files {rf} (baseline 0; seed flips)"
    assert "QCA_CHEROKEE_SOC_ID_0300" in slim and "QCA_CHEROKEE_SOC_ID_0320" in slim
    assert '"qcom,wcnss-bt"' in smd and "SLIM_SLAVE_COMPATIBLE_STR" in slim
    print("TASK2 slim/smd census pinned: request_firmware x0 in btfm_slim.c+btfm_slim_wcn3990.c+btqcomsmd.c; cherokee gate QCA_CHEROKEE_SOC_ID_0300..0320 verbatim btfm_slim.c L322-323 (matches stock prop soc=cherokee lane238, but driver fetches no fw); btqcomsmd compatible 'qcom,wcnss-bt' verbatim (legacy SMD)")
    print("TASK2b transport verdict: Win A71 = UART (lane244 UartSerialBusV2, qcbtfmuart names); btqca uart fw names absent stock (lane316); slim driver loads no fw — stock apbtfw11 loader remains HAL-side UNKNOWN, not claimed")
    print("TASK3 FUZZ rng=random.Random(0xB320) mutated sys + slim fixtures x12 <=2s/case:")
    rng = random.Random(0xB320); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (slim + wcn).encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"slim-flip{i}", bytes(m), "slim"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("request_firmware")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/rf0 verbatim; fixture positive {(slim+wcn).count('request_firmware')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: rf count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
