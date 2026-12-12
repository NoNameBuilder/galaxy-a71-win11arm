#!/usr/bin/env python3
"""DEVSESS18 harness (host-only, stdlib, static text asserts)."""
import argparse, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DEVSESS18-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-devsess18"
TOKENS = [
 "67108864","1517568","1488896","1533952","1542144","1564672","16384",
 "APPLICABLE-4096","SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT",
 "BOOT_bytes = parsed_int × F","parsed_int","BOOT-SIZE-NOT-FOUND","exit 2","PIT-BOOT-OVERSIZE",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img","heimdall detect","adb absent expected","F = 4096",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","VolDn+Power","~10 s",
 "BOOT upload successful","no reboot command","do not flash on an unstated conversion",
 "bab4323c622dc8e8413d3308c8aab2bbf9b2e344","bab4323",
 "fd10e1ea54a120cda0bdddc00d653707e3d911b4","fd10e1e",
 "c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2","c10d4bc",
 "edfd92234d65c254de5f243a84cb297ac6d8d1f9","edfd922",
 "de3948362bd730439c2c831342b6714c22606d04","de39483",
 "389B","size=389","mtime_ns=1797012606081462440",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585",
 "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
 "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
 "AP-PRESENT: YES","present locally yet","RESOLVED","measured-dump-governs",
 "PITGATE16","PITGATE15","PHOTOREC15","PHOTOREC14","BISECT3","DEVSESS17","DEVSESS16",
 "tmp/phase-devsess18/","test-devsess18",
]
FAILS=[]; CHECKS=0
def check(name, ok, detail=""):
    global CHECKS; CHECKS+=1
    print(f"{'PASS' if ok else 'FAIL'} {name}"+(f" :: {detail}" if detail and not ok else ""))
    if not ok: FAILS.append(name)
    return ok
def cleanup():
    if SCRATCH.is_dir(): shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")
def verify(text,label):
    for tok in TOKENS: check(f"{label}: token present: {tok!r}", tok in text)
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--seed",action="store_true",help="flip 67108864 in tmp copy; asserts must FAIL rc1")
    args=ap.parse_args()
    if not AUDIT.is_file(): print(f"BLOCKED: audit missing {AUDIT}",file=sys.stderr); return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents: print(f"BLOCKED: scratch escapes project: {SCRATCH}",file=sys.stderr); return 2
    prod_before=AUDIT.read_bytes()
    try:
        SCRATCH.mkdir(parents=True,exist_ok=True)
        if args.seed:
            copy=SCRATCH/"DEVSESS18-AUDIT-seed.md"
            seeded=prod_before.decode(errors="replace").replace("67108864","67108865")
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy","67108865" in seeded and "67108864" not in seeded)
            verify(copy.read_text(errors="replace"),"seed")
            check("seed: production audit untouched",AUDIT.read_bytes()==prod_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): {len(FAILS)} failure(s), {CHECKS} checks"+(" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0
        text=AUDIT.read_text(errors="replace"); verify(text,"audit")
        check("audit: 67108864 token count >= 3",text.count("67108864")>=3,f"count={text.count('67108864')}")
        check("audit: 1517568 token present","1517568" in text)
        check("audit: exit-2 token present","exit 2" in text and "BOOT-SIZE-NOT-FOUND" in text)
        check("audit: production audit untouched",AUDIT.read_bytes()==prod_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally: cleanup()
if __name__=="__main__": sys.exit(main())
