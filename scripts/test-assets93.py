#!/usr/bin/env python3
"""ASSETS93 snapshot tokens: df deltas/gate vs ASSETS92, img census
15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present
(depth1 listdir+stat only), HEAD 32c1a8d8 parent 43107844 (PUSH175 may land).
Stdlib only. No hashing, no walks/du; out/ listdir+stat only.
--seed: flip df token in tmp audit copy under tmp/phase-assets93/ -> FAIL rc1.
"""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS93-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets93"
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
DF_TOKEN = "DF_FREE 8273739776"
DF_FLIPPED = "DF_FREE 8273739777"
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
        ("32c1a8d8a76c0588da8f17704df887df88386cb4", "32c1a8d8 full HEAD token"), ("32c1a8d8", "32c1a8d8 token"), ("32c1a8d", "32c1a8d token"),
        ("43107844183c2db253e5dc80dbba13461bbedc7f", "43107844 full parent token"), ("43107844", "43107844 token"), ("4310784", "4310784 token"),
        ("d658c63bb6397e1021b272e12fea61d62c19354b", "d658c63b full grandparent token"), ("d658c63b", "d658c63b token"), ("d658c63", "d658c63 token"),
        ("d4e3dd061f59b11c9003feb315d0917d55b0ca76", "d4e3dd06 full token"), ("d4e3dd06", "d4e3dd06 token"), ("d4e3dd0", "d4e3dd0 token"),
        ("d6082534691f6b80a3ef6f6f07087d28ff6b56cb", "d6082534 full token"), ("d6082534", "d6082534 token"), ("d608253", "d608253 token"),
        ("093a3aec29c966d0f660da13fcca2df228e27078", "093a3aec full token"), ("093a3aec", "093a3aec token"), ("093a3ae", "093a3ae token"),
        ("be06d14c86055b5476bb9d2747a003d036633f9b", "be06d14 full token"), ("be06d14c", "be06d14c token"),
        ("833de04f4028ba68b1c5e0a9177dd7489f63cb5b", "833de04 full token"), ("833de04f", "833de04f token"),
        ("PUSH175 may land", "PUSH175 may land note"), ("PUSH174 may land", "PUSH174 may land note"), ("PUSH173 may land", "PUSH173 may land note"), ("PUSH172 may land", "PUSH172 may land note"),
        ("8293601280", "ASSETS91 start token"), ("8273739776-8288169984=-14430208", "arithmetic ASSETS91 start"), ("-14430208", "delta ASSETS91 start"), ("851681280", "ASSETS91 start margin"),
        ("8260710400", "ASSETS91 end token"), ("8273739776-8260710400=13029376", "arithmetic ASSETS91 end"), ("13029376", "delta ASSETS91 end"), ("818790400", "ASSETS91 end margin"),
        ("8302419968", "ASSETS90 start token"), ("8273739776-8302419968=-28680192", "arithmetic ASSETS90 start"), ("860499968", "ASSETS90 start margin"),
        ("8302047232", "ASSETS90 end token"), ("8273739776-8302047232=-28307456", "arithmetic ASSETS90 end"), ("860127232", "ASSETS90 end margin"),
        ("8309833728", "ASSETS89 start token"), ("8273739776-8309833728=-36093952", "arithmetic ASSETS89 start"), ("867913728", "ASSETS89 start margin"),
        ("8309653504", "ASSETS89 end token"), ("8273739776-8309653504=-35913728", "arithmetic ASSETS89 end"), ("867733504", "ASSETS89 end margin"),
        ("8318758912", "ASSETS88 start token"), ("8273739776-8318758912=-45019136", "arithmetic ASSETS88 start"), ("876838912", "ASSETS88 start margin"),
        ("8316108800", "ASSETS88 end token"), ("8273739776-8316108800=-42369024", "arithmetic ASSETS88 end"), ("874188800", "ASSETS88 end margin"),
        ("8303616000", "STATUS80 live token"), ("8273739776-8303616000=-29876224", "arithmetic STATUS80 live"), ("861696000", "STATUS80 margin"),
        ("8302718976", "STATUS80 end token"), ("8273739776-8302718976=-28979200", "arithmetic STATUS80 end"), ("860798976", "STATUS80 end margin"),
        ("8273739776-8288092160=-14352384", "arithmetic ASSETS92 end"), ("-14352384", "delta ASSETS92 end"),
        ("8290467840", "STATUS81 live token"), ("8273739776-8290467840=-16728064", "arithmetic STATUS81 live"), ("848547840", "STATUS81 margin"),
        ("8290295808", "STATUS81 end token"), ("8273739776-8290295808=-16556032", "arithmetic STATUS81 end"), ("848375808", "STATUS81 end margin"),
        ("8316026880", "STATUS79 live token"), ("8273739776-8316026880=-42287104", "arithmetic STATUS79 live"), ("874106880", "STATUS79 margin"),
        ("8302305280", "TMPIMAGE87 probe token"), ("8273739776-8302305280=-28565504", "arithmetic TMPIMAGE87 probe"), ("-28565504", "TMPIMAGE87 delta"), ("860385280", "TMPIMAGE87 margin"),
        ("8309407744", "TMPIMAGE86 probe token"), ("8273739776-8309407744=-35667968", "arithmetic TMPIMAGE86 probe"), ("867487744", "TMPIMAGE86 margin"),
        ("8324988928", "ASSETS86 start token"), ("8273739776-8324988928=-51249152", "arithmetic ASSETS86 start"), ("883068928", "ASSETS86 start margin"),
        ("7441920000", "gate token"), ("8273739776-7441920000=831819776", "arithmetic gate"), ("831819776", "gate margin token"), ("PASS", "gate PASS"),
        ("8273690624", "end DF token"), ("-49152", "end delta token"), ("8273690624-8273739776=-49152", "end arithmetic"),
        ("831770624", "end gate margin token"), ("8273690624-7441920000=831770624", "end arithmetic gate"),
        ("8273690624-8288169984=-14479360", "end vs ASSETS91 start arithmetic"),
        ("8273690624-8288092160=-14401536", "end vs ASSETS91 end arithmetic"),
        ("8273690624-8293601280=-19910656", "end vs ASSETS90 start arithmetic"),
        ("8273690624-8260710400=12980224", "end vs ASSETS90 end arithmetic"),
        ("single snapshots not growth evidence", "volatility token"),
        ("356787644", "mu du token"), ("356787644-356787644=0", "mu du arithmetic"),
        ("1564672", "size 1564672 token"), ("5b82dc20", "boot12-fd12 sha token"),
        ("5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15", "boot12-fd12 sha full"),
        ("10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d", "r09rev sha full"),
        ("IMG_COUNT 15", "IMG_COUNT 15"), ("FEEDS_COUNT 2", "FEEDS_COUNT 2"),
        ("mu_basecore-8f10084c -> mu_basecore-89034cbb", "symlink readlink token"),
        ("Mu-a71-boot-r09rev.img` PRESENT", "r09rev PRESENT"), ("Mu-a71-boot12.img` PRESENT", "boot12 PRESENT"),
        ("Mu-a71-boot12-fd12.img` PRESENT", "boot12-fd12 PRESENT"),
        ("TMPIMAGE90-AUDIT.md` ABSENT", "TMPIMAGE90 ABSENT"),
        ("TMPIMAGE89-AUDIT.md` PRESENT", "TMPIMAGE89 PRESENT"),
        ("TMPIMAGE88-AUDIT.md` PRESENT", "TMPIMAGE88 PRESENT"),
        ("TMPIMAGE87-AUDIT.md` PRESENT", "TMPIMAGE87 PRESENT"),
        ("STATUS81-AUDIT.md` PRESENT", "STATUS81 PRESENT"),
        ("STATUS80-AUDIT.md` PRESENT", "STATUS80 PRESENT"),
        ("STATUS79-AUDIT.md` PRESENT", "STATUS79 PRESENT"),
        ("ASSETS92-AUDIT.md` PRESENT", "ASSETS92 PRESENT"),
        ("ASSETS91-AUDIT.md` PRESENT", "ASSETS91 PRESENT"),
        ("ASSETS90-AUDIT.md` PRESENT", "ASSETS90 PRESENT"),
        ("ASSETS89-AUDIT.md` PRESENT", "ASSETS89 PRESENT"),
        ("PUSH175-AUDIT.md` ABSENT", "PUSH175 ABSENT"),
        ("PUSH174-AUDIT.md` PRESENT", "PUSH174 PRESENT"),
        ("PUSH173-AUDIT.md` PRESENT", "PUSH173 PRESENT"),
        ("PUSH172-AUDIT.md` PRESENT", "PUSH172 PRESENT"),
        ("HEALTH102-AUDIT.md` PRESENT", "HEALTH102 PRESENT"),
        ("HEALTH101-AUDIT.md` PRESENT", "HEALTH101 PRESENT"),
        ("HEALTH100-AUDIT.md` PRESENT", "HEALTH100 PRESENT"),
        ("RELEASE74-AUDIT.md` PRESENT", "RELEASE74 PRESENT"),
        ("RELEASE73-AUDIT.md` PRESENT", "RELEASE73 PRESENT"),
        ("1366644356", "HOLD reclaim token"),
        ("2026-12-12T20:26:37+02:00", "fd10 crossing"), ("2026-12-12T21:56:52+02:00", "drivers2 crossing"), ("2026-12-12T20:26:51+02:00", "pack10 crossing"),
        ("15.431", "hours tmpimage88 fd10"), ("16.935", "hours tmpimage88 drivers2"), ("15.435", "hours tmpimage88 pack10"),
        ("15.427", "hours assets91 fd10"), ("16.932", "hours assets91 drivers2"), ("15.431", "hours assets91 pack10 dup"),
        ("15.394", "hours assets92 fd10"), ("16.898", "hours assets92 drivers2"), ("15.398", "hours assets92 pack10"),
        ("15.314", "hours now fd10"), ("16.818", "hours now drivers2"), ("15.317", "hours now pack10"),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH175 may land)")
    for sib in ["TMPIMAGE90-AUDIT.md","TMPIMAGE89-AUDIT.md","TMPIMAGE88-AUDIT.md","TMPIMAGE87-AUDIT.md","TMPIMAGE86-AUDIT.md","STATUS81-AUDIT.md","STATUS80-AUDIT.md","STATUS79-AUDIT.md","STATUS78-AUDIT.md","ASSETS92-AUDIT.md","ASSETS91-AUDIT.md","ASSETS90-AUDIT.md","ASSETS89-AUDIT.md","PUSH175-AUDIT.md","PUSH174-AUDIT.md","PUSH173-AUDIT.md","PUSH172-AUDIT.md","HEALTH102-AUDIT.md","HEALTH101-AUDIT.md","HEALTH100-AUDIT.md","RELEASE74-AUDIT.md","RELEASE73-AUDIT.md"]:
        print(f"{sib.replace('-AUDIT.md','').replace('.md','')}_LIVE present={os.path.lexists(ROOT / sib)} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS93-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True); seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try: verify(seed_path.read_text(errors="replace"))
        finally:
            seed_path.unlink(missing_ok=True)
            try: SCRATCH.rmdir()
            except OSError: pass
    else:
        verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}" + (" seed rc1 expected=1" if args.seed else ""))
    return 1 if FAILS else 0
if __name__ == "__main__": sys.exit(main())
