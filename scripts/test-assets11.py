#!/usr/bin/env python3
"""ASSETS11 snapshot tokens: df deltas/gate vs ASSETS10/DISKGROWTH1/STATUS20,
img census 15 (13 orig+r09rev+boot12-fd12) stat 1564672, feeds 2+symlink,
mu du unchanged, HEAD c674b55f start token (snapshot 166e9b1, PUSH97 may land).

Stdlib only. No hashing, no walks/du (one du in logs owns mu size);
out/ listdir+stat only. Hard asserts = audit tokens (DF_FREE as found,
c674b55f token, 5b82dc20 boot12-fd12 sha token, deltas/gate, 1564672,
feed/img names). Live img/feeds structural checked; live DF/HEAD printed
(snapshot-only, volatile, not asserted).
--seed: flip df token in tmp audit copy under tmp/phase-assets11/ -> FAIL rc1.
"""
import argparse, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS11-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets11"
UX = Path("/home/signalss/a71/UniXNU")
FEEDS = UX / "out" / "feeds"
EXPECTED_IMGS = {
    "Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img",
    "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img",
    "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img",
    "Mu-a71-boot-seclog.img", "Mu-a71-boot.img", "Mu-a71-boot10.img",
    "Mu-a71-boot11.img", "Mu-a71-boot12-fd12.img", "Mu-a71-boot12.img",
    "Mu-a71-boot9.img", "a71-esp-rehearsal.img", "a71-winpe.img",
}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 8904695808"
DF_FLIPPED = "DF_FREE 8904695809"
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
    check("c674b55f HEAD start token in audit", "c674b55f" in audit_text)
    check("166e9b1 snapshot HEAD token in audit", "166e9b1" in audit_text)
    check("PUSH97 may land note token in audit", "PUSH97 may land" in audit_text)
    check("ASSETS10 baseline 8556138496 token in audit", "8556138496" in audit_text)
    check("delta vs ASSETS10 +348557312 token in audit", "+348557312" in audit_text)
    check("arithmetic vs ASSETS10 token in audit", "8904695808-8556138496=348557312" in audit_text)
    check("DISKGROWTH1 probe1 8914292736 token in audit", "8914292736" in audit_text)
    check("delta vs probe1 -9596928 token in audit", "-9596928" in audit_text)
    check("arithmetic vs probe1 token in audit", "8904695808-8914292736=-9596928" in audit_text)
    check("rebound arithmetic token in audit", "8914292736-8556138496=358154240" in audit_text)
    check("STATUS20 baseline 8908914688 token in audit", "8908914688" in audit_text)
    check("delta vs STATUS20 -4218880 token in audit", "-4218880" in audit_text)
    check("arithmetic vs STATUS20 token in audit", "8904695808-8908914688=-4218880" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin 1462775808 token in audit", "1462775808" in audit_text)
    check("arithmetic gate token in audit", "8904695808-7441920000=1462775808" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("end DF 8907722752 token in audit", "8907722752" in audit_text)
    check("end delta +3026944 token in audit", "+3026944" in audit_text)
    check("end arithmetic token in audit", "8907722752-8904695808=3026944" in audit_text)
    check("end gate margin 1465802752 token in audit", "1465802752" in audit_text)
    check("mu du 356787644 token in audit", "356787644" in audit_text)
    check("mu du delta0 arithmetic token in audit", "356787644-356787644=0" in audit_text)
    check("r09rev/boot12 size 1564672 token in audit", "1564672" in audit_text)
    check("boot12-fd12 sha token 5b82dc20 in audit", "5b82dc20" in audit_text)
    check("boot12-fd12 sha full token in audit", "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15" in audit_text)
    check("r09rev sha full carried token in audit", "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d" in audit_text)
    check("IMG_COUNT 15 token in audit", "IMG_COUNT 15" in audit_text)
    check("FEEDS_COUNT 2 token in audit", "FEEDS_COUNT 2" in audit_text)
    for name in FEED_NAMES:
        check(f"feed {name} name in audit", name in audit_text)
    check("8f10084c symlink readlink token in audit", "mu_basecore-8f10084c -> mu_basecore-89034cbb" in audit_text or "readlink=mu_basecore-89034cbb" in audit_text)
    for name in EXPECTED_IMGS:
        check(f"{name} name in audit", name in audit_text)
    check("Mu-a71-boot-r09rev.img PRESENT token in audit", "Mu-a71-boot-r09rev.img` PRESENT" in audit_text)
    check("Mu-a71-boot12.img PRESENT token in audit", "Mu-a71-boot12.img` PRESENT" in audit_text)
    check("Mu-a71-boot12-fd12.img PRESENT token in audit", "Mu-a71-boot12-fd12.img` PRESENT" in audit_text)
    check("TMPIMAGE8-AUDIT.md PRESENT token in audit", "TMPIMAGE8-AUDIT.md` PRESENT" in audit_text)
    check("TMPIMAGE8 HOLD reclaim 1366644356 token in audit", "1366644356" in audit_text)
    check("TMPIMAGE8 crossings tokens in audit", "2026-12-12T20:26:37+02:00" in audit_text and "2026-12-12T21:56:52+02:00" in audit_text)
    check("TMPIMAGE8 stale-0 token in audit", "STALE_CANDIDATE_COUNT 0" in audit_text and "stale-0" in audit_text)
    check("STATUS20-AUDIT.md PRESENT token in audit", "STATUS20-AUDIT.md` PRESENT" in audit_text)
    live_names = sorted(os.listdir(ROOT / "out"))
    live = {n for n in live_names if n.endswith(".img")}
    print(f"CENSUS live_img_count={len(live)} live={sorted(live)}")
    check("live img names == snapshot15", live == EXPECTED_IMGS, f"live={sorted(live)}")
    for n in ("Mu-a71-boot-r09rev.img", "Mu-a71-boot12.img", "Mu-a71-boot12-fd12.img"):
        p = ROOT / "out" / n
        sz = os.stat(p).st_size if os.path.lexists(p) else None
        print(f"IMG_STAT_LIVE {n} size={sz}")
        check(f"{n} live stat size 1564672", sz == 1564672, f"size={sz}")
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE} gate_live={'PASS' if free >= GATE else 'FAIL_BELOW_GATE'} (volatile, printed not asserted)")
    try:
        h = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, timeout=10).strip()
    except Exception as e:
        h = f"ERR {e!r}"
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH97 may land)")
    print(f"TMPIMAGE8_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE8-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS20_LIVE present={os.path.lexists(ROOT / 'STATUS20-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    feed_names = sorted(os.listdir(FEEDS)) if FEEDS.is_dir() else None
    link = FEEDS / "mu_basecore-8f10084c"
    rl = os.readlink(link) if link.is_symlink() else None
    print(f"FEEDS_LIVE names={feed_names} readlink_8f={rl}")
    check("feeds count 2 live", feed_names is not None and len(feed_names) == 2, f"names={feed_names}")
    check("mu_basecore-89034cbb present dir-not-link live", (FEEDS / "mu_basecore-89034cbb").is_dir() and not (FEEDS / "mu_basecore-89034cbb").is_symlink())
    check("mu_basecore-8f10084c symlink readlink live", link.is_symlink() and rl == "mu_basecore-89034cbb", f"rl={rl}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS11-AUDIT.md present", AUDIT.is_file())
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
