#!/usr/bin/env python3
"""ASSETS14 snapshot tokens: df deltas/gate vs ASSETS13/STATUS23, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD c33cb63 start token (PUSH102 may land).

Stdlib only. No hashing, no walks/du (one du in logs owns mu size);
out/ listdir+stat only. Hard asserts = audit tokens (DF_FREE as found,
c33cb63 token + full c33cb634b9b46a817c299c46d4bbd1c5ae936d6d, 5b82dc20
boot12-fd12 sha token, deltas/gate, 1564672, feed/img names, reclaim
present). Live img/feeds/reclaim structural checked; live DF/HEAD
printed (snapshot-only, volatile, not asserted).
--seed: flip df token in tmp audit copy under tmp/phase-assets14/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS14-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets14"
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
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 8882987008"
DF_FLIPPED = "DF_FREE 8882987009"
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
    check("c33cb63 HEAD start token in audit", "c33cb63" in audit_text)
    check("c33cb63 full HEAD token in audit", "c33cb634b9b46a817c299c46d4bbd1c5ae936d6d" in audit_text)
    check("PUSH102 may land note token in audit", "PUSH102 may land" in audit_text)
    check("PUSH101 c33cb63 start token in audit", "PUSH101 `c33cb63`" in audit_text)
    check("ASSETS13 start 8891854848 token in audit", "8891854848" in audit_text)
    check("delta vs ASSETS13 start -8867840 token in audit", "-8867840" in audit_text)
    check("arithmetic vs ASSETS13 start token in audit", "8882987008-8891854848=-8867840" in audit_text)
    check("ASSETS13 end/rebound 8895447040 token in audit", "8895447040" in audit_text)
    check("delta vs ASSETS13 rebound -12460032 token in audit", "-12460032" in audit_text)
    check("arithmetic vs ASSETS13 rebound token in audit", "8882987008-8895447040=-12460032" in audit_text)
    check("STATUS23 8894537728 token in audit", "8894537728" in audit_text)
    check("delta vs STATUS23 -11550720 token in audit", "-11550720" in audit_text)
    check("arithmetic vs STATUS23 token in audit", "8882987008-8894537728=-11550720" in audit_text)
    check("ASSETS12 start 8535220224 token in audit", "8535220224" in audit_text)
    check("arithmetic vs ASSETS12 start token in audit", "8882987008-8535220224=347766784" in audit_text)
    check("arithmetic vs ASSETS12 dip token in audit", "8882987008-8531476480=351510528" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin 1441067008 token in audit", "1441067008" in audit_text)
    check("arithmetic gate token in audit", "8882987008-7441920000=1441067008" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("end DF 8883576832 token in audit", "8883576832" in audit_text)
    check("end delta 589824 token in audit", "589824" in audit_text)
    check("end arithmetic token in audit", "8883576832-8882987008=589824" in audit_text)
    check("end gate margin 1441656832 token in audit", "1441656832" in audit_text)
    check("end arithmetic gate token in audit", "8883576832-7441920000=1441656832" in audit_text)
    check("end vs ASSETS13 rebound arithmetic token in audit", "8883576832-8895447040=-11870208" in audit_text)
    check("end vs STATUS23 arithmetic token in audit", "8883576832-8894537728=-10960896" in audit_text)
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
    check("TMPIMAGE9-AUDIT.md PRESENT token in audit", "TMPIMAGE9-AUDIT.md` PRESENT" in audit_text)
    check("TMPIMAGE9 HOLD reclaim 1366644356 token in audit", "1366644356" in audit_text)
    check("TMPIMAGE9 crossings tokens in audit", "2026-12-12T20:26:37+02:00" in audit_text and "2026-12-12T21:56:52+02:00" in audit_text and "2026-12-12T20:26:51+02:00" in audit_text)
    check("TMPIMAGE9 stale-0 token in audit", "STALE_CANDIDATE_COUNT 0" in audit_text and "stale-0" in audit_text)
    check("STATUS23-AUDIT.md PRESENT token in audit", "STATUS23-AUDIT.md` PRESENT" in audit_text)
    check("ASSETS13-AUDIT.md PRESENT token in audit", "ASSETS13-AUDIT.md` PRESENT" in audit_text)
    for d in RECLAIM:
        check(f"tmp/{d} PRESENT token in audit", f"tmp/{d}` PRESENT" in audit_text)
    check("reclaim fd10 depth1 sum token in audit", "depth1_file_sum=16173" in audit_text)
    check("reclaim depth1 zero token in audit", "depth1_file_sum=0" in audit_text)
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH102 may land)")
    print(f"TMPIMAGE9_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE9-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS23_LIVE present={os.path.lexists(ROOT / 'STATUS23-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    feed_names = sorted(os.listdir(FEEDS)) if FEEDS.is_dir() else None
    link = FEEDS / "mu_basecore-8f10084c"
    rl = os.readlink(link) if link.is_symlink() else None
    print(f"FEEDS_LIVE names={feed_names} readlink_8f={rl}")
    check("feeds count 2 live", feed_names is not None and len(feed_names) == 2, f"names={feed_names}")
    check("mu_basecore-89034cbb present dir-not-link live", (FEEDS / "mu_basecore-89034cbb").is_dir() and not (FEEDS / "mu_basecore-89034cbb").is_symlink())
    check("mu_basecore-8f10084c symlink readlink live", link.is_symlink() and rl == "mu_basecore-89034cbb", f"rl={rl}")
    for d in RECLAIM:
        p = ROOT / "tmp" / d
        entries = sorted(os.listdir(p)) if p.is_dir() else []
        depth1 = 0
        for e in entries:
            try:
                s = os.stat(p / e)
            except OSError:
                continue
            if statmod.S_ISREG(s.st_mode):
                depth1 += s.st_size
        print(f"RECLAIM_LIVE {d} present={os.path.lexists(p)} isdir={p.is_dir()} entries_depth1={len(entries)} depth1_file_sum={depth1}")
        check(f"tmp/{d} present isdir live", os.path.lexists(p) and p.is_dir())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS14-AUDIT.md present", AUDIT.is_file())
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
