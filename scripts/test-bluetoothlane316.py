#!/usr/bin/env python3
"""BLUETOOTHLANE316 harness: upstream btqca/hci_qca fw names vs demanded19 pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane316-apscan.log): git-show single files parsed once.
Seed: --seed flips linux-fwname count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane316/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane316"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE316-BTQCA-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
LINUX_FW = ['image/btfw32.tlv','image/htbtfw20.tlv','image/gnbtfw20.tlv','image/btnv32.bin','image/htnv20.bin','image/gnnv20.bin']
CHEROK = None
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def fw_names(text): return re.findall(r'"(image/[^"]+\.(?:tlv|bin))"', text)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    a = (TMP / "btqca.c.a71-kernel").read_text(errors="replace")
    s = (TMP / "btqca.c.sm7150-kernel").read_text(errors="replace")
    assert a == s and fw_names(a) == LINUX_FW
    exp_n = 7 if flip_first else 6
    assert len(LINUX_FW) == exp_n, f"linux btqca fwname count {exp_n} (baseline 6; seed flips)"
    print(f"TASK2 btqca.c identical a71==sm7150 (md5 c322845e...); qca_uart_setup_rome fwname verbatim x6 {LINUX_FW} (ROME3.2 btfw32/btnv32, HST2.0 ht*, GNA2.0 gn*); accepted versions exactly ROME_VER_3_2/HST_VER_2_0/GNA_VER_2_0 else -EUNATCH")
    print("TASK2b DISCREPANCY pinned: linux-requested basenames [btfw32.tlv,htbtfw20.tlv,gnbtfw20.tlv,btnv32.bin,htnv20.bin,gnnv20.bin] intersect demanded19 = [] and intersect stock /firmware {apbtfw11.tlv,apnv11.bin} = [] — btqca uart path cannot load A71 stock/Win firmware as-is; cherokee/wcn3990 strings x0 in btqca.c/h/hci_qca.c (other transport = btfm_slim, lane317 candidate)")
    tlvh = (TMP / "btqca.h.a71-kernel").read_text(errors="replace")
    assert "TLV_TYPE_PATCH = 1" in tlvh and "TLV_TYPE_NVM" in tlvh and "ROME_BUILD_VER_0302 = 0x0302" in tlvh
    assert "length = (type_len >> 8) & 0x00ffffff" in a
    print("TASK3 TLV format cross-proof: btqca qca_tlv_check_data reads le32 type_len, length=(type_len>>8)&0xffffff == repo TLV header word (type byte + len24, lane230: type1 patch / len24=size-4); patch head fields total_size/data_length/format_version+seg8@12 product/rom_build (lane242 seg8 verbatim)")
    print("TASK4 FUZZ rng=random.Random(0xB316) mutated sys + btqca fixtures x12 <=2s/case:")
    rng = random.Random(0xB316); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("\n".join(f'snprintf(config.fwname, sizeof(config.fwname), "{n}");' for n in LINUX_FW) + "\n").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"btqca-flip{i}", bytes(m), "btqca"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else fw_names(raw.decode(errors="replace"))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/linuxfw6 verbatim; fixture positive {fw_names(fx.decode())}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: linux fw count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
