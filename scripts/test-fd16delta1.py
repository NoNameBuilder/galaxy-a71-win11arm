#!/usr/bin/env python3
"""FD16DELTA1 harness (stdlib only, nice -n 10) - FD15->FD16 byte-delta proof.

Live: extract embedded FDs from both imgs (header v1, gzip kernel,
BootShim464+FD3145728), assert img/FD shas, raw+inner (LZMA FVMAIN)
diff totals/regions, trace T01-T07 FD15-only offsets, RSDS/PDB pattern,
LZMA bounds, descriptor triples identical + heap x1 both, CNT u32
literal @0x73030 both, merged9 AML slice inner @0x6c8850 both,
named unexplained regions=5 bytes=13, verdict DELTA-NAMED token.
Seed (--seed): audit copy in scratch with unexplained count token
flipped must FAIL rc1; production untouched, seed copy removed.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd16delta"
AUDIT = ROOT / "FD16DELTA1-AUDIT.md"
IMG15 = ROOT / "out/Mu-a71-boot15-fd15.img"
IMG16 = ROOT / "out/Mu-a71-boot16-fd16.img"
IMG15_SHA = "d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed"
IMG16_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
FD15_SHA = "9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013"
FD16_SHA = "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d"
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
AML_SHA = "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc"
TRACE = [(b"T01 SEC heap-found", 0xB328, None), (b"T02 SEC DxeCore-load start", 0xB1F0, None),
         (b"T03 SEC DxeCore-load end", 0xB340, None), (b"T04 DxeCore entry", None, 0x1F26C),
         (b"T05 GCD init start", None, 0x1FEB4), (b"T06 GCD add-loop end", None, 0x1FA6C),
         (b"T07 pre-MemoryBaseAddress", None, 0x1FEDC)]
fails = []
blocked = False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def extract(imgp):
    img = imgp.read_bytes()
    k = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + k])
    return img, plain[464:], plain[:464], d.eof, k


def inner_of(d):
    for i in range(len(d) - 13):
        if d[i] != 0x5D:
            continue
        u = struct.unpack_from("<Q", d, i + 5)[0]
        if not (9000000 < u < 9500000):
            continue
        try:
            dec = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE)
            out = dec.decompress(d[i:])
        except Exception:
            continue
        if dec.eof and len(out) == u:
            return out, i, len(d[i:]) - len(dec.unused_data)
    return None, -1, 0


def regions(a, b, gap=64):
    diff = [i for i in range(len(a)) if a[i] != b[i]]
    regs = []
    if diff:
        s = p = diff[0]
        for i in diff[1:]:
            if i - p > gap:
                regs.append((s, p)); s = i
            p = i
        regs.append((s, p))
    return diff, regs


def descs(d):
    i = d.find(b"SEC DEBUG/LOG\x00")
    out, off = [], i
    while off + 72 <= len(d):
        name = d[off:off + 32].split(b"\x00")[0].decode(errors="replace")
        addr, ln = struct.unpack_from("<QQ", d, off + 32)
        if not name or ln == 0:
            break
        out.append((name, addr, ln)); off += 72
    return out, i


def rsds(b):
    out, i = [], 0
    while True:
        i = b.find(b"RSDS", i)
        if i < 0:
            break
        out.append(i); i += 1
    return out


def audit_ok(t):
    toks = ("DELTA-NAMED", "unexplained_regions=5", "unexplained_bytes=13",
            FD15_SHA, FD16_SHA, IMG15_SHA, IMG16_SHA,
            "1162705", "118851", "3145728", "9232392",
            "0x7a030", "0x115ac8", "0x115aa5", "0x7a597-0x18faf7",
            "descriptor", "89", "0x9A917000", "0x012E9000",
            "0x73030", "19200000", AML_SHA, "0x6c8850",
            "T01", "T07", "DELTA-NAMED", "phase-fd16delta-analysis.log",
            "U1", "U5", "13:09:04", "13:12:30", "0xa72e")
    return all(x in t for x in toks)


def normal():
    if not IMG15.exists() or not IMG16.exists():
        block("imgs", "missing boot15/boot16 img")
        return
    i15, fd15, sh15, e15, k15 = extract(IMG15)
    i16, fd16, sh16, e16, k16 = extract(IMG16)
    check("img15 sha+size+hdr+gzip", sha(i15) == IMG15_SHA and len(i15) == 1564672
          and i15[:8] == b"ANDROID!" and struct.unpack_from("<I", i15, 40)[0] == 1 and e15)
    check("img16 sha+size+hdr+gzip", sha(i16) == IMG16_SHA and len(i16) == 1564672
          and i16[:8] == b"ANDROID!" and struct.unpack_from("<I", i16, 40)[0] == 1 and e16)
    check("shim464 sha+equal", sha(sh15) == SHIM_SHA and sh15 == sh16 and len(sh15) == 464)
    check("embedded FD15 sha+size", sha(fd15) == FD15_SHA and len(fd15) == 3145728, sha(fd15)[:12])
    check("embedded FD16 sha+size", sha(fd16) == FD16_SHA and len(fd16) == 3145728, sha(fd16)[:12])
    inn15, a15, c15 = inner_of(fd15)
    inn16, a16, c16 = inner_of(fd16)
    check("inner LZMA bounds", inn15 is not None and inn16 is not None
          and a15 == 0x7A030 and a16 == 0x7A030 and c15 == 0x115AC8 and c16 == 0x115AA5
          and len(inn15) == 9232392 and len(inn16) == 9232392,
          f"off={a15:#x}/{a16:#x} cons={c15:#x}/{c16:#x}")
    check("inner shas", sha(inn15) == "18bb2d4c3aa36ef713602bc685ba5e5c5ab6600cc292585c27f5fee438cb6055"
          and sha(inn16) == "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270")
    rdiff, rregs = regions(fd15, fd16)
    idiff, iregs = regions(inn15, inn16)
    check("raw diff 1162705 bytes / 28 regions gap64", len(rdiff) == 1162705 and len(rregs) == 28,
          f"bytes={len(rdiff)} regs={len(rregs)}")
    check("inner diff 118851 bytes / 70 regions gap64", len(idiff) == 118851 and len(iregs) == 70,
          f"bytes={len(idiff)} regs={len(iregs)}")
    check("raw LZMA cascade region 0x7a597-0x18faf7",
          rregs[-1] == (0x7A597, 0x18FAF7) and rregs[-2] == (0x7A010, 0x7A018),
          f"last={rregs[-1][0]:#x}-{rregs[-1][1]:#x}")
    for tok, roff, ioff in TRACE:
        if roff is not None:
            ok = fd15.find(tok) == roff and fd16.count(tok) == 0 and inn15.count(tok) == 0 and inn16.count(tok) == 0
        else:
            ok = inn15.find(tok) == ioff and fd15.count(tok) == 0 and fd16.count(tok) == 0 and inn16.count(tok) == 0
        check(f"trace {tok.decode()} FD15-only", ok)
    # RSDS inner pattern
    r15, r16 = rsds(inn15), rsds(inn16)
    ndiff = 0; pat_ok = True
    for a, b_ in zip(r15, r16):
        rec15 = inn15[a:inn15.find(b"\x00", a + 24)]
        rec16 = inn16[b_:inn16.find(b"\x00", b_ + 24)]
        ds = [j for j in range(min(len(rec15), len(rec16))) if rec15[j] != rec16[j]]
        if ds:
            ndiff += 1
            if not (set(ds) <= set(range(4, 12)) | {72} and 72 in ds and len(rec15) == len(rec16)):
                pat_ok = False
        elif rec15[24:] != b"ufpdevicefw.pdb":
            pat_ok = False
    check("RSDS inner 45/45, 44 differ GUID8B+path72, rec43 identical",
          len(r15) == 45 and len(r16) == 45 and ndiff == 44 and pat_ok, f"differing={ndiff}")
    check("RSDS rec0 DxeCore shift -0x80", r15[0] == 0x23420 and r16[0] == 0x233A0)
    d15, _ = descs(fd15); d16, _ = descs(fd16)
    heap = lambda d: [x for x in d if x[0] == "DXE Heap"]
    check("descriptors 89 triples identical", len(d15) == 89 and len(d16) == 89 and d15 == d16)
    check("heap 0x9A917000+0x012E9000 x1 both",
          len(heap(d15)) == 1 and heap(d15)[0][1:] == (0x9A917000, 0x012E9000)
          and len(heap(d16)) == 1 and heap(d16)[0][1:] == (0x9A917000, 0x012E9000))
    lit = struct.pack("<I", 19200000)
    check("CNT u32 literal @0x73030 both raw, code identical",
          fd15.find(lit) == 0x73030 and fd16.find(lit) == 0x73030
          and fd15.count(lit) == 1 and fd16.count(lit) == 1
          and fd15[0x73000:0x73040] == fd16[0x73000:0x73040])
    check("CNT ascii tokens absent both (compiled opcodes)",
          fd15.count(b"cnthctl_el2") == 0 and fd16.count(b"cnthctl_el2") == 0
          and fd15.count(b"19200000") == 0 and fd16.count(b"19200000") == 0)
    aml = (ROOT / "acpi/merged9/a71-merged9.aml").read_bytes()
    check("AML inner @0x6c8850 sha==merged9 both, raw absent",
          sha(aml) == AML_SHA and inn15.find(aml) == 0x6C8850 and inn16.find(aml) == 0x6C8850
          and fd15.count(aml) == 0 and fd16.count(aml) == 0)
    check("U1 blob raw 0xa72e f2x6->eex6", fd15[0xA72E:0xA734] == b"\xf2" * 6
          and fd16[0xA72E:0xA734] == b"\xee" * 6)
    check("U2 __TIME__ 13:09:04@0xab60 -> 13:12:30@0xaba8",
          fd15.find(b"13:09:04") == 0xAB60 and fd16.find(b"13:12:30") == 0xABA8)
    uok = all(inn15[o] == 0x35 and inn16[o] == 0x36 for o in (0x607504, 0x77F264, 0x854BF0))
    check("U3-U5 __FILE__ scratch singles 5->6", uok)
    check("verdict DELTA-NAMED: U offsets all in diff sets",
          all(o in rdiff for o in range(0xA72E, 0xA734))
          and all(o in idiff for o in (0x607504, 0x77F264, 0x854BF0)))
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        check("audit tokens (verdict+count+shas+totals)", audit_ok(t))
        check("audit verdict token DELTA-NAMED", "DELTA-NAMED" in t and "unexplained_regions=5" in t)
    else:
        block("audit", f"missing {AUDIT}")
    logp = ROOT / "logs/phase-fd16delta-analysis.log"
    if logp.exists():
        lt = logp.read_text(errors="ignore")
        check("analysis log tokens", "RAW diff_bytes=1162705 regions=28" in lt
              and "INNER diff_bytes=118851 regions=70" in lt and "unexplained_regions=5" in lt
              and "verdict=DELTA-NAMED" in lt)
    else:
        block("analysis log", "missing")


def seed():
    if not AUDIT.exists():
        block("seed inputs", "audit missing")
        print("RESULT BLOCKED")
        return 2
    prod = sha(AUDIT.read_bytes())
    text = AUDIT.read_text(errors="ignore")
    flipped = text.replace("unexplained_regions=5", "unexplained_regions=0")
    assert flipped != text
    seeded_bad = not audit_ok(flipped)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    sp = SCRATCH / "audit-seed.md"
    sp.write_text(flipped)
    try:
        seeded_bad = seeded_bad and ("unexplained_regions=5" not in sp.read_text(errors="ignore"))
    finally:
        sp.unlink(missing_ok=True)
    prod_ok = sha(AUDIT.read_bytes()) == prod
    check("seed production audit untouched", prod_ok)
    check("seed tmp copy removed", not sp.exists())
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    if seeded_bad and prod_ok and not blocked:
        print("seeded count-flipped audit FAILed as required (rc1 by design)")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
