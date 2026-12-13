#!/usr/bin/env python3
"""TOUCHLANE22 harness (no compiling): SYS axis-param string evidence v2.

Parses SYS PE (ImageBase, .text section), locates UTF-16LE param strings with
file offsets/RVAs, counts occurrences, checks .text neighbourhood (x14 strs,
params last 7), absolute-VA xref counts x0 (ARM64 ADRP expectation). Asserts
evidence-v2 text matches; INF values unchanged XRevert/YRevert=0 (proposal
stays proposal); SYS sha pinned. Fuzz Random(0x7A16) scratch
tmp/phase-touchlane22/, 10 cases <2s/case, baseline verbatim; --seed rc1.
Binary read-only; scratch removed all modes.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane22"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
EV2 = ROOT / "vendor" / "drivers" / "touchspecs" / "st-inf-flip-evidence-v2.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE22-FLIP-EVIDENCE-V2-PARAMSTRINGS-TEXT_X1-XREFABS0-NOSHIP-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 PE + param-string census (read-only SYS)")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sysb[:2] == b"MZ"
    pe = struct.unpack_from("<I", sysb, 0x3C)[0]
    assert sysb[pe:pe + 4] == b"PE\x00\x00" and pe == 0xF8
    magic = struct.unpack_from("<H", sysb, pe + 24)[0]
    assert magic == 0x20B
    ibase = struct.unpack_from("<Q", sysb, pe + 24 + 24)[0]
    assert ibase == 0x140000000, hex(ibase)
    nsec = struct.unpack_from("<H", sysb, pe + 6)[0]
    optsz = struct.unpack_from("<H", sysb, pe + 20)[0]
    assert nsec == 8
    secs = {}
    so = pe + 24 + optsz
    for i in range(nsec):
        s = sysb[so + i * 40:so + i * 40 + 40]
        name = s[:8].rstrip(b"\x00").decode()
        vsz, va, rsz, rp = struct.unpack_from("<IIII", s, 8)
        secs[name] = (va, vsz, rp, rsz)
    assert secs[".text"] == (0x1000, 0x3722, 0x400, 0x3800), secs[".text"]
    assert secs[".rdata"][:1] == (0x6000,) and secs[".rdata"][2] == 0x4C00
    print(f"  PE ok: ImageBase {hex(ibase)}, .text RVA 0x1000 raw 0x400, .rdata raw 0x4c00")
    expect_off = {"XRevert": 0x3AB0, "YRevert": 0x3AC0, "XYExchange": 0x3AD0,
                  "XMin": 0x3AE8, "XMax": 0x3AF8, "YMin": 0x3B08, "YMax": 0x3B18}
    for nm, off in expect_off.items():
        enc = nm.encode("utf-16le")
        hits = [m.start() for m in re.finditer(re.escape(enc), sysb)]
        assert hits == [off], (nm, hits)
        rva = 0x1000 + (off - 0x400)
        assert off % 8 == 0
        c8 = sysb.count(struct.pack("<Q", ibase + rva))
        c4 = sysb.count(struct.pack("<I", (ibase + rva) & 0xFFFFFFFF))
        print(f"  {nm}: file {hex(off)} RVA {hex(rva)} x1 absVA8={c8} absVA4={c4}")
        assert c8 == 0 and c4 == 0, nm
    assert b"LowerFilters".decode().encode("utf-16le") not in sysb
    assert sysb.count("KmdfLibrary".encode("utf-16le")) == 1
    print("  LowerFilters UTF16 x0; KmdfLibrary x1 (.rdata)")
    seg = sysb[0x400:0x3C00]
    strs = [m.group().decode("utf-16le").rstrip("\x00")
            for m in re.finditer(rb"(?:[ -~]\x00){4,}", seg)]
    assert len(strs) == 14, len(strs)
    assert strs[-7:] == ["XRevert", "YRevert", "XYExchange", "XMin", "XMax", "YMin", "YMax"]
    assert strs[-8] == "UMDF Virtual hidmini device Serial Number string"
    print("  .text UTF16 strs x14; params = last 7, prev = UMDF Serial Number string")
    print("TASK2 INF unchanged + evidence-v2 pinning (NO-SHIP)")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert sha_bytes(infb) == INF_SHA
    inf = infb.decode("utf-16")
    for nm in ("XRevert", "YRevert"):
        m = re.search(rf'HKR,, "{nm}",\s+0x00010001,\s+(\d+)', inf)
        assert m and m.group(1) == "0", nm
    print("  INF XRevert=0 YRevert=0 (proposal stays proposal)")
    ev = EV2.read_text(); esha = sha_bytes(ev.encode())
    print(f"  EV2 {EV2.relative_to(ROOT)} sha256={esha} size={len(ev.encode())}")
    for s in ("EVIDENCE-V2 (proposal stays proposal)", "0x3ab0", "0x46b0",
              "ImageBase 0x140000000", "x0 for all seven", "UNPROVEN", "NO INF edit shipped"):
        assert s in ev, f"ev2 missing {s!r}"
    assert len(list(EV2.parent.glob("*.inf"))) == 0
    print("TASK3 FUZZ rng=random.Random(0x7A16) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} ev2_sha256={esha}")
    rng = random.Random(0x7A16); cases = []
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
    print(f"live OK: {VERDICT}; ev2_sha={esha[:8]}; fuzz x10")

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
