#!/usr/bin/env python3
"""DEVSESS25 harness (host-only, stdlib, static text asserts)."""
import argparse, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DEVSESS25-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-devsess25"
TOKENS = [
 "67108864","1517568","1488896","1533952","1542144","1564672","16384",
 "APPLICABLE-4096","SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT",
 "BOOT_bytes = parsed_int × F","parsed_int","BOOT-SIZE-NOT-FOUND","exit 2","PIT-BOOT-OVERSIZE",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img","heimdall detect","adb absent expected","F = 4096",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","VolDn+Power","~10 s",
 "BOOT upload successful","no reboot command","do not flash on an unstated conversion",
 "009c477a449a1fbaadc9e71482cc885f16ab98ff","009c477",
 "a978ebad7b1bcfffa6ca84c35cf84f5949951e99","a978eba",
 "455ac0a32fe78e7f2d379f28f5c4575b286f9230","455ac0a",
 "7239865004e928306c729bdf495ce47e1eb37e12","7239865",
 "fba9b95da71113e90fa38c6813ecdde2b51949cd","fba9b95",
 "437b933caa2ab39f2e68739c390f9240540a5a6b","437b933",
 "389B","size=389","mtime_ns=1797012606081462440",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585",
 "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
 "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
 "AP-PRESENT: YES","present locally yet","stock AP is absent","RESOLVED","measured-dump-governs",
 "PITGATE22","PITGATE21","PHOTOREC22","PHOTOREC21","BISECT3","DEVSESS24","DEVSESS23",
 "tmp/phase-devsess25/","test-devsess25",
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
            copy=SCRATCH/"DEVSESS25-AUDIT-seed.md"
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
