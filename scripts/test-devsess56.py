#!/usr/bin/env python3
"""DEVSESS56 harness (host-only, stdlib, static text asserts + reads only)."""
import argparse, hashlib, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DEVSESS56-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-devsess56"
PARSER = ROOT / "scripts" / "pit-parse.py"
DUMP = ROOT / "tmp" / "phase-flash-pit.txt"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585"
PHOTO_SHA = "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
BISECT_IMG_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
TOKENS = [
 "67108864","1517568","1488896","1533952","1542144","1564672","16384","8388608",
 "APPLICABLE-4096","SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","PHOTO-STALE","389B rc2 STOP MATCH",
 "BOOT_bytes = parsed_int × F","parsed_int","BOOT-SIZE-NOT-FOUND","exit 2","PIT-BOOT-OVERSIZE",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img","heimdall detect","adb absent expected","F = 4096",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","VolDn+Power","~10 s",
 "BOOT upload successful","no reboot command","do not flash on an unstated conversion",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "897e79cd00d160359fec77611728cadb8a8714a5","897e79c",
 "24345ae1435fedf1264af37af4244d9eeec4c22a","24345ae",
 "451ba728982b6820e2fc14e4eb093ed23d8ac89c","451ba72",
 "51b5981fc18f32f29436e2dc46e14815040d69a4","51b5981",
 "7fe8a5e2a3f1c98255cf861d20526f6ed666fa51","7fe8a5e",
 "2dd786ee093cd00cbae83662243f9d1343ab0442","2dd786e",
 "62d86e9520239bfe2eca67df3c2bf5b4b7cf298c","62d86e9",
 "3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f",
 "7dade916729b866e0e002ee50d21e131d666a44c","7dade91",
 "389B","size=389","mtime_ns=1797012606081462440",
 PARSER_SHA, BISECT_SHA, PHOTO_SHA, BISECT_IMG_SHA,
 "AP-PRESENT: YES","present locally yet","stock AP is absent","is **not","STILL LIVE in `BISECT-PROTOCOL.md` Safety","RESOLVED","measured-dump-governs",
 "PITGATE53","PITGATE52","PHOTOREC53","PHOTOREC52","BISECT3","DEVSESS55","DEVSESS1",
 "tmp/phase-devsess56/","test-devsess56",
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
def live_checks():
    check("live: dump present", DUMP.is_file())
    if DUMP.is_file():
        data=DUMP.read_bytes(); st=DUMP.stat()
        print(f"live dump size={st.st_size} mtime_ns={st.st_mtime_ns}")
        check("live: dump size=389", st.st_size==389, f"size={st.st_size}")
        check("live: dump mtime_ns matches PITGATE53", st.st_mtime_ns==1797012606081462440, f"mtime_ns={st.st_mtime_ns}")
        check("live: dump 0 Entry # blocks", data.count(b"Entry #")==0, f"count={data.count(b'Entry #')}")
        check("live: dump is failed Heimdall junk", b"ERROR: Protocol initialisation failed!" in data)
    sha=hashlib.sha256(PARSER.read_bytes()).hexdigest(); print(f"parser sha256={sha} size={PARSER.stat().st_size}")
    check("live: parser sha matches", sha==PARSER_SHA, sha)
    check("live: parser size 6666", PARSER.stat().st_size==6666)
    bisect=(ROOT/"BISECT-PROTOCOL.md").read_text(errors="replace")
    bsha=hashlib.sha256(bisect.encode()).hexdigest(); print(f"BISECT lines={len(bisect.splitlines())} sha256={bsha}")
    check("live: BISECT 543 lines", len(bisect.splitlines())==543)
    check("live: BISECT sha BISECT3", bsha==BISECT_SHA, bsha)
    photo=(ROOT/"PHOTO-INTAKE.md").read_text(errors="replace")
    psha=hashlib.sha256(photo.encode()).hexdigest(); print(f"PHOTO lines={len(photo.splitlines())} sha256={psha}")
    check("live: PHOTO 48 lines", len(photo.splitlines())==48)
    check("live: PHOTO sha PHOTOREC53", psha==PHOTO_SHA, psha)
    check("live: PHOTO fd12 absent (gap-not-stale)", "fd12" not in photo)
    sec5=photo.split("## 5.")[1] if "## 5." in photo else ""
    check("live: PHOTO standalone (A1) absent in sec5 (gap-not-stale)", len(re.findall(r"\(A1\)(?![ab])", sec5))==0)
    check("live: PHOTO 67108864 absent (web-only)", "67108864" not in photo)
    for name,size in {"Mu-a71-boot-pristine.img":1488896,"Mu-a71-boot-bisect.img":1517568,"Mu-a71-boot10.img":1533952,"Mu-a71-boot-seclog.img":1542144,"Mu-a71-boot12-fd12.img":1564672,"Mu-a71-boot-r09rev.img":1564672,"Mu-a71-boot-r08rev.img":1564672,"Mu-a71-boot-r11rev.img":1564672}.items():
        p=ROOT/"out"/name; got=p.stat().st_size if p.is_file() else None
        print(f"out {name} size={got}")
        check(f"live: out/{name} size {size}", got==size, f"got={got}")
    bsha2=hashlib.sha256((ROOT/"out/Mu-a71-boot-bisect.img").read_bytes()).hexdigest()
    check("live: bisect img sha", bsha2==BISECT_IMG_SHA, bsha2)
    check("live: 16384*4096=67108864", 16384*4096==67108864)
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--seed",action="store_true",help="flip 67108864 in tmp copy; asserts must FAIL rc1")
    args=ap.parse_args()
    if not AUDIT.is_file(): print(f"BLOCKED: audit missing {AUDIT}",file=sys.stderr); return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents: print(f"BLOCKED: scratch escapes project: {SCRATCH}",file=sys.stderr); return 2
    prod_before=AUDIT.read_bytes()
    try:
        SCRATCH.mkdir(parents=True,exist_ok=True)
        if args.seed:
            copy=SCRATCH/"DEVSESS56-AUDIT-seed.md"
            seeded=prod_before.decode(errors="replace").replace("67108864","67108865")
            copy.write_text(seeded)
            check("seed: flip applied in tmp copy","67108865" in seeded and "67108864" not in seeded)
            verify(copy.read_text(errors="replace"),"seed")
            check("seed: production audit untouched",AUDIT.read_bytes()==prod_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): {len(FAILS)} failure(s), {CHECKS} checks"+(" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0
        text=AUDIT.read_text(errors="replace"); verify(text,"audit")
        check("audit: 67108864 token present","67108864" in text)
        check("audit: 1517568 token present","1517568" in text)
        check("audit: exit-2 token present","exit 2" in text and "BOOT-SIZE-NOT-FOUND" in text)
        live_checks()
        check("audit: production audit untouched",AUDIT.read_bytes()==prod_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally: cleanup()
if __name__=="__main__": sys.exit(main())
