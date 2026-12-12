#!/usr/bin/env python3
"""ASSETS4 snapshot tokens: disk delta, UniXNU du/HEAD/feed, out img census.

Stdlib only. No re-hash (ASSETS3 owns shas), no du re-run (one du in
logs/phase-assets4-du.log owns size), no recursive walks. Checks audit
tokens (DF_FREE as found, 8724459520 baseline, delta, gate, du, HEAD,
feed-absent, img names, absent names), live listdir img names+sizes vs
ASSETS3 13, r09rev absent live, live free > gate. Feed live state is
snapshot-only (printed UNIXNU_FEED_LIVE, not asserted vs snapshot;
sibling fetch retry may change it). --seed: flip df token (all
occurrences) in tmp audit copy under tmp/phase-assets4/, verify -> FAIL
rc1; seed copy self-cleans.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS4-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets4"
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
ABSENT = ["Mu-a71-boot-r09rev.img", "Mu-a71-boot12-fd12.img"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 8024834048"
DF_FLIPPED = "DF_FREE 8024834049"
BASELINE_TOKEN = "8724459520"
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
    check("baseline 8724459520 token in audit", BASELINE_TOKEN in audit_text)
    check("delta -699625472 token in audit", "-699625472" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("arithmetic token in audit", "8024834048-8724459520=-699625472" in audit_text)
    check("du 86142091 token in audit", "86142091" in audit_text)
    check("HEAD short 7b12379 token in audit", "7b12379" in audit_text)
    check("HEAD full token in audit", "7b1237932be1c66c85b39ddb702e1473deb1cc3b" in audit_text)
    check("feed absent token in audit", "mu_basecore-8f10084c ABSENT" in audit_text)
    check("new/vanished none token in audit", "New names: none" in audit_text and "Vanished names: none" in audit_text)
    for name in EXPECTED:
        check(f"{name} name in audit", name in audit_text)
    for name in ABSENT:
        check(f"{name} ABSENT in audit", f"{name} ABSENT" in audit_text)
    live = {p.name: p.stat().st_size for p in sorted((ROOT / "out").glob("*.img"))}
    print(f"CENSUS live={sorted(live.items())}")
    check("live img names == ASSETS3 13", set(live) == set(EXPECTED), f"live={sorted(live)}")
    for name, size in EXPECTED.items():
        if name in live:
            check(f"{name} live size", live[name] == size, f"live={live[name]} exp={size}")
    check("Mu-a71-boot-r09rev.img absent live", not (ROOT / "out" / "Mu-a71-boot-r09rev.img").exists())
    print(f"boot12-fd12 absent live (snapshot info)={not (ROOT / 'out' / 'Mu-a71-boot12-fd12.img').exists()}")
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE}")
    check("live free > 7441920000 gate", free > GATE, f"free={free}")
    check("live free >= gate arithmetic", free >= GATE, f"free={free}")
    feeds = UX / "out" / "feeds"
    feed = feeds / "mu_basecore-8f10084c"
    feed_names = sorted(os.listdir(feeds)) if feeds.is_dir() else None
    print(f"UNIXNU_FEED_LIVE exists={UX.exists()} feeds_exists={feeds.exists()} feed_exists={feed.exists()} feed_names={feed_names} (snapshot-only, not asserted)")
    check("UniXNU clone dir present live", UX.is_dir())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS4-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seeded = audit_text.replace(DF_TOKEN, DF_FLIPPED)
        seed_path.write_text(seeded)
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try:
            verify(seed_path.read_text(errors="replace"))  # must FAIL on df token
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
