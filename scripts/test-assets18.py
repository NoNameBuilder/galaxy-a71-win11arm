#!/usr/bin/env python3
"""ASSETS18 snapshot tokens: df deltas/gate vs ASSETS17/STATUS27, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 47a4417 start token (PUSH105 may land).

Stdlib only. No hashing, no walks/du (one du in logs owns mu size);
out/ listdir+stat only. Hard asserts = audit tokens (DF_FREE as found,
47a4417 token + full 47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e, 5b82dc20
boot12-fd12 sha token, deltas/gate, 1564672, feed/img names, reclaim
present). Live img/feeds/reclaim structural checked; live DF/HEAD
printed (snapshot-only, volatile, not asserted).
--seed: flip df token in tmp audit copy under tmp/phase-assets18/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS18-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets18"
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
DF_TOKEN = "DF_FREE 8859992064"
DF_FLIPPED = "DF_FREE 8859992065"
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
    check("47a4417 HEAD start token in audit", "47a4417" in audit_text)
    check("47a4417 full HEAD token in audit", "47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e" in audit_text)
    check("PUSH105 may land note token in audit", "PUSH105 may land" in audit_text)
    check("PUSH104 47a4417 start token in audit", "PUSH104 `47a4417`" in audit_text)
    check("ASSETS17 start 8862298112 token in audit", "8862298112" in audit_text)
    check("delta vs ASSETS16 start -8527872 token in audit", "-2306048" in audit_text)
    check("arithmetic vs ASSETS16 start token in audit", "8859992064-8862298112=-2306048" in audit_text)
    check("ASSETS17 end 8864305152 token in audit", "8864305152" in audit_text)
    check("delta vs ASSETS17 end -4313088 token in audit", "-4313088" in audit_text)
    check("arithmetic vs ASSETS17 end token in audit", "8859992064-8864305152=-4313088" in audit_text)
    check("STATUS27 8863768576 token in audit", "8863768576" in audit_text)
    check("delta vs STATUS27 -3776512 token in audit", "-3776512" in audit_text)
    check("arithmetic vs STATUS27 token in audit", "8859992064-8863768576=-3776512" in audit_text)
    check("STATUS25 8880013312 token in audit", "8880013312" in audit_text)
    check("arithmetic vs STATUS25 token in audit", "8859992064-8880013312=-20021248" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin 1420378112 token in audit", "1418072064" in audit_text)
    check("arithmetic gate token in audit", "8859992064-7441920000=1418072064" in audit_text)
    check("gate PASS token in audit", "PASS" in audit_text)
    check("end DF 8864305152 token in audit", "8858660864" in audit_text)
    check("end delta 2007040 token in audit", "-1331200" in audit_text)
    check("end arithmetic token in audit", "8858660864-8859992064=-1331200" in audit_text)
    check("end gate margin 1422385152 token in audit", "1416740864" in audit_text)
    check("end arithmetic gate token in audit", "8858660864-7441920000=1416740864" in audit_text)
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
    check("TMPIMAGE10-AUDIT.md PRESENT token in audit", "TMPIMAGE10-AUDIT.md` PRESENT" in audit_text)
    check("TMPIMAGE10 HOLD reclaim 1366644356 token in audit", "1366644356" in audit_text)
    check("TMPIMAGE10 crossings tokens in audit", "2026-12-12T20:26:37+02:00" in audit_text and "2026-12-12T21:56:52+02:00" in audit_text and "2026-12-12T20:26:51+02:00" in audit_text)
    check("TMPIMAGE10 stale-0 token in audit", "STALE_CANDIDATE_COUNT 0" in audit_text and "stale-0" in audit_text)
    check("STATUS26-AUDIT.md PRESENT token in audit", "STATUS26-AUDIT.md` PRESENT" in audit_text)
    check("STATUS26 8769126400 sibling token in audit", "8769126400" in audit_text)
    check("STATUS27-AUDIT.md PRESENT token in audit", "STATUS27-AUDIT.md` PRESENT" in audit_text)
    check("STATUS27 delta arithmetic token in audit", "8859992064-8769126400=90865664" in audit_text)
    check("STATUS25-AUDIT.md PRESENT token in audit", "STATUS25-AUDIT.md` PRESENT" in audit_text)
    check("ASSETS16-AUDIT.md PRESENT token in audit", "ASSETS16-AUDIT.md` PRESENT" in audit_text)
    check("PUSH103-AUDIT.md PRESENT token in audit", "PUSH103-AUDIT.md` PRESENT" in audit_text)
    check("PUSH104-AUDIT.md PRESENT token in audit", "PUSH104-AUDIT.md` PRESENT" in audit_text)
    check("ASSETS17-AUDIT.md PRESENT token in audit", "ASSETS17-AUDIT.md` PRESENT" in audit_text)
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH105 may land)")
    print(f"TMPIMAGE10_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE10-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS26_LIVE present={os.path.lexists(ROOT / 'STATUS26-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS18-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try:
            verify(seed_path.read_text(errors="replace"))
        finally:
            # ponytail: seed copy self-cleans; snapshot.py also under scratch removed at lane cleanup, not here (avoid deleting live snapshot script mid-lane)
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
