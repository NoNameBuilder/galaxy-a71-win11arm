#!/usr/bin/env python3
"""DEVSESS52 harness (host-only, stdlib, static text asserts + reads only)."""
import argparse, hashlib, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DEVSESS52-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-devsess52"
PARSER = ROOT / "scripts" / "pit-parse.py"
DUMP = ROOT / "tmp" / "phase-flash-pit.txt"
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
BISECT_SHA = "6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585"
PHOTO_SHA = "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
BISECT_IMG_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
TOKENS = [
 "67108864","1517568","1488896","1533952","1542144","1564672","16384","8388608",
 "APPLICABLE-4096","SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT",
 "BOOT_bytes = parsed_int × F","parsed_int","BOOT-SIZE-NOT-FOUND","exit 2","PIT-BOOT-OVERSIZE",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img","heimdall detect","adb absent expected","F = 4096",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","VolDn+Power","~10 s",
 "BOOT upload successful","no reboot command","do not flash on an unstated conversion",
 "084b8602c93b7afb3c05d294901737e15c15b150","084b860",
 "b05a20147283bc93b26ea093abdf3135f4655439","b05a201",
 "22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","5a9f9a653b970576cb4b732a6039686bdcc1090d","5a9f9a6","78804753edcc5090b748c4ad85ee2f88d1893a62","7880475","1c025a60d27608f4427fccb4072dd4f9fe483401","1c025a6","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","83b26d7",
  "2651c077c5e64a976ab8f81b47167e13b2d0c94b","2651c07",
  "052739acc5e0033be362b0cd9f55ceedf240a307","052739a",
  "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","1e2bc1a",
 "c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c","c4c2eed",
 "efb36023bb45727d245b83479d39736c3a5250cd","efb3602",
 "02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91",
 "3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f","093a3aec29c966d0f660da13fcca2df228e27078","093a3ae","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1",
 "389B","size=389","mtime_ns=1797012606081462440",
 PARSER_SHA, BISECT_SHA, PHOTO_SHA, BISECT_IMG_SHA,
 "AP-PRESENT: YES","present locally yet","stock AP is absent","RESOLVED","measured-dump-governs",
 "PITGATE49","PITGATE48","PHOTOREC49","PHOTOREC48","BISECT3","DEVSESS51","DEVSESS50","DEVSESS1",
 "tmp/phase-devsess52/","test-devsess52",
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
        check("live: dump mtime_ns matches PITGATE49", st.st_mtime_ns==1797012606081462440, f"mtime_ns={st.st_mtime_ns}")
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
    check("live: PHOTO sha PHOTOREC49", psha==PHOTO_SHA, psha)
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
            copy=SCRATCH/"DEVSESS52-AUDIT-seed.md"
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
        live_checks()
        check("audit: production audit untouched",AUDIT.read_bytes()==prod_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally: cleanup()
if __name__=="__main__": sys.exit(main())
