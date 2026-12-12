#!/usr/bin/env python3
"""MODELJOINT1 harness: recompute joint memmap model, assert JOINT-CLEAR.
Stdlib only. Parses live pristine MemoryMapLib.c (read-only), replays
patch/audit-quoted descriptor transforms, runs MMUALLOC simulate() mirror.
Seed: --seed flips JOINT-CLEAR->JOINT-UNCLEAR in a tmp copy -> FAIL rc1.
"""
import ast, hashlib, importlib.util, os, re, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"MODELJOINT1-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-modeljoint1")
SRC="/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
PRI_SHA="3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
MINIMAL=0x1D2000; FV=0x8AE000; SCRB=0x10000; DXECORE=0x94000; ANC=504
FDREG=(0x9FC00000,0x300000)
fails=[]
def check(cond,label,detail=""):
    print(f"{'PASS' if cond else 'FAIL'} {label} {detail}")
    if not cond: fails.append(label)
def loadmod(name,path):
    spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def parse(t):
    return [(m.group(1),int(m.group(2),16),int(m.group(3),16),m.group(4),m.group(5),m.group(6),m.group(7),m.group(8))
            for m in re.finditer(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}',t)]
def D(n,a,l): return (n,a,l,"AddMem","SYS_MEM","SYS_MEM_CAP","Conv","WRITE_BACK_XN")
def R(n,a,l): return (n,a,l,"AddMem","MEM_RES","SYS_MEM_CAP","Reserv","WRITE_BACK_XN")
def repl(ds,name,addr,new):
    out=[]; done=False
    for d in ds:
        if not done and d[0]==name and d[1]==addr: out.extend(new); done=True
        else: out.append(d)
    assert done,(name,hex(addr)); return out
def msa(ds): return repl(ds,"DXE Heap",0x97700000,[D("DXE Heap",0x97700000,0x3000000),R("WLAN MSA",0x9A700000,0x180000),D("DXE Heap Upper",0x9A880000,0x1380000)])
def fwregions(ds):
    ds=repl(ds,"DXE Heap",0x97700000,[R("PIL CDSP Heap Tail",0x97700000,0x800000),R("PIL ADSP",0x97F00000,0x2800000)])
    return repl(ds,"DXE Heap Upper",0x9A880000,[R("PIL NPU",0x9A880000,0x80000),D("DXE Heap Upper",0x9A900000,0x1300000)])
def fwregions_minus_msa(ds): return repl(ds,"DXE Heap",0x97700000,[R("PIL CDSP Heap Tail",0x97700000,0x800000),R("PIL ADSP",0x97F00000,0x2980000),R("PIL NPU",0x9A880000,0x80000),D("DXE Heap Upper",0x9A900000,0x1300000)])
def reserved(ds): return repl(ds,"DXE Heap Upper",0x9A900000,[R("PIL IPA FW",0x9A900000,0x10000),R("PIL IPA GSI",0x9A910000,0x5000),R("PIL GPU",0x9A915000,0x2000),D("DXE Heap Upper",0x9A917000,0x12E9000)])
def reserved_minus_fw(ds): return repl(ds,"DXE Heap Upper",0x9A880000,[R("PIL IPA FW",0x9A880000,0x10000),R("PIL IPA GSI",0x9A890000,0x5000),R("PIL GPU",0x9A895000,0x2000),D("DXE Heap Upper",0x9A897000,0x12F9000)])
def reserved2(ds):
    ds=repl(ds,"DRAM Above Kernel",0xA2B00000,[D("DRAM Above Kernel",0xA2B00000,0x1500000),R("CDSP SEC",0xA4000000,0xC00000),D("DRAM Above Kernel",0xA4C00000,0xB500000),R("TIMA Region",0xB0100000,0x100000),R("RKP Region",0xB0200000,0x200000),D("DRAM Above Kernel",0xB0400000,0x9C00000),R("Modem Shared",0xBA000000,0x6000000),D("DRAM Above Kernel",0xC0000000,0x2000000),R("Camera Mem",0xC2000000,0x25800000),D("DRAM Above Kernel",0xE7800000,0x8800000)])
    return repl(ds,"DRAM Above Payload",0xF4000000,[D("DRAM Above Payload",0xF4000000,0xC000000),R("SEC DEBUG RDX",0x100000000,0x5900000),D("DRAM Above Payload",0x105900000,0xF7200000)])
def rename_tail(ds): return [("DXE Heap",)+d[1:] if d[0]=="DXE Heap Upper" and d[1]==0x9A917000 else d for d in ds]
def rename_r11(ds): return [("DXE Heap",)+d[1:] if d[0]=="DXE Heap Upper" and d[1]==0x9A900000 else d for d in ds]
def canon(ds): return rename_tail(reserved2(reserved(fwregions(msa(list(ds))))))
AUDIT_TOKENS=["JOINT-CLEAR","JOINT-VIOLATION-FOUND","0x1D2000","0x966000","0x794000","0x3B83000","0x39B1000",
 "0x2F8D0","0x297B0","0x12B9730","0x44D6850","0x44D37C0","0x12BA760","0x2FD1760","0x12D0730","0x6570","0x3217000",
 "0x97700000+0x04500000","0x9A917000+0x012E9000","0x9A900000+0x01300000","0x97700000+0x03000000","0x9A897000+0x012F9000",
 "0x2C840","0x2E8A0","0x3B80000","0x39AE000","0x967000","0x795000","0x267E000","0x24AC000","0x97D000","0x7AB000",
 "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99","MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128",
 "0x9FC00000","UEFI FD","GPU_CC","MDSS","IMEM Base","QTIMER","0x1FCB00000","0x438D000","MEMMAPFD-AUDIT.md",
 "R08FD2-AUDIT.md","R09FD4-AUDIT.md","R11FD2-AUDIT.md","FD12BUILD-AUDIT.md","FD10-REPORT.md","FD2-REPORT.md",
 "HANGSYNTH221-AUDIT.md","scripts/test-modeljoint1.py","tmp/phase-modeljoint1","0x8AE000","0x94000","0x9F59F0","0x9C6120"]
def check_audit(path):
    out=[]
    if not os.path.lexists(path): return [f"audit absent {path}"]
    t=open(path,encoding="utf-8",errors="replace").read()
    for tok in AUDIT_TOKENS:
        if tok not in t: out.append(f"audit token missing {tok!r}")
    return out
def main():
    seed="--seed" in sys.argv; target=AUDIT
    if seed:
        os.makedirs(SCRATCH,exist_ok=True); target=os.path.join(SCRATCH,"seed-audit.md")
        t=open(AUDIT,encoding="utf-8").read(); flipped=t.replace("JOINT-CLEAR","JOINT-UNCLEAR")
        assert flipped!=t; open(target,"w",encoding="utf-8").write(flipped)
        print("SEED flipped JOINT-CLEAR->JOINT-UNCLEAR in",target)
    af=check_audit(target)
    for f in af: print("FAIL",f); fails.append(f)
    if seed:
        shutil.rmtree(SCRATCH,ignore_errors=True)
        print("RESULT FAIL (seed)" if fails else "RESULT PASS (seed-unexpected)")
        return 1 if fails else 0
    # live pristine
    if not os.path.lexists(SRC): check(False,"live pristine MemoryMapLib.c absent"); print("RESULT FAIL"); return 1
    raw=open(SRC,"rb").read(); sha=hashlib.sha256(raw).hexdigest()
    check(sha==PRI_SHA,"pristine sha256 pin",sha[:12])
    PRI=parse(raw.decode(errors="replace"))
    check(len(PRI)==71,"pristine 71 descriptors",str(len(PRI)))
    mm=loadmod("mmualoc",os.path.join(ROOT,"scripts","test-mmualoc.py"))
    tree=ast.parse(open(os.path.join(ROOT,"scripts","test-secphit.py")).read()); SECP={}
    for n in tree.body:
        if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ("PRISTINE","FD10"):
            SECP[n.targets[0].id]=ast.literal_eval(n.value)
    check([tuple(d[:7]) for d in PRI]==[tuple(x) for x in SECP["PRISTINE"]],"pristine==secphit PRISTINE")
    stages={"pristine":list(PRI),"FD2":list(PRI),"memmaprev":reserved2(list(PRI)),
      "r08rev":rename_tail(reserved2(reserved(fwregions_minus_msa(list(PRI))))),
      "r09rev":reserved2(reserved_minus_fw(msa(list(PRI)))),
      "r11rev":rename_r11(reserved2(fwregions(msa(list(PRI))))),
      "FD10":canon(list(PRI)),"FD12":canon(list(PRI))}
    check([tuple(d[:7]) for d in stages["FD10"]]==[tuple(x) for x in SECP["FD10"]],"canonical replay==secphit FD10 89-list")
    check(stages["FD10"]==stages["FD12"],"FD10 list==FD12 list")
    EXP={"pristine":(71,41,0x3B83000,0x39B1000),"FD2":(71,41,0x3B83000,0x39B1000),
         "memmaprev":(82,44,0x3B80000,0x39AE000),"r08rev":(88,46,0x967000,0x795000),
         "r09rev":(87,46,0x267E000,0x24AC000),"r11rev":(86,47,0x97D000,0x7AB000),
         "FD10":(89,47,0x966000,0x794000),"FD12":(89,47,0x966000,0x794000)}
    worst=None; ovsets={}
    for name,ds in stages.items():
        seg=next(d for d in ds if d[0]=="DXE Heap"); seg_top=seg[1]+seg[2]
        res_n,alloc_n=mm.hob_counts(ds)
        allocs=mm.simulate(ds,seg_top); mmu=len(allocs)
        low=56+(res_n+alloc_n)*48+ANC+mmu*48+3*48
        topalloc=FV+SCRB+DXECORE+mmu*0x1000
        length=((seg_top-topalloc)-(((seg[1]+low)+0xFFF)&~0xFFF))&~0xFFF
        margin=length-MINIMAL
        cnt,emmu,elen,emarg=EXP[name]
        check(len(ds)==cnt and mmu==emmu and length==elen and margin==emarg,
              f"{name} count/mmu/Length/margin",f"count={len(ds)} mmu={mmu} Length={length:#x} margin={margin:#x} seg={seg[1]:#x}+{seg[2]:#x} res={res_n} alloc={alloc_n} low={low:#x} top={topalloc:#x}")
        check(margin>=0x794000,f"{name} margin>=worst 0x794000")
        check(seg[2]-(mmu*0x1000+mmu*48)>0,f"{name} segment residual after MMU>0",f"{seg[2]-(mmu*0x1000+mmu*48):#x}")
        check(128-len(ds)>=39,f"{name} cap128 margin>=39",str(128-len(ds)))
        check(all(d[1]%0x1000==0 and d[2]%0x1000==0 and d[2]>0 for d in ds),f"{name} all page-aligned")
        s=sorted(ds,key=lambda d:d[1]); ov=frozenset((a[0],b[0]) for a,b in zip(s,s[1:]) if b[1]<a[1]+a[2])
        ovsets[name]=ov
        vsfd=[d[0] for d in ds if d[1]<FDREG[0]+FDREG[1] and FDREG[0]<d[1]+d[2]]
        check(vsfd==["UEFI FD"],f"{name} vs FD region only UEFI FD self",str(vsfd))
        lo=min(allocs); inter=[d[0] for d in ds if d[0]!="DXE Heap" and d[1]<seg_top and lo<d[1]+d[2]]
        check(not inter,f"{name} no non-segment descriptor intersects MMU range",str(inter))
        worst=margin if worst is None else min(worst,margin)
    want=frozenset({("GPU_CC","GPU_CPR"),("MDSS","DISP_CC"),("IMEM Base","IMEM Cookie Base"),("QTIMER","APSS_WDT_TMR1")})
    check(all(v==want for v in ovsets.values()),"overlap set identical 4 pristine pairs all stages",str([sorted(v) for v in ovsets.values()][:1]))
    check(worst==0x794000,"worst stage margin 0x794000 (FD10/FD12)",hex(worst))
    check(MINIMAL==0x10000+450*0x1000,"Minimal 0x1D2000 = 0x10000+0x1C2000")
    print(f"VERDICT JOINT-CLEAR worst_margin={worst:#x} stages={ {k:len(v) for k,v in stages.items()} }")
    if fails: print(f"RESULT FAIL ({len(fails)})"); return 1
    print("RESULT PASS"); return 0
if __name__=="__main__": sys.exit(main())
