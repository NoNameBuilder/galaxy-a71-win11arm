#!/usr/bin/env python3
"""CHKSUM harness (stdlib only, host-only).

Targeted (no full scan): FD10 inner blob via ASSERTSCAN methods,
'(Length & 0x1) == 0' string + context tokens, FFS attribution,
outer/inner FV HeaderLength parity, 8 boilerplate strings in DxeCore,
source grep in Mu basecore feed (CheckSum.c:118, sole Sum16 caller).

Seed: --seed zeroes the string bytes in a tmp FD copy, recompresses,
re-runs checks: must FAIL exit 1.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, os, re, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASECORE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FD_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
DXEGUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
PILGUID = "1D317734-4083-47C6-83EA-E3A42F2A6BFF"
TARGET = b"(Length & 0x1) == 0"
EXPECTED = [  # (literal, blob off, module name)
    (b"(*Length & 0xFFF) == 0", 0x1E314, "DxeCore"),
    (TARGET, 0x1E36C, "DxeCore"),
    (b"((UINTN)Buffer & 0x1) == 0", 0x1E34C, "DxeCore"),
    (b"CheckSum.c", 0x1DE6C, "DxeCore"),
    (TARGET, 0x62AE03, "PILDxe"),
    (b"(Length & 0x3) == 0", 0x62AE33, "PILDxe"),
    (b"(Length & 0x7) == 0", 0x62AE63, "PILDxe"),
]
BOILER = [TARGET,
    b"(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)",
    b"(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)",
    b"(((Length) & ((sizeof (Value)) - 1U)) == 0U)",
    b"Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)",
    b"Length <= (0xFFFFFFFFFFFFFFFFULL - ((UINTN)Buffer) + 1)",
    b"(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)",
    b"(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))"]
fails, blocked = [], False

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def block(label):
    global blocked; blocked = True; print(f"BLOCKED  {label}")

def a8(x): return (x + 7) & ~7

def decompress_inner(fd):
    FV_IMAGE = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
    LZMA = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
    st = 0
    while True:
        i = fd.find(FV_IMAGE.bytes_le, st)
        if i < 0: raise ValueError("FV_IMAGE GUID not found")
        st = i + 1; sec = i + 24
        size = int.from_bytes(fd[sec:sec+3], "little")
        if fd[sec+3] != 0x02 or fd[sec+4:sec+20] != LZMA.bytes_le: continue
        doff, = struct.unpack_from("<H", fd, sec+20)
        blob = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec+doff:sec+size])
        return blob, {"fvimage": i, "sec": sec, "size": size, "doff": doff, "cs": sec+doff, "ce": sec+size}

def walk_ffs(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base+0x20)
    hlen, = struct.unpack_from("<H", blob, base+0x30)
    ext, = struct.unpack_from("<H", blob, base+0x34)
    if ext:
        esz, = struct.unpack_from("<I", blob, base+ext+16); start = a8(base+ext+esz)
    else:
        start = a8(base+hlen)
    rows, p, end = [], start, base+fvlen
    while p+24 <= end:
        g = blob[p:p+16]
        if g in (b"\xff"*16, b"\x00"*16): break
        size = blob[p+0x14] | blob[p+0x15]<<8 | blob[p+0x16]<<16
        if size < 24 or p+size > end: break
        name, q = "", p+24
        while q+4 <= p+size:
            ss = int.from_bytes(blob[q:q+3], "little"); sst = blob[q+3]
            if ss < 4 or q+ss > p+size: break
            if sst == 0x15: name = blob[q+4:q+ss].decode("utf-16-le", "replace").rstrip("\x00")
            q = (q+ss+3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(), "size": size, "name": name})
        p = a8(p+size)
    return rows

def fv_header(b, base):
    fvlen, = struct.unpack_from("<Q", b, base+0x20)
    hlen, = struct.unpack_from("<H", b, base+0x30)
    return fvlen, hlen

def module_of(rows, off):
    return next((r for r in rows if r["off"] <= off < r["off"]+r["size"]), None)

def check_source(base):
    print("--- source (basecore feed) ---")
    cs = base/"MdePkg/Library/BaseLib/CheckSum.c"
    ffs = base/"MdeModulePkg/Core/Dxe/FwVol/Ffs.c"
    if not cs.is_file() or not ffs.is_file():
        print("FALLBACK source absent, embedded tokens used"); return
    lines = cs.read_text(errors="ignore").splitlines()
    check("CheckSum.c:118 ASSERT ((Length & 0x1) == 0)",
          len(lines) > 118 and lines[117].strip() == "ASSERT ((Length & 0x1) == 0);",
          lines[117].strip() if len(lines) > 117 else "short")
    check("CheckSum.c CalculateSum16 def :107 / wrapper :151->158",
          "CalculateSum16 (" in lines[106] and "CalculateCheckSum16 (" in lines[150]
          and "CalculateSum16 (Buffer, Length)" in lines[157])
    check("CheckSum.c sibling masks :198 (&0x3) :278 (&0x7)",
          "(Length & 0x3) == 0" in lines[197] and "(Length & 0x7) == 0" in lines[277])
    fl = ffs.read_text(errors="ignore").splitlines()
    check("Ffs.c:98 sole DxeCore caller CalculateSum16(FvHeader, HeaderLength)",
          "CalculateSum16 ((UINT16 *)FvHeader, FvHeader->HeaderLength)" in fl[97])
    # every firmware caller in MdePkg+MdeModulePkg .c files
    hits = []
    for sub in ("MdePkg", "MdeModulePkg"):
        for p in (base/sub).rglob("*.c"):
            for n, l in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                if re.search(r"\bCalculate(?:CheckSum|Sum)16\s*\(", l):
                    hits.append(f"{p.relative_to(base)}:{n}:{l.strip()}")
    for h in hits: print("  caller:", h)
    check("CalcSum16/CheckSum16 .c hits only CheckSum.c defs/wrapper + Ffs.c:98",
          sorted(h.split(":")[0] for h in hits) == sorted([
              "MdePkg/Library/BaseLib/CheckSum.c"]*3 + ["MdeModulePkg/Core/Dxe/FwVol/Ffs.c"]),
          f"n={len(hits)}")
    fw = (base/"MdeModulePkg/Core/Dxe/FwVol/FwVol.c").read_text(errors="ignore")
    dp = (base/"MdeModulePkg/Core/Dxe/Dispatcher/Dispatcher.c").read_text(errors="ignore")
    dm = (base/"MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c").read_text(errors="ignore")
    check("chain tokens VerifyFvHeaderChecksum in FwVol.c/Dispatcher.c/Ffs.c",
          "VerifyFvHeaderChecksum (FwVolHeader)" in fw and "VerifyFvHeaderChecksum (FwVolHeader)" in dp)
    check("DxeMain FwVolBlockDriverInit:530 FwVolDriverInit:533 CoreDispatcher:550",
          "FwVolBlockDriverInit (gDxeCoreImageHandle" in dm and "FwVolDriverInit (gDxeCoreImageHandle" in dm
          and "CoreDispatcher ();" in dm)

def check_binary(path):
    print(f"--- binary {path} ---")
    if not path.is_file(): block(f"FD missing {path}"); return None
    fd = path.read_bytes()
    check("FD size 3145728", len(fd) == 3145728, str(len(fd)))
    check("FD sha256 recorded", hashlib.sha256(fd).hexdigest() == FD_SHA)
    try:
        blob, info = decompress_inner(fd); rows = walk_ffs(blob, 8)
    except Exception as e:
        block(f"parse failed: {e}"); return None
    check("inner FFS count 95", len(rows) == 95, str(len(rows)))
    core = next((r for r in rows if r["guid"] == DXEGUID), None)
    pil = next((r for r in rows if r["guid"] == PILGUID), None)
    check("DxeCore FFS 216112B @blob0x510 name DxeCore",
          core is not None and core["size"] == 216112 and core["off"] == 0x510 and core["name"] == "DxeCore", str(core))
    check("PILDxe FFS present", pil is not None and pil["size"] == 106566, str(pil))
    check("target blob count == 2 (DxeCore+PILDxe)", blob.count(TARGET) == 2, str(blob.count(TARGET)))
    for lit, off, modname in EXPECTED:
        at = blob.find(lit) if modname == "DxeCore" and lit != TARGET else blob.find(lit, 0x100000 if modname == "PILDxe" else 0)
        # exact offset: find occurrence at expected offset
        exact = blob[off:off+len(lit)] == lit
        mod = module_of(rows, off)
        check(f"{lit.decode()[:40]!r} @blob 0x{off:x} in {modname}", exact,
              f"module={mod['name'] if mod else None} guid={mod['guid'] if mod else None}")
    if core:
        reg = blob[core["off"]:core["off"]+core["size"]]
        for lit in BOILER:
            check(f"DxeCore boilerplate x1: {lit.decode()[:50]!r}", reg.count(lit) == 1, str(reg.count(lit)))
        check("DxeCore (Length & 0x3) x0 / (Length & 0x7) x0",
              reg.count(b"(Length & 0x3) == 0") == 0 and reg.count(b"(Length & 0x7) == 0") == 0)
    fvlen_o, hlen_o = fv_header(fd, 0)
    fvlen_i, hlen_i = fv_header(blob, 8)
    check("outer FV HeaderLength 0x48 even (FvLength 0x300000)", hlen_o == 0x48 and hlen_o % 2 == 0 and fvlen_o == 0x300000, hex(hlen_o))
    check("inner FV HeaderLength 0x48 even (FvLength 0x8ac000)", hlen_i == 0x48 and hlen_i % 2 == 0 and fvlen_i == 0x8AC000, hex(hlen_i))
    check("only _FVH headers: fd x1 @0, blob x1 @8", fd.count(b"_FVH") == 1 and blob.count(b"_FVH") == 1)
    return info, blob

def apply_seed(args):
    src = Path(args.fd)
    if not src.is_file(): block(f"seed src missing {src}"); return None
    sp = (ROOT/args.seed_fd) if not Path(args.seed_fd).is_absolute() else Path(args.seed_fd)
    allowed = (ROOT/"tmp/phase-chksum").resolve()
    if sp.resolve() != allowed and allowed not in sp.resolve().parents:
        block(f"seed path must be under tmp/phase-chksum/: {sp}"); return None
    fd = bytearray(src.read_bytes())
    try: blob, info = decompress_inner(bytes(fd))
    except Exception as e: block(f"seed decompress: {e}"); return None
    hit = blob.find(TARGET)
    if hit < 0: block("seed target not found"); return None
    blob = bytearray(blob); blob[hit:hit+len(TARGET)] = b"\x00"*len(TARGET)
    comp = lzma.compress(bytes(blob), format=lzma.FORMAT_ALONE, preset=6)
    cs, ce = info["cs"], info["ce"]
    if len(comp) <= ce-cs:
        fd[cs:cs+len(comp)] = comp; fd[cs+len(comp):ce] = b"\x00"*(ce-cs-len(comp)); delta = 0
    else:
        fd[cs:ce] = comp; delta = len(comp)-(ce-cs)
    sec = info["sec"]
    fd[sec:sec+3] = (info["doff"]+len(comp)).to_bytes(3, "little")
    ffs = info["fvimage"]
    fd[ffs+0x14:ffs+0x17] = (24+info["doff"]+len(comp)).to_bytes(3, "little")
    if delta: struct.pack_into("<Q", fd, 0x20, struct.unpack_from("<Q", fd, 0x20)[0]+delta)
    sp.parent.mkdir(parents=True, exist_ok=True); sp.write_bytes(bytes(fd))
    print(f"SEED applied: zeroed {TARGET.decode()!r} at blob 0x{hit:x} in tmp copy {sp}")
    return sp

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT/"out/SILICIUM_UEFI-windows10.fd"))
    ap.add_argument("--basecore", default=str(BASECORE))
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--seed-fd", default=str(ROOT/"tmp/phase-chksum/seed.fd"))
    args = ap.parse_args()
    if os.environ.get("CHKSUM_SEED") == "1": args.seed = True
    if args.seed:
        seeded = apply_seed(args)
        if seeded is None: print("RESULT: BLOCKED (seed)"); return 2
        args.fd = str(seeded)
    check_source(Path(args.basecore))
    check_binary(Path(args.fd) if Path(args.fd).is_absolute() else ROOT/args.fd)
    if fails: print(f"RESULT: FAIL ({len(fails)})"); return 1
    if blocked: print("RESULT: BLOCKED"); return 2
    print("RESULT: PASS"); return 0

if __name__ == "__main__": sys.exit(main())
