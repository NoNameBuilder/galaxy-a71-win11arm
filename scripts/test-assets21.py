#!/usr/bin/env python3
"""ASSETS21 snapshot tokens: df deltas/gate vs ASSETS20/STATUS28, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 9fec300 start (parent cfaed56c, PUSH106) ->
049529e end (PUSH107 landed between snapshots).

Stdlib only. No hashing, no walks/du (one du in logs owns mu size);
out/ listdir+stat only. Hard asserts = audit tokens (DF_FREE as found,
9fec3005 token + full 9fec3005707ef52f2b2e74ff91ef5d7262f15b67 +
049529e end token + full 049529e9523938a8b7847abbaa2f2c5e4d8ab500 +
cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 grandparent,
5b82dc20 boot12-fd12 sha token, deltas/gate, 1564672, feed/img names,
reclaim present). Live img/feeds/reclaim structural checked; live DF/HEAD
printed (snapshot-only, volatile, not asserted).
--seed: flip df token in tmp audit copy under tmp/phase-assets21/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS21-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets21"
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
DF_TOKEN = "DF_FREE 8843517952"
DF_FLIPPED = "DF_FREE 8843517953"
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
    check("9fec3005 HEAD token in audit", "9fec3005" in audit_text)
    check("9fec300 full HEAD token in audit", "9fec3005707ef52f2b2e74ff91ef5d7262f15b67" in audit_text)
    check("049529e end HEAD token in audit", "049529e" in audit_text)
    check("049529e full end HEAD token in audit", "049529e9523938a8b7847abbaa2f2c5e4d8ab500" in audit_text)
    check("cfaed56 grandparent token in audit", "cfaed56c3095fb202d6ed5aeda1cf3788b495ca4" in audit_text)
    check("PUSH107 may land note token in audit", "PUSH107 may land" in audit_text)
    check("PUSH108 may land note token in audit", "PUSH108 may land" in audit_text)
    check("PUSH106 9fec3005 start token in audit", "PUSH106 `9fec3005`" in audit_text)
    check("ASSETS20 start 8848261120 token in audit", "8848261120" in audit_text)
    check("delta vs ASSETS20 start -4743168 token in audit", "-4743168" in audit_text)
    check("arithmetic vs ASSETS20 start token in audit", "8843517952-8848261120=-4743168" in audit_text)
    check("ASSETS20 end 8847491072 token in audit", "8847491072" in audit_text)
    check("delta vs ASSETS20 end -3973120 token in audit", "-3973120" in audit_text)
    check("arithmetic vs ASSETS20 end token in audit", "8843517952-8847491072=-3973120" in audit_text)
    check("ASSETS19 start 8854929408 token in audit", "8854929408" in audit_text)
    check("arithmetic vs ASSETS19 start token in audit", "8843517952-8854929408=-11411456" in audit_text)
    check("ASSETS19 end 8856010752 token in audit", "8856010752" in audit_text)
    check("arithmetic vs ASSETS19 end token in audit", "8843517952-8856010752=-12492800" in audit_text)
    check("STATUS28 8831356928 token in audit", "8831356928" in audit_text)
    check("delta vs STATUS28 +12161024 token in audit", "+12161024" in audit_text)
    check("arithmetic vs STATUS28 token in audit", "8843517952-8831356928=12161024" in audit_text)
    check("STATUS27 8863768576 token in audit", "8863768576" in audit_text)
    check("arithmetic vs STATUS27 token in audit", "8843517952-8863768576=-20250624" in audit_text)
    check("STATUS26 8769126400 token in audit", "8769126400" in audit_text)
    check("arithmetic vs STATUS26 token in audit", "8843517952-8769126400=74391552" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin 1401597952 token in audit", "1401597952" in audit_text)
    check("arithmetic gate token in audit", "8843517952-7441920000=1401597952" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("end DF 8843284480 token in audit", "8843284480" in audit_text)
    check("end delta -233472 token in audit", "-233472" in audit_text)
    check("end arithmetic token in audit", "8843284480-8843517952=-233472" in audit_text)
    check("end gate margin 1401364480 token in audit", "1401364480" in audit_text)
    check("end arithmetic gate token in audit", "8843284480-7441920000=1401364480" in audit_text)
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
    check("TMPIMAGE11-AUDIT.md PRESENT token in audit", "TMPIMAGE11-AUDIT.md` PRESENT" in audit_text)
    check("TMPIMAGE11 HOLD reclaim 1366644356 token in audit", "1366644356" in audit_text)
    check("TMPIMAGE11 crossings tokens in audit", "2026-12-12T20:26:37+02:00" in audit_text and "2026-12-12T21:56:52+02:00" in audit_text and "2026-12-12T20:26:51+02:00" in audit_text)
    check("TMPIMAGE11 hours tokens in audit", "18.047" in audit_text and "19.551" in audit_text and "18.051" in audit_text)
    check("TMPIMAGE11 stale-0 token in audit", "STALE_CANDIDATE_COUNT 0" in audit_text and "stale-0" in audit_text)
    check("STATUS28-AUDIT.md PRESENT token in audit", "STATUS28-AUDIT.md` PRESENT" in audit_text)
    check("STATUS28 8831356928 margin token in audit", "1389436928" in audit_text)
    check("STATUS27-AUDIT.md PRESENT token in audit", "STATUS27-AUDIT.md` PRESENT" in audit_text)
    check("STATUS26-AUDIT.md PRESENT token in audit", "STATUS26-AUDIT.md` PRESENT" in audit_text)
    check("ASSETS20-AUDIT.md PRESENT token in audit", "ASSETS20-AUDIT.md` PRESENT" in audit_text)
    check("ASSETS19-AUDIT.md PRESENT token in audit", "ASSETS19-AUDIT.md` PRESENT" in audit_text)
    check("ASSETS18-AUDIT.md PRESENT token in audit", "ASSETS18-AUDIT.md` PRESENT" in audit_text)
    check("TMPIMAGE10-AUDIT.md PRESENT token in audit", "TMPIMAGE10-AUDIT.md` PRESENT" in audit_text)
    check("PUSH107-AUDIT.md ABSENT token in audit", "PUSH107-AUDIT.md` ABSENT" in audit_text)
    check("PUSH106-AUDIT.md PRESENT token in audit", "PUSH106-AUDIT.md` PRESENT" in audit_text)
    check("PUSH105-AUDIT.md PRESENT token in audit", "PUSH105-AUDIT.md` PRESENT" in audit_text)
    check("PUSH104-AUDIT.md PRESENT token in audit", "PUSH104-AUDIT.md` PRESENT" in audit_text)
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH108 may land)")
    print(f"TMPIMAGE11_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE11-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS28_LIVE present={os.path.lexists(ROOT / 'STATUS28-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS27_LIVE present={os.path.lexists(ROOT / 'STATUS27-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS21-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try:
            verify(seed_path.read_text(errors="replace"))
        finally:
            # ponytail: seed copy self-cleans; snapshot.py also under scratch removed at lane cleanup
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
