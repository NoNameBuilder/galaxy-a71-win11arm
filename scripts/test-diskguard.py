#!/usr/bin/env python3
"""DISKGUARD audit tokens + live bounded checks.

Stdlib only. Audit tokens: DF_FREE as found in DISKGUARD audit, gate,
margin, UniXNU du, live DF snapshot token, img names/sizes, class
tokens (NEVER/EVIDENCE/SCRATCH-RESIDUE??/USER-DATA), five NEVER-row
tokens verbatim. Live: out/ listdir 13 imgs vs ASSETS3/4 sizes,
stockxbl/xbl.elf size, vendor/drivers + UniXNU dirs present, live
free >= gate. No walks beyond out/ listdir + single-file stat.
--seed: NEVER->SAFE flip (all occurrences) in tmp audit copy under
tmp/phase-diskguard/, verify must FAIL rc1; seed copy self-cleans.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DISKGUARD-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-diskguard"
UX = Path("/home/signalss/a71/UniXNU")
EXPECTED = {
    "Mu-a71-boot-bisect.img": 1517568,
    "Mu-a71-boot-pristine.img": 1488896,
    "Mu-a71-boot-seclog.img": 1542144,
    "Mu-a71-boot-memmaprev.img": 1564672,
    "Mu-a71-boot12.img": 1564672,
    "Mu-a71-boot11.img": 1564672,
    "Mu-a71-boot10.img": 1533952,
    "Mu-a71-boot9.img": 1533952,
    "Mu-a71-boot.img": 1519616,
    "a71-esp-rehearsal.img": 805340672,
    "a71-winpe.img": 1677721600,
    "Mu-a71-boot-r08rev.img": 1564672,
    "Mu-a71-boot-r11rev.img": 1564672,
}
GATE = 7441920000
DF_TOKEN = "DF_FREE 8024834048"
NEVER_TOKENS = [
    "tmp/stockxbl/xbl.elf | 4194304 | NEVER",
    "vendor/drivers | 95190",
    "vendor/ | 11997",
    "/home/signalss/a71/UniXNU | 86142091 | NEVER",
    "out/ (13 imgs) | 2500021760 | NEVER",
]
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def verify(audit_text):
    check("df token as found in audit", DF_TOKEN in audit_text, f"missing {DF_TOKEN!r}")
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin +582914048 token in audit", "+582914048" in audit_text)
    check("arithmetic token in audit", "8024834048-8724459520=-699625472" in audit_text)
    check("baseline 8724459520 token in audit", "8724459520" in audit_text)
    check("live DF snapshot 9270173696 token in audit", "9270173696" in audit_text)
    check("live margin 1828253696 token in audit", "1828253696" in audit_text)
    check("UniXNU du 86142091 token in audit", "86142091" in audit_text)
    check("vendor/drivers 766 summary-fact token in audit", "766" in audit_text)
    check("out depth<=2 total token in audit", "2534746865" in audit_text)
    check("13-img sum token in audit", "2500021760" in audit_text)
    check("EVIDENCE logs row token in audit", "logs/ | 27388443 | EVIDENCE" in audit_text)
    check("SCRATCH-RESIDUE?? class token in audit", "SCRATCH-RESIDUE??" in audit_text)
    check("phase-image residue token in audit", "tmp/phase-image | 540104008" in audit_text or "tmp/phase-image | 540104008 | SCRATCH-RESIDUE??" in audit_text)
    check("USER-DATA Downloads token in audit", "47985617722" in audit_text and "USER-DATA" in audit_text)
    for tok in NEVER_TOKENS:
        check(f"NEVER-class token {tok!r} in audit", tok in audit_text, f"missing {tok!r}")
    for name in EXPECTED:
        check(f"{name} name in audit", name in audit_text)
    live = {p.name: p.stat().st_size for p in sorted((ROOT / "out").glob("*.img"))}
    print(f"CENSUS live={sorted(live.items())}")
    check("live img names == ASSETS3 13", set(live) == set(EXPECTED), f"live={sorted(live)}")
    for name, size in EXPECTED.items():
        if name in live:
            check(f"{name} live size", live[name] == size, f"live={live[name]} exp={size}")
    xbl = ROOT / "tmp" / "stockxbl" / "xbl.elf"
    check("tmp/stockxbl/xbl.elf live size 4194304", xbl.is_file() and xbl.stat().st_size == 4194304,
          f"exists={xbl.exists()} size={xbl.stat().st_size if xbl.exists() else 'ABSENT'}")
    check("vendor/drivers dir present live", (ROOT / "vendor" / "drivers").is_dir())
    check("UniXNU clone dir present live", UX.is_dir())
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE}")
    check("live free >= gate", free >= GATE, f"free={free}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("DISKGUARD-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seeded = audit_text.replace("NEVER", "SAFE")
        seed_path.write_text(seeded)
        print(f"SEED audit copy={seed_path} flipped NEVER->SAFE (all occurrences in copy)")
        try:
            verify(seed_path.read_text(errors="replace"))  # must FAIL on NEVER tokens
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
