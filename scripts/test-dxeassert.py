#!/usr/bin/env python3
"""DXEASSERT harness (stdlib only). Census DxeCore assert-like strings in FD10.
Seed: --seed flips '>'->'<' in 'Length >= MinimalMemorySizeNeeded' hit in tmp FD copy, must FAIL rc=1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED."""
import argparse, hashlib, lzma, os, re, struct, sys, uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
FV_IMAGE_GUID=uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID=uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
DXECORE_GUID="D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
FD10_SHA="11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
RE_ASCII=re.compile(rb"[ -~]{4,}")
RE_CMP=re.compile(r"==|!=|>=|<=")
fails=[]; blocked=False
def check(label,ok,detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}"+(f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok
def block(label,detail=""):
    global blocked; blocked=True; print(f"BLOCKED  {label}  {detail}")
def a8(x): return (x+7)&~7
def fv_header_start(blob,base):
    fvlen,=struct.unpack_from("<Q",blob,base+0x20); hlen,=struct.unpack_from("<H",blob,base+0x30); ext,=struct.unpack_from("<H",blob,base+0x34)
    if ext:
        ea=base+ext; esz,=struct.unpack_from("<I",blob,ea+16); return fvlen,a8(ea+esz)
    return fvlen,a8(base+hlen)
def walk_ffs(blob,base):
    fvlen,start=fv_header_start(blob,base); rows=[]; p=start; end=base+fvlen
    while p+24<=end:
        g=blob[p:p+16]
        if g in (b"\xff"*16,b"\x00"*16): break
        size=blob[p+0x14]|blob[p+0x15]<<8|blob[p+0x16]<<16
        if size<24 or p+size>end: break
        rows.append({"off":p,"guid":str(uuid.UUID(bytes_le=g)).upper(),"size":size}); p=a8(p+size)
    return rows
def decompress_inner(fd):
    start=0
    while True:
        i=fd.find(FV_IMAGE_GUID.bytes_le,start)
        if i<0: raise ValueError("FV_IMAGE GUID not found")
        start=i+1; sec=i+24; size=int.from_bytes(fd[sec:sec+3],"little")
        if fd[sec+3]!=0x02 or fd[sec+4:sec+20]!=LZMA_GUID.bytes_le: continue
        doff,=struct.unpack_from("<H",fd,sec+20); comp=fd[sec+doff:sec+size]
        out=lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        return out,{"fvimage_off":i,"guided_sec_off":sec,"doff":doff,"comp_start":sec+doff,"comp_end":sec+size}
# (literal, PE file offset) PE starts at FFS+28, PE in FFS slice
LENGTH3=[(b"Length >= MinimalMemorySizeNeeded",0x1d698),(b"(*Length & 0xFFF) == 0",0x1dde8),(b"(Length & 0x1) == 0",0x1de40)]
TOP_OTHER=[
 (b"(*PhysicalStart & 0xFFF) == 0",0x1dd80),(b"(Start & 0xFFF) == 0",0x1dda0),
 (b"(MergeGcdMapEntry.BaseAddress & 0xFFF) == 0",0x1ddb8),
 (b"((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0",0x21260),
 (b"(StackBase & 0xFFF) == 0",0x1de00),(b"StackBase != 0",0x1df30),
 (b"((*(EFI_HOB_GENERIC_HEADER **)&(Hob))->HobType) == 0x0001",0x1dcb8),
 (b"((UINTN)ExceptionHandlersStart & mExceptionVectorAlignmentMask) == 0",0x21210),
 (b"!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)",0x1e150),
 (b"((BOOLEAN)(0==1))",0x1ea28),
 (b"CpuHob != ((void *) 0)",0x1e918),(b"NewHobList != ((void *) 0)",0x1e3c8),
 (b"gHobList != ((void *) 0)",0x1e3e8),(b"HobStart != ((void *) 0)",0x1e420),
 (b"DxeCoreHob.Raw != ((void *) 0)",0x1e378),(b"VectorInfo != ((void *) 0)",0x1e528),
 (b"gCpu != ((void *) 0)",0x1e398),(b"gBS != ((void *) 0)",0x1e9a8),
 (b"gDxeCoreST != ((void *) 0)",0x1e950),(b"FwVolHeader != ((void *) 0)",0x1e4d0),
 (b"GuidedHeader->CommonHeader.Type == 0x02",0x1dc80),
 (b"Decompress != ((void *) 0)",0x1e458),(b"Pages != 0",0x1df00),
 (b"Divisor != 0",0x1df10),(b"TimerFreq != 0",0x1df20),
 (b"Found",0x1c9d5),(b"FALSE",0x1ccac),
 (b"End > Start",0x1ce78),(b"Entry->Start < Entry->End",0x1d540),
 (b"*SectionInstance > 0",0x1dcf8),
]
def analyze(fd):
    blob,info=decompress_inner(fd); rows=walk_ffs(blob,8)
    core=next((r for r in rows if r["guid"]==DXECORE_GUID),None)
    return blob,info,rows,core
