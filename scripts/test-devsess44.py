#!/usr/bin/env python3
"""DEVSESS44 harness (host-only, stdlib, static text asserts + reads only)."""
import argparse, hashlib, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DEVSESS44-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-devsess44"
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
 "a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c",
 "e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3",
 "b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6",
 "48c0dff12bbf47398384741b8a6b48fd0dbf271b","48c0dff",
 "812d238c0b2a8b1291003bcd96236df9684fac51","812d238",
 "8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c",
 "6fcbe888d16a76a77953317f0918697dbc47a608","6fcbe88",
 "a46b3071d168a57264537c157d3ee805ef354f69","a46b307",
 "303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820",
 "cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7",
 "3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f",
 "046a34b9228f93cce79e75a876f78657bfd7aa2c","046a34b",
 "8aa079a3f3e44afeeba4351f2322b1c39e68e6ea","8aa079a",
 "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","feb60d1",
 "389B","size=389","mtime_ns=1797012606081462440",
 PARSER_SHA, BISECT_SHA, PHOTO_SHA, BISECT_IMG_SHA,
 "AP-PRESENT: YES","present locally yet","stock AP is absent","RESOLVED","measured-dump-governs",
 "PITGATE41","PITGATE40","PHOTOREC41","PHOTOREC40","BISECT3","DEVSESS43","DEVSESS42","DEVSESS1",
 "tmp/phase-devsess44/","test-devsess44",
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
        check("live: dump mtime_ns matches PITGATE41", st.st_mtime_ns==1797012606081462440, f"mtime_ns={st.st_mtime_ns}")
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
    check("live: PHOTO sha PHOTOREC41", psha==PHOTO_SHA, psha)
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
            copy=SCRATCH/"DEVSESS44-AUDIT-seed.md"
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
