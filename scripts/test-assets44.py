#!/usr/bin/env python3
"""ASSETS44 snapshot tokens: df deltas/gate vs ASSETS43/TMPIMAGE33, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD ff56483 (parent 18c2c157, PUSH129 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets44/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS44-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets44"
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
DF_TOKEN = "DF_FREE 9015201792"
DF_FLIPPED = "DF_FREE 9015201793"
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
        ("ff56483", "ff56483 HEAD token"), ("ff56483d7290681bc24d6e169fa31a1ce10124b4", "ff56483 full HEAD token"),
        ("18c2c157", "18c2c157 parent token"), ("18c2c157e88fc3a32bead2d06fbc8dc8801627df", "18c2c157 full parent token"),
        ("66d94f14", "66d94f14 token"), ("66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd", "66d94f14 full token"),
        ("a74fa3aa", "a74fa3aa token"), ("a74fa3aac9b4ef19c61e4896070187029e179c22", "a74fa3aa full token"),
        ("99f10af5", "99f10af5 token"), ("99f10af58291a209d548079b0be723a8c8e86e9a", "99f10af5 full token"),
        ("PUSH129 may land", "PUSH129 may land note"), ("PUSH128 may land", "PUSH128 may land note"), ("PUSH127 may land", "PUSH127 may land note"),
        ("9020731392", "ASSETS43 start token"), ("9015201792-9020731392=-5529600", "arithmetic ASSETS43 start"), ("-5529600", "delta ASSETS43 start"), ("1578811392", "ASSETS43 start margin token"),
        ("9020936192", "ASSETS43 end token"), ("9015201792-9020936192=-5734400", "arithmetic ASSETS43 end"), ("-5734400", "delta ASSETS43 end"), ("1579016192", "ASSETS43 end margin token"),
        ("9017929728", "TMPIMAGE33 probe token"), ("9015201792-9017929728=-2727936", "arithmetic TMPIMAGE33 probe"), ("1576009728", "TMPIMAGE33 margin token"),
        ("9020645376", "TMPIMAGE32 probe token"), ("9015201792-9020645376=-5443584", "arithmetic TMPIMAGE32 probe"), ("1578725376", "TMPIMAGE32 margin token"),
        ("9029259264", "TMPIMAGE31 probe token"), ("9015201792-9029259264=-14057472", "arithmetic TMPIMAGE31 probe"), ("1587339264", "TMPIMAGE31 margin token"),
        ("9035304960", "TMPIMAGE30 probe token"), ("9015201792-9035304960=-20103168", "arithmetic TMPIMAGE30 probe"), ("1593384960", "TMPIMAGE30 margin token"),
        ("9041657856", "TMPIMAGE29 probe token"), ("9015201792-9041657856=-26456064", "arithmetic TMPIMAGE29 probe"),
        ("9022808064", "STATUS44 live token"), ("9015201792-9022808064=-7606272", "arithmetic STATUS44 live"), ("1580888064", "STATUS44 margin token"),
        ("9022689280", "STATUS44 end token"), ("9015201792-9022689280=-7487488", "arithmetic STATUS44 end"), ("1580769280", "STATUS44 end margin token"),
        ("9029619712", "STATUS43 live token"), ("9015201792-9029619712=-14417920", "arithmetic STATUS43 live"), ("1587699712", "STATUS43 margin token"),
        ("9029537792", "STATUS43 end token"), ("9015201792-9029537792=-14336000", "arithmetic STATUS43 end"), ("1587617792", "STATUS43 end margin token"),
        ("9041825792", "STATUS42 live token"), ("9015201792-9041825792=-26624000", "arithmetic STATUS42 live"), ("1599905792", "STATUS42 margin token"),
        ("9059377152", "STATUS41 live token"), ("9015201792-9059377152=-44175360", "arithmetic STATUS41 live"), ("1617457152", "STATUS41 margin token"),
        ("9031389184", "ASSETS42 start token"), ("9015201792-9031389184=-16187392", "arithmetic ASSETS42 start"), ("1589469184", "ASSETS42 start margin token"),
        ("9030287360", "ASSETS42 end token"), ("9015201792-9030287360=-15085568", "arithmetic ASSETS42 end"),
        ("9031012352", "ASSETS41 start token"), ("9015201792-9031012352=-15810560", "arithmetic ASSETS41 start"),
        ("9033625600", "ASSETS41 end token"), ("9015201792-9033625600=-18423808", "arithmetic ASSETS41 end"),
        ("9040007168", "ASSETS40 start token"), ("9015201792-9040007168=-24805376", "arithmetic ASSETS40 start"),
        ("9038876672", "ASSETS40 end token"), ("9015201792-9038876672=-23674880", "arithmetic ASSETS40 end"),
        ("9044590592", "ASSETS39 start token"), ("9015201792-9044590592=-29388800", "arithmetic ASSETS39 start"),
        ("9044385792", "ASSETS39 end token"), ("9015201792-9044385792=-29184000", "arithmetic ASSETS39 end"),
        ("9055846400", "ASSETS38 start token"), ("9015201792-9055846400=-40644608", "arithmetic ASSETS38 start"), ("1613926400", "ASSETS38 margin token"),
        ("7441920000", "gate token"), ("1573281792", "gate margin token"), ("9015201792-7441920000=1573281792", "arithmetic gate"), ("PASS", "gate PASS"),
        ("9014599680", "end DF token"), ("-602112", "end delta token"), ("9014599680-9015201792=-602112", "end arithmetic"),
        ("1572679680", "end gate margin token"), ("9014599680-7441920000=1572679680", "end arithmetic gate"),
        ("9014599680-9020731392=-6131712", "end vs ASSETS43 start arithmetic"), ("9014599680-9020936192=-6336512", "end vs ASSETS43 end arithmetic"), ("9014599680-9017929728=-3330048", "end vs TMPIMAGE33 arithmetic"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE33-AUDIT.md` PRESENT", "TMPIMAGE33 PRESENT"),
        ("TMPIMAGE32-AUDIT.md` PRESENT", "TMPIMAGE32 PRESENT"),
        ("TMPIMAGE31-AUDIT.md` PRESENT", "TMPIMAGE31 PRESENT"),
        ("TMPIMAGE30-AUDIT.md` PRESENT", "TMPIMAGE30 PRESENT"),
        ("TMPIMAGE29-AUDIT.md` PRESENT", "TMPIMAGE29 PRESENT"),
        ("STATUS44-AUDIT.md` PRESENT", "STATUS44 PRESENT"),
        ("STATUS43-AUDIT.md` PRESENT", "STATUS43 PRESENT"),
        ("STATUS42-AUDIT.md` PRESENT", "STATUS42 PRESENT"),
        ("STATUS41-AUDIT.md` PRESENT", "STATUS41 PRESENT"),
        ("ASSETS43-AUDIT.md` PRESENT", "ASSETS43 PRESENT"),
        ("ASSETS42-AUDIT.md` PRESENT", "ASSETS42 PRESENT"),
        ("ASSETS41-AUDIT.md` PRESENT", "ASSETS41 PRESENT"),
        ("ASSETS40-AUDIT.md` PRESENT", "ASSETS40 PRESENT"),
        ("ASSETS39-AUDIT.md` PRESENT", "ASSETS39 PRESENT"),
        ("PUSH129-AUDIT.md` ABSENT at start", "PUSH129 ABSENT at start"), ("PUSH129-AUDIT.md` ABSENT at end", "PUSH129 ABSENT at end"),
        ("PUSH128-AUDIT.md` PRESENT", "PUSH128 PRESENT"),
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
        ("17.262", "hours fd10 assets43"), ("18.767", "hours drivers2 assets43"), ("17.266", "hours pack10 assets43"),
        ("18.766", "hours drivers2 tmp32"),
        ("17.236", "hours fd10 tmp33"), ("18.740", "hours drivers2 tmp33"), ("17.240", "hours pack10 tmp33"),
        ("17.228", "hours fd10 now"), ("18.732", "hours drivers2 now"), ("17.232", "hours pack10 now"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH129 may land)")
    print(f"TMPIMAGE33_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE33-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"TMPIMAGE32_LIVE present={os.path.lexists(ROOT / 'TMPIMAGE32-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS44_LIVE present={os.path.lexists(ROOT / 'STATUS44-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"STATUS43_LIVE present={os.path.lexists(ROOT / 'STATUS43-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH129_LIVE present={os.path.lexists(ROOT / 'PUSH129-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH128_LIVE present={os.path.lexists(ROOT / 'PUSH128-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
    print(f"PUSH127_LIVE present={os.path.lexists(ROOT / 'PUSH127-AUDIT.md')} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS44-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True); seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try: verify(seed_path.read_text(errors="replace"))
        finally:
            # seed copy self-cleans; snapshot.py also in scratch this lane -> remove only seed file here,
            # scratch dir removal attempted (fails silently if snapshot.py remains; lane cleanup removes rest)
            seed_path.unlink(missing_ok=True)
            try: SCRATCH.rmdir()
            except OSError: pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(audit_text); print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1
if __name__ == "__main__": sys.exit(main())
