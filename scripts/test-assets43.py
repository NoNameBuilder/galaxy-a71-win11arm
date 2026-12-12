#!/usr/bin/env python3
"""ASSETS43 snapshot tokens: df deltas/gate vs ASSETS42/TMPIMAGE31, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 18c2c157 (parent 66d94f14, PUSH128 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets43/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS43-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets43"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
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
DF_TOKEN = "DF_FREE 9020731392"
DF_FLIPPED = "DF_FREE 9020731393"
CHECKS = 0
FAILS = []
def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok: FAILS.append(name)
    return ok
def verify(t):
    pairs = [
        (DF_TOKEN, "df token as found"),
        ("18c2c157", "18c2c157 HEAD token"), ("18c2c157e88fc3a32bead2d06fbc8dc8801627df", "18c2c157 full HEAD token"),
        ("66d94f14", "66d94f14 parent token"), ("66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd", "66d94f14 full parent token"),
        ("a74fa3aa", "a74fa3aa token"), ("a74fa3aac9b4ef19c61e4896070187029e179c22", "a74fa3aa full token"),
        ("99f10af5", "99f10af5 token"), ("99f10af58291a209d548079b0be723a8c8e86e9a", "99f10af5 full token"),
        ("3e1bd6fa", "3e1bd6fa token"), ("3e1bd6fa3311565dfdea996cb86f5771c17e11ce", "3e1bd6fa full token"),
        ("b8e4ece8", "b8e4ece8 token"), ("b8e4ece84c0993c56f4427569741788a10cbe5e0", "b8e4ece8 full token"),
        ("57fc992a", "57fc992a token"), ("57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9", "57fc992a full token"),
        ("7e0be3d9", "7e0be3d9 token"), ("7e0be3d9ba2eb95cd1dd5998d82441c3dded0982", "7e0be3d9 full token"),
        ("d588535f", "d588535f token"), ("d588535fab70649c2aecb8de506a7b6cf8a80d44", "d588535f full token"),
        ("PUSH128 may land", "PUSH128 may land note"), ("PUSH127 may land", "PUSH127 may land note"), ("PUSH126 may land", "PUSH126 may land note"),
        ("9031389184", "ASSETS42 start token"), ("9020731392-9031389184=-10657792", "arithmetic ASSETS42 start"), ("-10657792", "delta ASSETS42 start"), ("1589469184", "ASSETS42 start margin token"),
        ("9030287360", "ASSETS42 end token"), ("9020731392-9030287360=-9555968", "arithmetic ASSETS42 end"), ("-9555968", "delta ASSETS42 end"), ("1588367360", "ASSETS42 end margin token"),
        ("9031012352", "ASSETS41 start token"), ("9020731392-9031012352=-10280960", "arithmetic ASSETS41 start"), ("1589092352", "ASSETS41 start margin token"),
        ("9033625600", "ASSETS41 end token"), ("9020731392-9033625600=-12894208", "arithmetic ASSETS41 end"), ("1591705600", "ASSETS41 end margin token"),
        ("9040007168", "ASSETS40 start token"), ("9020731392-9040007168=-19275776", "arithmetic ASSETS40 start"), ("1598087168", "ASSETS40 start margin token"),
        ("9038876672", "ASSETS40 end token"), ("9020731392-9038876672=-18145280", "arithmetic ASSETS40 end"),
        ("9029259264", "TMPIMAGE31 probe token"), ("9020731392-9029259264=-8527872", "arithmetic TMPIMAGE31 probe"), ("1587339264", "TMPIMAGE31 margin token"),
        ("9035304960", "TMPIMAGE30 probe token"), ("9020731392-9035304960=-14573568", "arithmetic TMPIMAGE30 probe"), ("1593384960", "TMPIMAGE30 margin token"),
        ("9041657856", "TMPIMAGE29 probe token"), ("9020731392-9041657856=-20926464", "arithmetic TMPIMAGE29 probe"),
        ("9029619712", "STATUS43 live token"), ("9020731392-9029619712=-8888320", "arithmetic STATUS43 live"), ("1587699712", "STATUS43 margin token"),
        ("9029537792", "STATUS43 end token"), ("9020731392-9029537792=-8806400", "arithmetic STATUS43 end"), ("1587617792", "STATUS43 end margin token"),
        ("9041825792", "STATUS42 live token"), ("9020731392-9041825792=-21094400", "arithmetic STATUS42 live"), ("1599905792", "STATUS42 margin token"),
        ("9059377152", "STATUS41 live token"), ("9020731392-9059377152=-38645760", "arithmetic STATUS41 live"), ("1617457152", "STATUS41 margin token"),
        ("9044590592", "ASSETS39 start token"), ("9020731392-9044590592=-23859200", "arithmetic ASSETS39 start"), ("1602670592", "ASSETS39 start margin token"),
        ("9044385792", "ASSETS39 end token"), ("9020731392-9044385792=-23654400", "arithmetic ASSETS39 end"),
        ("9055846400", "ASSETS38 start token"), ("9020731392-9055846400=-35115008", "arithmetic ASSETS38 start"), ("1613926400", "ASSETS38 margin token"),
        ("7441920000", "gate token"), ("1578811392", "gate margin token"), ("9020731392-7441920000=1578811392", "arithmetic gate"), ("PASS", "gate PASS"),
        ("9020936192", "end DF token"), ("204800", "end delta token"), ("9020936192-9020731392=204800", "end arithmetic"),
        ("1579016192", "end gate margin token"), ("9020936192-7441920000=1579016192", "end arithmetic gate"),
        ("9020936192-9031389184=-10452992", "end vs ASSETS42 start arithmetic"), ("9020936192-9030287360=-9351168", "end vs ASSETS42 end arithmetic"), ("9020936192-9031012352=-10076160", "end vs ASSETS41 start arithmetic"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE32-AUDIT.md` ABSENT at start", "TMPIMAGE32 ABSENT at start"), ("TMPIMAGE32-AUDIT.md` ABSENT at end", "TMPIMAGE32 ABSENT at end"),
        ("TMPIMAGE31-AUDIT.md` PRESENT", "TMPIMAGE31 PRESENT"),
        ("TMPIMAGE30-AUDIT.md` PRESENT", "TMPIMAGE30 PRESENT"),
        ("TMPIMAGE29-AUDIT.md` PRESENT", "TMPIMAGE29 PRESENT"),
        ("STATUS44-AUDIT.md` ABSENT at start", "STATUS44 ABSENT at start"), ("STATUS44-AUDIT.md` ABSENT at end", "STATUS44 ABSENT at end"),
        ("STATUS43-AUDIT.md` PRESENT", "STATUS43 PRESENT"),
        ("STATUS42-AUDIT.md` PRESENT", "STATUS42 PRESENT"),
        ("STATUS41-AUDIT.md` PRESENT", "STATUS41 PRESENT"),
        ("ASSETS42-AUDIT.md` PRESENT", "ASSETS42 PRESENT"),
        ("ASSETS41-AUDIT.md` PRESENT", "ASSETS41 PRESENT"),
        ("ASSETS40-AUDIT.md` PRESENT", "ASSETS40 PRESENT"),
        ("ASSETS39-AUDIT.md` PRESENT", "ASSETS39 PRESENT"),
        ("PUSH128-AUDIT.md` ABSENT at start", "PUSH128 ABSENT at start"), ("PUSH128-AUDIT.md` ABSENT at end", "PUSH128 ABSENT at end"),
        ("PUSH127-AUDIT.md` PRESENT", "PUSH127 PRESENT"),
        ("PUSH126-AUDIT.md` PRESENT", "PUSH126 PRESENT"),
        ("PUSH125-AUDIT.md` PRESENT", "PUSH125 PRESENT"),
        ("PUSH124-AUDIT.md` PRESENT", "PUSH124 PRESENT"), ("PUSH123-AUDIT.md` PRESENT", "PUSH123 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("17.396", "hours fd10 tmp29"), ("18.900", "hours drivers2 tmp29"), ("17.400", "hours pack10 tmp29"),
        ("17.382", "hours fd10 assets40"), ("18.886", "hours drivers2 assets40"), ("17.386", "hours pack10 assets40"),
        ("17.357", "hours fd10 tmp30"), ("18.861", "hours drivers2 tmp30"), ("17.361", "hours pack10 tmp30"),
        ("17.331", "hours fd10 assets41"), ("18.835", "hours drivers2 assets41"), ("17.335", "hours pack10 assets41"),
        ("17.309", "hours fd10 tmp31"), ("18.813", "hours drivers2 tmp31"), ("17.313", "hours pack10 tmp31"),
        ("17.291", "hours fd10 assets42"), ("18.795", "hours drivers2 assets42"), ("17.295", "hours pack10 assets42"),
        ("17.262", "hours fd10 now"), ("18.767", "hours drivers2 now"), ("17.266", "hours pack10 now"),
        ("STALE_CANDIDATE_COUNT 0", "stale-0 token"), ("stale-0", "stale-0 word"),
        ("depth1_file_sum=16173", "fd10 depth1 token"), ("depth1_file_sum=0", "depth1 zero token"),
    ]
    for tok, name in pairs:
        check(f"{name} in audit", tok in t, f"missing {tok!r}")
    for name in FEED_NAMES: check(f"feed {name} in audit", name in t)
    for name in EXPECTED_IMGS: check(f"{name} in audit", name in t)
    for d in RECLAIM: check(f"tmp/{d} PRESENT in audit", f"tmp/{d}` PRESENT" in t)
    live = {n for n in os.listdir(ROOT / "out") if n.endswith(".img")}
    print(f"CENSUS live_img_count={len(live)} live={sorted(live)}")
    check("live img names == snapshot15", live == EXPECTED_IMGS, f"live={sorted(live)}")
    for n in ("Mu-a71-boot-r09rev.img", "Mu-a71-boot12.img", "Mu-a71-boot12-fd12.img"):
        p = ROOT / "out" / n; sz = os.stat(p).st_size if os.path.lexists(p) else None
        print(f"IMG_STAT_LIVE {n} size={sz}"); check(f"{n} live stat 1564672", sz == 1564672, f"size={sz}")
    st = os.statvfs(ROOT); free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE} gate_live={'PASS' if free >= GATE else 'FAIL_BELOW_GATE'} (volatile, printed not asserted)")
    try: h = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, timeout=10).strip()
    except Exception as e: h = f"ERR {e!r}"
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH128 may land)")
    print(f"TMPIMAGE32_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE32-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE31_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE31-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE30_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE30-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS44_LIVE present={os.path.lexists(ROOT / 'STATUS44-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS43_LIVE present={os.path.lexists(ROOT / 'STATUS43-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS42_LIVE present={os.path.lexists(ROOT / 'STATUS42-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH128_LIVE present={os.path.lexists(ROOT / 'PUSH128-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH127_LIVE present={os.path.lexists(ROOT / 'PUSH127-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH126_LIVE present={os.path.lexists(ROOT / 'PUSH126-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    feed_names = sorted(os.listdir(FEEDS)) if FEEDS.is_dir() else None
    link = FEEDS / "mu_basecore-8f10084c"; rl = os.readlink(link) if link.is_symlink() else None
    print(f"FEEDS_LIVE names={feed_names} readlink_8f={rl}")
    check("feeds count 2 live", feed_names is not None and len(feed_names) == 2, f"names={feed_names}")
    check("mu_basecore-89034cbb dir-not-link live", (FEEDS / "mu_basecore-89034cbb").is_dir() and not (FEEDS / "mu_basecore-89034cbb").is_symlink())
    check("8f10084c symlink readlink live", link.is_symlink() and rl == "mu_basecore-89034cbb", f"rl={rl}")
    for d in RECLAIM:
        p = ROOT / "tmp" / d; entries = sorted(os.listdir(p)) if p.is_dir() else []; depth1 = 0
        for e in entries:
            try: s = os.stat(p / e)
            except OSError: continue
            if statmod.S_ISREG(s.st_mode): depth1 += s.st_size
        print(f"RECLAIM_LIVE {d} present={os.path.lexists(p)} isdir={p.is_dir()} entries_depth1={len(entries)} depth1_file_sum={depth1}")
        check(f"tmp/{d} present isdir live", os.path.lexists(p) and p.is_dir())
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("ASSETS43-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True); seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try: verify(seed_path.read_text(errors="replace"))
        finally:
            seed_path.unlink(missing_ok=True)
            try: SCRATCH.rmdir()
            except OSError: pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(audit_text); print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1
if __name__ == "__main__": sys.exit(main())