def run_checks(tag,fd):
    print(f"--- {tag} ---")
    check(f"{tag} size==3145728",len(fd)==3145728,f"got {len(fd)}")
    check(f"{tag} sha256==FD10",hashlib.sha256(fd).hexdigest()==FD10_SHA,hashlib.sha256(fd).hexdigest()[:16])
    try: blob,info,rows,core=analyze(fd)
    except Exception as e: block(f"{tag} parse failed",str(e)); return
    check(f"{tag} inner FFS==95",len(rows)==95,f"got {len(rows)}")
    check(f"{tag} DxeCore FFS 216112 present",core is not None and core["size"]==216112,f"{core}")
    if core is None: return
    reg=blob[core["off"]:core["off"]+core["size"]]
    check(f"{tag} PE MZ at FFS+28",reg[28:30]==b"MZ")
    pe=reg[28:]
    strs=[(m.start(),m.group().decode()) for m in RE_ASCII.finditer(pe)]
    check(f"{tag} PE ascii>=4 strings==1074",len(strs)==1074,f"got {len(strs)}")
    al=[(o,s) for o,s in strs if "%" not in s and RE_CMP.search(s)]
    lh=[(o,s) for o,s in al if "Length" in s]
    decor=[(o,s) for o,s in al if set(s)<=set("= ")]
    check(f"{tag} assert-like hits==144 unique==144",len(al)==144 and len({s for _,s in al})==144,f"got {len(al)}/{len({s for _,s in al})}")
    check(f"{tag} Length assert-like==10",len(lh)==10,f"got {len(lh)}")
    check(f"{tag} other assert-like==134, pure ==== decorative==3 (+1 Guarded Bitmap banner)",len(al)-len(lh)==134 and len(decor)==3,f"other={len(al)-len(lh)} decor={len(decor)}")
    for lit,off in LENGTH3:
        check(f"{tag} Length3 {lit.decode()!r} x1 @PE+0x{off:x}",pe.count(lit)==1 and pe.find(lit)==off,f"count={pe.count(lit)} at=0x{pe.find(lit):x}")
    for lit,off in TOP_OTHER:
        check(f"{tag} other {lit[:48]!r} @PE+0x{off:x}",pe.find(lit)==off,f"at=0x{pe.find(lit):x} count={pe.count(lit)}")
    check(f"{tag} ASSERT fmt x1",pe.count(b"ASSERT [%a] %a(%d): %a")==1)
    check(f"{tag} ASSERT_EFI_ERROR fmt x1",pe.count(b"ASSERT_EFI_ERROR (Status = %r)")==1)
    for lit in [b"FATAL ERROR - RaiseTpl",b"FATAL ERROR - RestoreTpl",b"AllocatePool: failed to allocate",b"AllocatePoolPages: failed to allocate",b"version number of the DXE Memory Protection Settings HOB is invalid",b"MemoryBaseAddress=0x",b"CoreInitializeMemoryServices:",b"BaseAddress - 0x%lx Length - 0x%lx"]:
        check(f"{tag} deadloop/fmt {lit[:40]!r} present",lit in pe)
    check(f"{tag} Heap-guard both-enabled string ABSENT (dead code)",b"Heap guard and freed memory guard cannot be enabled" not in pe)
    check(f"{tag} 'Out of memory' absent, 'Out of Resources' present",b"Out of memory" not in pe and b"Out of Resources" in pe)
def apply_seed(src):
    if not src.is_file(): block(f"seed src missing {src}"); return None
    seed_path=ROOT/"tmp/phase-dxeassert/seed.fd"
    seed_path.parent.mkdir(parents=True,exist_ok=True)
    fd=bytearray(src.read_bytes())
    try: blob,info=analyze(bytes(fd))[:2] if False else decompress_inner(bytes(fd))
    except Exception as e: block("seed decompress failed",str(e)); return None
    lit=b"Length >= MinimalMemorySizeNeeded"; hit=blob.find(lit)
    if hit<0: block("seed target absent"); return None
    b=bytearray(blob); b[hit+lit.index(b">")]=0x3c  # '>' -> '<'
    new_comp=lzma.compress(bytes(b),format=lzma.FORMAT_ALONE,preset=6)
    cs,ce=info["comp_start"],info["comp_end"]; old=ce-cs
    if len(new_comp)<=old:
        fd[cs:cs+len(new_comp)]=new_comp; fd[cs+len(new_comp):ce]=b"\x00"*(old-len(new_comp)); delta=0
    else:
        fd[cs:ce]=new_comp; delta=len(new_comp)-old
    sec=info["guided_sec_off"]; new_guided=info["doff"]+len(new_comp)
    fd[sec:sec+3]=new_guided.to_bytes(3,"little"); ffs=info["fvimage_off"]
    fd[ffs+0x14:ffs+0x17]=(24+new_guided).to_bytes(3,"little")
    if delta:
        ofvlen,=struct.unpack_from("<Q",fd,0x20); struct.pack_into("<Q",fd,0x20,ofvlen+delta)
    seed_path.write_bytes(bytes(fd))
    print(f"SEED applied: flipped byte in {lit.decode()!r} at blob 0x{hit:x} -> {seed_path}")
    return seed_path
def main():
    ap=argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd",default=str(ROOT/"out/SILICIUM_UEFI-windows10.fd"))
    ap.add_argument("--seed",action="store_true")
    args=ap.parse_args()
    if os.environ.get("DXEASSERT_SEED")=="1": args.seed=True
    path=ROOT/"out/SILICIUM_UEFI-windows10.fd"
    if Path(args.fd)!=path: path=Path(args.fd)
    if args.seed:
        seeded=apply_seed(path)
        if seeded is None: print("RESULT: BLOCKED (seed)"); return 2
        path=seeded
    if not path.is_file(): block(f"FD missing {path}"); print("RESULT: BLOCKED"); return 2
    run_checks("FD10" if not args.seed else "SEEDED",path.read_bytes())
    if fails: print(f"RESULT: FAIL ({len(fails)})"); return 1
    if blocked: print("RESULT: BLOCKED"); return 2
    print("RESULT: PASS"); return 0
if __name__=="__main__": sys.exit(main())
