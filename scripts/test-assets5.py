#!/usr/bin/env python3
"""ASSETS5 snapshot tokens: disk deltas, clone du/HEADs, feed names, img names.

Stdlib only. No hashing, no du re-run (one du per clone in
logs/phase-assets5-du.log owns sizes), no recursive walks. Checks audit
tokens (DF_FREE as found, 8024834048/9429254144 baselines, deltas, gate,
du sizes, HEAD shorts/fulls, feed names, img names, r09rev absent),
live listdir img names == ASSETS4 13 (names only), r09rev absent live,
live free gate assert. Feed live state is snapshot-only (printed
UNIXNU_FEED_LIVE, not asserted vs snapshot; sibling refetch may change
it). --seed: flip df token (all occurrences) in tmp audit copy under
tmp/phase-assets5/, verify -> FAIL rc1; seed copy self-cleans.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS5-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets5"
UX = Path("/home/signalss/a71/UniXNU")
SWEET = Path("/home/signalss/a71/UniXNU-sweet")
EXPECTED_IMGS = {
    "Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img",
    "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img",
    "Mu-a71-boot-r11rev.img", "Mu-a71-boot-seclog.img",
    "Mu-a71-boot.img", "Mu-a71-boot10.img", "Mu-a71-boot11.img",
    "Mu-a71-boot12.img", "Mu-a71-boot9.img", "a71-esp-rehearsal.img",
    "a71-winpe.img",
}
FEED_NAMES = [
    "AvailabilityVersions-1c8ff76f", "IOStorageFamily-ad2e13e0",
    "UniXNU-sm8550-common-3394c251", "corecrypto-2023-5ef10490",
    "libdispatch-50d3508d", "libplatform-08d11127",
    "libpthread-67dc7894", "mu_basecore-89034cbb", "xnu-0b4b910d",
]
GATE = 7441920000
DF_TOKEN = "DF_FREE 7835652096"
DF_FLIPPED = "DF_FREE 7835652097"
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
    check("ASSETS4 baseline 8024834048 token in audit", "8024834048" in audit_text)
    check("TMPRM1 9429254144 token in audit", "9429254144" in audit_text)
    check("delta vs ASSETS4 -189181952 token in audit", "-189181952" in audit_text)
    check("delta vs TMPRM1 -1593602048 token in audit", "-1593602048" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("arithmetic vs ASSETS4 token in audit", "7835652096-8024834048=-189181952" in audit_text)
    check("arithmetic vs TMPRM1 token in audit", "7835652096-9429254144=-1593602048" in audit_text)
    check("UniXNU du 769578600 token in audit", "769578600" in audit_text)
    check("sweet du 403224 token in audit", "403224" in audit_text)
    check("UniXNU HEAD short 7b12379 token in audit", "7b12379" in audit_text)
    check("UniXNU HEAD full token in audit", "7b1237932be1c66c85b39ddb702e1473deb1cc3b" in audit_text)
    check("sweet HEAD short d3dd6fd token in audit", "d3dd6fd" in audit_text)
    check("sweet HEAD full token in audit", "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e" in audit_text)
    for name in FEED_NAMES:
        check(f"feed {name} name in audit", name in audit_text)
    check("mu_basecore-8f10084c ABSENT token in audit", "mu_basecore-8f10084c` ABSENT" in audit_text)
    check("new/vanished none token in audit", "New names: none" in audit_text and "Vanished names: none" in audit_text)
    for name in EXPECTED_IMGS:
        check(f"{name} name in audit", name in audit_text)
    check("Mu-a71-boot-r09rev.img ABSENT in audit", "Mu-a71-boot-r09rev.img ABSENT" in audit_text)
    live = {p.name for p in (ROOT / "out").glob("*.img")}
    print(f"CENSUS live_img_count={len(live)} live={sorted(live)}")
    check("live img names == ASSETS4 13", live == EXPECTED_IMGS, f"live={sorted(live)}")
    check("Mu-a71-boot-r09rev.img absent live", not (ROOT / "out" / "Mu-a71-boot-r09rev.img").exists())
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE}")
    check("live free > 7441920000 gate", free > GATE, f"free={free}")
    check("live free >= gate arithmetic", free >= GATE, f"free={free}")
    feeds = UX / "out" / "feeds"
    feed = feeds / "mu_basecore-8f10084c"
    feed_names = sorted(os.listdir(feeds)) if feeds.is_dir() else None
    print(f"UNIXNU_FEED_LIVE exists={UX.exists()} sweet_exists={SWEET.exists()} feeds_exists={feeds.exists()} feed8f_exists={feed.exists()} feed_names={feed_names} (snapshot-only, not asserted)")
    check("UniXNU clone dir present live", UX.is_dir())
    check("sweet clone dir present live", SWEET.is_dir())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS5-AUDIT.md present", AUDIT.is_file())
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
