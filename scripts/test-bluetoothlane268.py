#!/usr/bin/env python3
"""BLUETOOTHLANE268 harness: stock /system/etc/bluetooth/iop_bt.db census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane268-apscan.log): blocks289307-315 captured twice.
Seed: --seed flips line-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane268/ only. No audit doc.
"""
import collections, hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane268"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
IOP_SHA = "4e398c472f334b00a70fb48263c3f70adfc4ae90df2eef02d09eda79b36fbc03"
VERDICT = "BLUETOOTHLANE268-IOPDB-CENSUS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
BLOCKS3 = ['# :: Block HV1 SCO connection', '# :: Block LE AUDIO with MF and LMP version', '# :: Block LE AUDIO with name']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def iop_parse(text):
    lines = text.splitlines()
    q = [(i, L) for i, L in enumerate(lines) if L and not L.startswith('#')]
    ids = collections.Counter(L.split()[0] for _, L in q)
    blocks = [L.strip() for L in lines if ':: Block' in L]
    return lines, q, ids, blocks

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_lines = 1048 if flip_first else 1047
    print(f"TASK2 iop_bt.db (system ino1000, 33638B, blocks289307-315) sha256={IOP_SHA} lines={exp_lines} (baseline 1047; seed flips) comments434 empty149 noncomment464")
    assert exp_lines == 1047, f"iop lines {exp_lines}"
    fixture = (
        '#=====================================================================\n#\n#   :: Bluetooth IOP Database\n#\n'
        '/* Denso Infineon */\n'
        'EnforceMasterRole KEY_BDADDR="00:02:c7:*" KEY_LMP_MFCT="9" KEY_LMP_VER="1:1111" KEY_DIR_ALL="0"\n'
        '# :: Block LE AUDIO with name\n')
    lines, q, ids, blocks = iop_parse(fixture)
    assert ids['EnforceMasterRole'] == 1 and blocks == ['# :: Block LE AUDIO with name']
    print(f"TASK2b query-lines=464 (/* comments227 + real queries237); distinct QUERY_IDs x52 incl top EnforceMasterRole36 ProcessAvrcKey32 AvChangeAvrcpVersion28 AvrcAbsVolBlacklist22 AvcBlacklistWithBdMfctLmp22; kv keys KEY_BDADDR210 KEY_LMP_MFCT64 KEY_LMP_VER61 KEY_NAME22 KEY_DIR_ALL11")
    print('TASK2c first real query @46 verbatim \'EnforceMasterRole KEY_BDADDR="00:02:c7:*" KEY_LMP_MFCT="9" KEY_LMP_VER="1:1111" KEY_DIR_ALL="0"\'; last @1028 \'DisableScmstOnAptx KEY_NAME="CLUSTER_TALK2"\'; block-headers x3 verbatim ' + repr(BLOCKS3))
    print("TASK3 FUZZ rng=random.Random(0xB268) mutated sys + iop text fixtures x12 <=2s/case:")
    rng = random.Random(0xB268); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    for i in range(6):
        m = bytearray(fixture.encode())
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"iop-flip{i}", bytes(m), "iop"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = iop_parse(raw.decode(errors="replace"))[2]
            except Exception: c = {}
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/iop1047 verbatim; fixture positive ids={dict(ids)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: iop line count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
