#!/usr/bin/env python3
"""ASSETS7 snapshot tokens: df delta/gate, feeds (mu+symlink), img census
14+r09rev, boot12-fd12 absent start+end, fd12build scratch size token, HEADs.

Stdlib only. No hashing, no du/walks (one du per dir in logs owns sizes:
mu du + fd12build du). Hard asserts = audit tokens (DF_FREE as found,
1564672 r09rev size token, gate, dus, HEADs, feed/img names). Live
feeds/img/DF printed; img live accepted as snapshot-14 or +boot12-fd12
(FD12BUILD may land mid/post-lane); symlink+mu structural, DF/fd12 volatile.
--seed: flip df token in tmp audit copy under tmp/phase-assets7/ -> FAIL rc1.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS7-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets7"
UX = Path("/home/signalss/a71/UniXNU")
SWEET = Path("/home/signalss/a71/UniXNU-sweet")
FEEDS = UX / "out" / "feeds"
EXPECTED_IMGS = {
    "Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img",
    "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img",
    "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img",
    "Mu-a71-boot-seclog.img", "Mu-a71-boot.img", "Mu-a71-boot10.img",
    "Mu-a71-boot11.img", "Mu-a71-boot12.img", "Mu-a71-boot9.img",
    "a71-esp-rehearsal.img", "a71-winpe.img",
}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 7927463936"
DF_FLIPPED = "DF_FREE 7927463937"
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
    check("ASSETS6 baseline 9010442240 token in audit", "9010442240" in audit_text)
    check("delta vs ASSETS6 -1082978304 token in audit", "-1082978304" in audit_text)
    check("arithmetic vs ASSETS6 token in audit", "7927463936-9010442240=-1082978304" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin 485543936 token in audit", "485543936" in audit_text)
    check("arithmetic gate token in audit", "7927463936-7441920000=485543936" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("end DF 7958781952 token in audit", "7958781952" in audit_text)
    check("end delta 31318016 token in audit", "31318016" in audit_text)
    check("mu du 356787644 token in audit", "356787644" in audit_text)
    check("mu du ASSETS6 354428109 token in audit", "354428109" in audit_text)
    check("mu du delta vs ASSETS6 2359535 token in audit", "2359535" in audit_text)
    check("mu du DISKGUARD2 336274761 token in audit", "336274761" in audit_text)
    check("mu du delta vs DISKGUARD2 20512883 token in audit", "20512883" in audit_text)
    check("GenFw size 335784 token in audit", "335784" in audit_text)
    check("r09rev 1564672 token in audit", "1564672" in audit_text)
    check("r09rev sha full token in audit", "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d" in audit_text)
    check("UniXNU HEAD short 7b12379 token in audit", "7b12379" in audit_text)
    check("UniXNU HEAD full token in audit", "7b1237932be1c66c85b39ddb702e1473deb1cc3b" in audit_text)
    check("sweet HEAD short d3dd6fd token in audit", "d3dd6fd" in audit_text)
    check("sweet HEAD full token in audit", "d3dd6fdf9e889f08b2564d92f7fef5b5c913263e" in audit_text)
    for name in FEED_NAMES:
        check(f"feed {name} name in audit", name in audit_text)
    check("8f10084c symlink readlink token in audit", "mu_basecore-8f10084c -> mu_basecore-89034cbb" in audit_text or "readlink=mu_basecore-89034cbb" in audit_text)
    for name in EXPECTED_IMGS:
        check(f"{name} name in audit", name in audit_text)
    check("Mu-a71-boot-r09rev.img PRESENT token in audit", "Mu-a71-boot-r09rev.img` PRESENT" in audit_text)
    check("boot12-fd12-absent token in audit", "boot12-fd12-absent" in audit_text)
    check("Mu-a71-boot12-fd12.img ABSENT token in audit", "Mu-a71-boot12-fd12.img` ABSENT" in audit_text)
    check("tmp/phase-fd12build token in audit", "tmp/phase-fd12build" in audit_text)
    check("fd12build du 934130335 token in audit", "934130335" in audit_text)
    check("FD12BUILD-AUDIT.md ABSENT token in audit", "FD12BUILD-AUDIT.md` ABSENT" in audit_text)
    # live (snapshot-tolerant for boot12-fd12 landing; DF/feeds/fd12 printed)
    live_names = sorted(os.listdir(ROOT / "out"))
    live = {n for n in live_names if n.endswith(".img")}
    print(f"CENSUS live_img_count={len(live)} live={sorted(live)}")
    check("live img names == snapshot14 or snapshot14+boot12-fd12", live == EXPECTED_IMGS or live == EXPECTED_IMGS | {"Mu-a71-boot12-fd12.img"}, f"live={sorted(live)}")
    print(f"R09REV_LIVE_PRESENT {os.path.lexists(ROOT / 'out' / 'Mu-a71-boot-r09rev.img')} (snapshot PRESENT)")
    print(f"BOOT12FD12_LIVE_PRESENT {os.path.lexists(ROOT / 'out' / 'Mu-a71-boot12-fd12.img')} (snapshot absent, landing tolerated)")
    print(f"FD12BUILD_LIVE_PRESENT {os.path.lexists(ROOT / 'tmp' / 'phase-fd12build')} (snapshot PRESENT size-token only, no walk)")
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
    check("ASSETS7-AUDIT.md present", AUDIT.is_file())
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
