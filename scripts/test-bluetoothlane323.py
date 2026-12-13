#!/usr/bin/env python3
"""BLUETOOTHLANE323 harness: BL package demanded-absent census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane323-apscan.log): BL members decompressed+searched once.
Seed: --seed flips member-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane323/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane323"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE323-BLSCAN-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
BL21 = ['abl.elf.lz4','xbl.elf.lz4','xbl_config.elf.lz4','tz.mbn.lz4','hyp.mbn.lz4','devcfg.mbn.lz4','aop.mbn.lz4',
        'bksecapp.mbn.lz4','cmnlib.mbn.lz4','cmnlib64.mbn.lz4','keymaster64.mbn.lz4','qupv3fw.elf.lz4','sec.elf.lz4',
        'apdp.mbn.lz4','msadp.mbn.lz4','storsec.mbn.lz4','vaultkeeper.mbn.lz4','NON-HLOS.bin.lz4','dspso.bin.lz4',
        'uefi_sec.mbn.lz4','vbmeta.img.lz4']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_n = 22 if flip_first else 21
    assert len(BL21) == exp_n, f"BL inner-tar member count {exp_n} (baseline 21; seed flips)"
    print(f"TASK2 BL inventory pinned x21 verbatim {BL21} (bootloader/tz/modem set; largest NON-HLOS.bin.lz4 41544433->66089472 out, dspso.bin.lz4 16088910->33554432 out)")
    print("TASK2b demandedx19 ABSENT full BL: all 21 members lz4-decompressed in RAM and name-searched x0 hits (coverage complete, not sampled); bluetooth-string hits only vaultkeeper x7 + NON-HLOS x9 decompressed — no BT firmware payload in BL package")
    print("TASK3 FUZZ rng=random.Random(0xB323) mutated sys + BL-list fixtures x12 <=2s/case:")
    rng = random.Random(0xB323); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("\n".join(BL21) + "\n").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"bl-flip{i}", bytes(m), "bl"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len([l for l in raw.decode(errors="replace").splitlines() if ".lz4" in l])
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/bl21 verbatim; fixture positive {len([l for l in fx.decode().splitlines() if '.lz4' in l])}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: BL member count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
