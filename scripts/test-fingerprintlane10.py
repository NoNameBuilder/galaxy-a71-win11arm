#!/usr/bin/env python3
"""FINGERPRINTLANE10 harness: TrEE-dir .mbn census x5 (ELF class/machine/phnum) +
fingerpr.mbn ELF32 PHDRs x8 verbatim + Goodix TA API surface (gf_/qsee A-runs,
uuid/app_id x0). Fuzz Random(0xF110) mutated scratch mbn copies <=2s/case,
baseline verbatim. Seed --seed flips gf_-run expectation 3927->3928 -> FAIL rc1.
Scratch tmp/phase-fingerprint10/ only, removed all modes. Stdlib only."""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp/phase-fingerprint10"
D = ROOT / "vendor/drivers/Drivers/SOC/TrEE"
MBN = D / "fingerpr.mbn"
VERDICT = "FINGERPRINTLANE10-MBN-ELF32-PHDR8-GOODIXTA-GF3927-FUZZ12"
MBN_SHA = "56ad3ed47e687f728e218f0595fe0768961cc48502ef6927c17961948b2680ea"
CENSUS = [  # name, size, elfclass, machine, phnum(ELF32 hdr field), sha256[:12]
 ("fingerpr.mbn",5364384,1,40,8,"56ad3ed47e68"),("hdcp1.mbn",45124,1,40,8,"2b7c6e200878"),
 ("hdcp2p2.mbn",115462,1,40,8,"4a9d964b6a27"),("hdcpsrm.mbn",36610,1,40,8,"b97b3d04b60b"),
 ("rtic.mbn",304543,2,183,None,"0f1e7d1bd986")]
PHDRS = [(0,0x0,0x0,0x0,308,0,0x7000000,0),(0,0x1000,0x51f000,0x51f000,6952,8192,0x2200000,4096),
 (1,0x3000,0x0,0x0,2127476,2127476,0x5,4),(1,0x20a674,0x208000,0x208000,146,146,0x4000006,4),
 (1,0x20a710,0x209000,0x209000,3096928,3096928,0x6,4),(1,0x4fe870,0x4fe000,0x4fe000,536,536,0x6,4),
 (2,0x4fea88,0x4ff000,0x4ff000,168,168,0x6,4),(1,0x4fea88,0x4ff000,0x4ff000,127000,127000,0x6,4)]

def sha(b): return hashlib.sha256(b).hexdigest()
def aruns(b): return [m.group().decode() for m in re.finditer(rb"[ -~]{4,}", b)]
def phdrs(b):
    return [struct.unpack_from("<IIIIIIII", b, 52+i*32) for i in range(8)]

def check_live(flip=False):
    for name, size, cls, mach, pn, s12 in CENSUS:
        p = D/name; b = p.read_bytes()
        assert len(b) == size and b[:4] == b"\x7fELF" and b[4] == cls and struct.unpack_from("<H", b, 18)[0] == mach and sha(b).startswith(s12), name
        if pn is not None: assert struct.unpack_from("<H", b, 44)[0] == pn, name
        print(f"TASK1 {name} size={size} ELFclass={cls} machine={mach} phnum={pn} sha256[:12]={s12} MATCH")
    print("TASK1 rtic.mbn is ELF64 AARCH64 outlier plainly (class2/mach183/phoff64); fingerpr+3xhdcp ELF32 ARM")
    b = MBN.read_bytes(); assert sha(b) == MBN_SHA and len(b) == 5364384
    P = phdrs(b); assert P == PHDRS, P
    print(f"TASK1 fingerpr PHDRs x8 verbatim (type,off,vaddr,paddr,filesz,memsz,flags,align): {PHDRS}")
    print("TASK1 flags raw plainly: PT_LOAD text seg2 flags0x5 filesz2127476 @off0x3000; data segs flags0x6; seg0/1/3 high attribute bits 0x7000000/0x2200000/0x4000006 (MBn segment attrs, not standard ELF PF_* only)")
    R = aruns(b)
    gf = [s for s in R if "gf_" in s.lower()]; qs = [s for s in R if "qsee" in s.lower()]
    exp_g = 3928 if flip else 3927
    assert len(gf) == exp_g, f"gf_ runs {len(gf)} baseline3927 (seed flips)"
    assert len(qs) == 109
    assert not [s for s in R if "uuid" in s.lower()] and not [s for s in R if "app_id" in s.lower()]
    print(f"TASK1 TA surface A-runs>=4: gf_ x3927 qsee x109 uuid x0 app_id x0 plainly (no TA UUID/app-id string in stripped MBn; identity via INF AppName 'fingerpr' + filename lanes2-3)")
    assert any("gf_ta_invoke_user_cmd_entry_point" == s for s in gf) and any("[gf_ta_user]" in s for s in gf)
    print("TASK1 sample verbatim: 'gf_ta_invoke_user_cmd_entry_point', '[gf_ta_user][%s] enter/exit' (Goodix TA user-cmd entry, HAL->TA invoke path)")
    print("TASK2 FUZZ rng=random.Random(0xF110) mutated scratch fingerpr.mbn copies x12 (6 trunc+6 flip), <=2s/case:")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP/"base.mbn").write_bytes(b)
    print(f"  BASELINE verbatim phdr8 gf3927 qsee109 sha={MBN_SHA[:8]}")
    rng = random.Random(0xF110); cases = []
    for i in range(6): cases.append((f"trunc{i}", b[:rng.randrange(8192, len(b))]))
    for i in range(6):
        m = bytearray(b)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}", bytes(m)))
    assert len(cases) == 12
    t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.mbn"; cp.write_bytes(data); ts = time.monotonic()
        try: c = len([s for s in aruns(cp.read_bytes()) if "gf_" in s.lower()])
        except Exception: c = -1
        el = time.monotonic() - ts
        assert el < 2.0 and -1 <= c <= 5000, f"fuzz {nm} bounded c={c}"
        print(f"  FUZZ {nm} len={len(data)} gf_-> {c} (base3927) ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline verbatim above")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    try:
        if "--seed" in sys.argv:
            TMP.mkdir(parents=True, exist_ok=True); (TMP/"seed.txt").write_text("mutated: gf_ expectation 3927->3928\n")
            check_live(flip=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
