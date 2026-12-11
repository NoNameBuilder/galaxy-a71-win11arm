#!/usr/bin/env python3
"""ASSETS6 snapshot tokens: df deltas/gate, live feeds (mu+symlink), img census, HEADs.

Stdlib only. No hashing, no du/walks (one du in logs/phase-assets6-du.log owns
mu size). Hard asserts = audit tokens (DF_FREE as found, 347161698 TMPRM4
baseline, gate, du, HEADs, feed/img names). Live feeds/img/DF printed;
img live accepted as snapshot-13 or snapshot+r09rev (R09FD4 may land
mid/post-lane per spec); symlink+mu structural, DF volatile printed.
--seed: flip df token in tmp audit copy under tmp/phase-assets6/ -> FAIL rc1.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS6-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets6"
UX = Path("/home/signalss/a71/UniXNU")
SWEET = Path("/home/signalss/a71/UniXNU-sweet")
FEEDS = UX / "out" / "feeds"
EXPECTED_IMGS = {
    "Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img",
    "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img",
    "Mu-a71-boot-r11rev.img", "Mu-a71-boot-seclog.img",
    "Mu-a71-boot.img", "Mu-a71-boot10.img", "Mu-a71-boot11.img",
    "Mu-a71-boot12.img", "Mu-a71-boot9.img", "a71-esp-rehearsal.img",
    "a71-winpe.img",
}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 9010442240"
DF_FLIPPED = "DF_FREE 9010442241"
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
    check("ASSETS5 baseline 7835652096 token in audit", "7835652096" in audit_text)
    check("delta vs ASSETS5 1174790144 token in audit", "1174790144" in audit_text)
    check("arithmetic vs ASSETS5 token in audit", "9010442240-7835652096=1174790144" in audit_text)
    check("TMPRM4-after baseline 9040936960 token in audit", "9040936960" in audit_text)
    check("delta vs TMPRM4-after -30494720 token in audit", "-30494720" in audit_text)
    check("arithmetic vs TMPRM4-after token in audit", "9010442240-9040936960=-30494720" in audit_text)
    check("TMPRM4 deleted 347161698 baseline token in audit", "347161698" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin 1568522240 token in audit", "1568522240" in audit_text)
    check("arithmetic gate token in audit", "9010442240-7441920000=1568522240" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("mu du 354428109 token in audit", "354428109" in audit_text)
    check("mu du DISKGUARD2 336274761 token in audit", "336274761" in audit_text)
    check("mu du delta 18153348 token in audit", "18153348" in audit_text)
    check("GenFw size 335784 token in audit", "335784" in audit_text)
    check("UniXNU HEAD short 7b12379 token in audit", "7b12379" in audit_text)
    check("UniXNU HEAD full token in audit", "7b1237932be1c66c85b39ddb702e1473deb1cc3b" in audit_text)
    check("sweet HEAD short d3dd6fd token in audit", "d3dd6fd" in audit_text)
    check("sweet HEAD full token in audit", "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e" in audit_text)
    for name in FEED_NAMES:
        check(f"feed {name} name in audit", name in audit_text)
    check("8f10084c symlink readlink token in audit", "mu_basecore-8f10084c -> mu_basecore-89034cbb" in audit_text or "readlink=mu_basecore-89034cbb" in audit_text)
    for name in EXPECTED_IMGS:
        check(f"{name} name in audit", name in audit_text)
    check("Mu-a71-boot-r09rev.img ABSENT at snapshot token in audit", "Mu-a71-boot-r09rev.img ABSENT" in audit_text)
    # live (snapshot-tolerant for r09rev landing; DF/feeds printed)
    live = {p.name for p in (ROOT / "out").glob("*.img")}
    print(f"CENSUS live_img_count={len(live)} live={sorted(live)}")
    check("live img names == snapshot13 or snapshot13+r09rev", live == EXPECTED_IMGS or live == EXPECTED_IMGS | {"Mu-a71-boot-r09rev.img"}, f"live={sorted(live)}")
    print(f"R09REV_LIVE_PRESENT {(ROOT / 'out' / 'Mu-a71-boot-r09rev.img').exists()} (snapshot ABSENT; landing tolerated)")
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE} gate_live={'PASS' if free >= GATE else 'FAIL_BELOW_GATE'} (volatile, printed not asserted)")
    feed_names = sorted(os.listdir(FEEDS)) if FEEDS.is_dir() else None
    link = FEEDS / "mu_basecore-8f10084c"
    rl = os.readlink(link) if link.is_symlink() else None
    print(f"FEEDS_LIVE names={feed_names} readlink_8f={rl} (snapshot-only beyond mu/symlink)")
    check("UniXNU clone dir present live", UX.is_dir())
    check("sweet clone dir present live", SWEET.is_dir())
    check("mu_basecore-89034cbb present dir-not-link live", (FEEDS / "mu_basecore-89034cbb").is_dir() and not (FEEDS / "mu_basecore-89034cbb").is_symlink())
    check("mu_basecore-8f10084c symlink readlink live", link.is_symlink() and rl == "mu_basecore-89034cbb", f"rl={rl}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS6-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try:
            verify(seed_path.read_text(errors="replace"))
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
