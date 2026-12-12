#!/usr/bin/env python3
"""ASSETS107 snapshot tokens: df deltas/gate vs ASSETS106, img census 15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD fd10e1ea parent f126b665 (PUSH186 may land). Stdlib only. No hashing, no walks/du; out/ listdir+stat only. --seed: flip df token in tmp audit copy under tmp/phase-assets107/ -> FAIL rc1."""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS107-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets107"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
EXPECTED_IMGS = {"Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img", "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img", "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img", "Mu-a71-boot-seclog.img", "Mu-a71-boot.img", "Mu-a71-boot10.img", "Mu-a71-boot11.img", "Mu-a71-boot12-fd12.img", "Mu-a71-boot12.img", "Mu-a71-boot9.img", "a71-esp-rehearsal.img", "a71-winpe.img"}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 8180285440"
DF_FLIPPED = "DF_FREE 8180285441"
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
        ('DF_FREE 8180285440', 'df token as found'),
        ('fd10e1ea54a120cda0bdddc00d653707e3d911b4', 'fd10e1ea full HEAD'),
        ('fd10e1ea', 'fd10e1ea token'),
        ('fd10e1e', 'fd10e1e token'),
        ('f126b665e9719c4106ae0d35727b0cf772b92724', 'f126b665 full parent'),
        ('f126b665', 'f126b665 token'),
        ('f126b66', 'f126b66 token'),
        ('81a61ef697866bde912abf4cabe3df993bfe2d26', '81a61ef6 full grandparent'),
        ('81a61ef6', '81a61ef6 token'),
        ('81a61ef', '81a61ef token'),
        ('c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2', 'c10d4bc4 full'),
        ('c10d4bc4', 'c10d4bc4 token'),
        ('c10d4bc', 'c10d4bc token'),
        ('de3948362bd730439c2c831342b6714c22606d04', 'de394836 full'),
        ('de394836', 'de394836 token'),
        ('de39483', 'de39483 token'),
        ('8f7c5182865b59b64c8642c014e6b6817e86bc23', '8f7c5182 full'),
        ('8f7c5182', '8f7c5182 token'),
        ('8f7c518', '8f7c518 token'),
        ('8f8701d67909d456afa73c868cc72b939420fab1', '8f8701d6 full'),
        ('8f8701d6', '8f8701d6 token'),
        ('edfd92234d65c254de5f243a84cb297ac6d8d1f9', 'edfd9223 full'),
        ('edfd9223', 'edfd9223 token'),
        ('PUSH186 may land', 'PUSH186 may land'),
        ('PUSH185 may land', 'PUSH185 may land'),
        ('PUSH184 may land', 'PUSH184 may land'),
        ('PUSH183 may land', 'PUSH183 may land'),
        ('PUSH182 may land', 'PUSH182 may land'),
        ('PUSH181 may land', 'PUSH181 may land'),
        ('PUSH180 may land', 'PUSH180 may land'),
        ('8189480960', '106 start'),
        ('8180285440-8189480960=-9195520', 'arith 106 start'),
        ('-9195520', 'delta 106 start'),
        ('747560960', '106 start margin'),
        ('8188452864', '106 end'),
        ('8180285440-8188452864=-8167424', 'arith 106 end'),
        ('-8167424', 'delta 106 end'),
        ('746532864', '106 end margin'),
        ('8192868352', '105 start'),
        ('8180285440-8192868352=-12582912', 'arith 105 start'),
        ('-12582912', 'delta 105 start'),
        ('750948352', '105 start margin'),
        ('8195878912', '105 end'),
        ('8180285440-8195878912=-15593472', 'arith 105 end'),
        ('-15593472', 'delta 105 end'),
        ('753958912', '105 end margin'),
        ('8200982528', '104 start'),
        ('8180285440-8200982528=-20697088', 'arith 104 start'),
        ('-20697088', 'delta 104 start'),
        ('8192176128', '104 end'),
        ('8180285440-8192176128=-11890688', 'arith 104 end'),
        ('-11890688', 'delta 104 end'),
        ('8207802368', '103 start'),
        ('8180285440-8207802368=-27516928', 'arith 103 start'),
        ('-27516928', 'delta 103 start'),
        ('8206319616', '103 end'),
        ('8180285440-8206319616=-26034176', 'arith 103 end'),
        ('-26034176', 'delta 103 end'),
        ('8214323200', '102 start'),
        ('8180285440-8214323200=-34037760', 'arith 102 start'),
        ('-34037760', 'delta 102 start'),
        ('8214110208', '102 end'),
        ('8180285440-8214110208=-33824768', 'arith 102 end'),
        ('-33824768', 'delta 102 end'),
        ('8226762752', '101 start'),
        ('8180285440-8226762752=-46477312', 'arith 101 start'),
        ('-46477312', 'delta 101 start'),
        ('8224411648', '101 end'),
        ('8180285440-8224411648=-44126208', 'arith 101 end'),
        ('-44126208', 'delta 101 end'),
        ('8238333952', '100 start'),
        ('8180285440-8238333952=-58048512', 'arith 100 start'),
        ('-58048512', 'delta 100 start'),
        ('8232910848', '100 end'),
        ('8180285440-8232910848=-52625408', 'arith 100 end'),
        ('-52625408', 'delta 100 end'),
        ('8245518336', '99 start'),
        ('8180285440-8245518336=-65232896', 'arith 99 start'),
        ('-65232896', 'delta 99 start'),
        ('8241876992', '99 end'),
        ('8180285440-8241876992=-61591552', 'arith 99 end'),
        ('-61591552', 'delta 99 end'),
        ('8247971840', '98 start'),
        ('8180285440-8247971840=-67686400', 'arith 98 start'),
        ('-67686400', 'delta 98 start'),
        ('8245596160', '98 end'),
        ('8180285440-8245596160=-65310720', 'arith 98 end'),
        ('-65310720', 'delta 98 end'),
        ('8225357824', '97 start'),
        ('8180285440-8225357824=-45072384', 'arith 97 start'),
        ('-45072384', 'delta 97 start'),
        ('8256729088', '97 end'),
        ('8180285440-8256729088=-76443648', 'arith 97 end'),
        ('-76443648', 'delta 97 end'),
        ('8269012992', '96 start'),
        ('8180285440-8269012992=-88727552', 'arith 96 start'),
        ('-88727552', 'delta 96 start'),
        ('8262897664', '96 end'),
        ('8180285440-8262897664=-82612224', 'arith 96 end'),
        ('-82612224', 'delta 96 end'),
        ('8267870208', '95 start'),
        ('8180285440-8267870208=-87584768', 'arith 95 start'),
        ('-87584768', 'delta 95 start'),
        ('8267149312', '95 end'),
        ('8180285440-8267149312=-86863872', 'arith 95 end'),
        ('-86863872', 'delta 95 end'),
        ('8272089088', '94 start'),
        ('8180285440-8272089088=-91803648', 'arith 94 start'),
        ('-91803648', 'delta 94 start'),
        ('8271847424', '94 end'),
        ('8180285440-8271847424=-91561984', 'arith 94 end'),
        ('-91561984', 'delta 94 end'),
        ('8273739776', '93 start'),
        ('8180285440-8273739776=-93454336', 'arith 93 start'),
        ('-93454336', 'delta 93 start'),
        ('8273690624', '93 end'),
        ('8180285440-8273690624=-93405184', 'arith 93 end'),
        ('-93405184', 'delta 93 end'),
        ('8288169984', '92 start'),
        ('8180285440-8288169984=-107884544', 'arith 92 start'),
        ('-107884544', 'delta 92 start'),
        ('8288092160', '92 end'),
        ('8180285440-8288092160=-107806720', 'arith 92 end'),
        ('-107806720', 'delta 92 end'),
        ('8293601280', '91 start'),
        ('8180285440-8293601280=-113315840', 'arith 91 start'),
        ('-113315840', 'delta 91 start'),
        ('8260710400', '91 end'),
        ('8180285440-8260710400=-80424960', 'arith 91 end'),
        ('-80424960', 'delta 91 end'),
        ('8227926016', 'TMPIMAGE100 probe'),
        ('8180285440-8227926016=-47640576', 'arith TMPIMAGE100 probe'),
        ('-47640576', 'delta TMPIMAGE100 probe'),
        ('8211337216', 'TMPIMAGE102 probe'),
        ('8180285440-8211337216=-31051776', 'arith TMPIMAGE102 probe'),
        ('-31051776', 'delta TMPIMAGE102 probe'),
        ('8185745408', 'TMPIMAGE107 probe'),
        ('8180285440-8185745408=-5459968', 'arith TMPIMAGE107 probe'),
        ('-5459968', 'delta TMPIMAGE107 probe'),
        ('7441920000', 'gate'),
        ('8180285440-7441920000=738365440', 'arith gate'),
        ('738365440', 'gate margin'),
        ('PASS', 'gate PASS'),
        ('8178036736', 'end DF'),
        ('-2248704', 'end delta'),
        ('8178036736-8180285440=-2248704', 'end arith'),
        ('736116736', 'end margin'),
        ('8178036736-7441920000=736116736', 'end arith gate'),
        ('8178036736-8189480960=-11444224', 'end vs 106 start'),
        ('8178036736-8188452864=-10416128', 'end vs 106 end'),
        ('8178036736-8192868352=-14831616', 'end vs 105 start'),
        ('8178036736-8195878912=-17842176', 'end vs 105 end'),
        ('8178036736-8200982528=-22945792', 'end vs 104 start'),
        ('8178036736-8192176128=-14139392', 'end vs 104 end'),
        ('8178036736-8185745408=-7708672', 'end vs tmp107 probe'),
        ('single snapshots not growth evidence', 'volatility'),
        ('356787644', 'mu du'),
        ('356787644-356787644=0', 'mu du arith'),
        ('1564672', 'size'),
        ('5b82dc20', 'fd12 sha token'),
        ('5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15', 'fd12 sha full'),
        ('10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d', 'r09rev sha'),
        ('IMG_COUNT 15', 'IMG_COUNT'),
        ('FEEDS_COUNT 2', 'FEEDS_COUNT'),
        ('mu_basecore-8f10084c -> mu_basecore-89034cbb', 'symlink token'),
        ('Mu-a71-boot-r09rev.img` PRESENT', 'r09rev PRESENT'),
        ('Mu-a71-boot12.img` PRESENT', 'boot12 PRESENT'),
        ('Mu-a71-boot12-fd12.img` PRESENT', 'fd12 PRESENT'),
        ('TMPIMAGE107-AUDIT.md` PRESENT', 'TMPIMAGE107 PRESENT'),
        ('TMPIMAGE106-AUDIT.md` PRESENT', 'TMPIMAGE106 PRESENT'),
        ('TMPIMAGE105-AUDIT.md` PRESENT', 'TMPIMAGE105 PRESENT'),
        ('STATUS92-AUDIT.md` PRESENT', 'STATUS92 PRESENT'),
        ('STATUS91-AUDIT.md` PRESENT', 'STATUS91 PRESENT'),
        ('STATUS90-AUDIT.md` PRESENT', 'STATUS90 PRESENT'),
        ('ASSETS106-AUDIT.md` PRESENT', 'ASSETS106 PRESENT'),
        ('ASSETS105-AUDIT.md` PRESENT', 'ASSETS105 PRESENT'),
        ('ASSETS104-AUDIT.md` PRESENT', 'ASSETS104 PRESENT'),
        ('PUSH186-AUDIT.md` ABSENT', 'PUSH186 ABSENT'),
        ('PUSH185-AUDIT.md` PRESENT', 'PUSH185 PRESENT'),
        ('PUSH184-AUDIT.md` PRESENT', 'PUSH184 PRESENT'),
        ('PUSH183-AUDIT.md` PRESENT', 'PUSH183 PRESENT'),
        ('HEALTH115-AUDIT.md` PRESENT', 'HEALTH115 PRESENT'),
        ('HEALTH114-AUDIT.md` PRESENT', 'HEALTH114 PRESENT'),
        ('RELEASE88-AUDIT.md` PRESENT', 'RELEASE88 PRESENT'),
        ('RELEASE87-AUDIT.md` PRESENT', 'RELEASE87 PRESENT'),
        ('1366644356', 'HOLD reclaim'),
        ('2026-12-12T20:26:37+02:00', 'fd10 crossing'),
        ('2026-12-12T21:56:52+02:00', 'drivers2 crossing'),
        ('2026-12-12T20:26:51+02:00', 'pack10 crossing'),
        ('14.991', 'hours 104 fd10'),
        ('16.495', 'hours 104 drivers2'),
        ('14.995', 'hours 104 pack10'),
        ('14.946', 'hours 105 fd10'),
        ('16.451', 'hours 105 drivers2'),
        ('14.95', 'hours 105 pack10'),
        ('14.918', 'hours 106 fd10'),
        ('16.422', 'hours 106 drivers2'),
        ('14.922', 'hours 106 pack10'),
        ('14.912', 'hours tmp107 fd10'),
        ('16.416', 'hours tmp107 drivers2'),
        ('14.916', 'hours tmp107 pack10'),
        ('14.894', 'hours now fd10'),
        ('16.399', 'hours now drivers2'),
        ('14.898', 'hours now pack10'),
        ('STALE_CANDIDATE_COUNT 0', 'stale-0'),
        ('depth1_file_sum=16173', 'fd10 depth1'),
        ('depth1_file_sum=0', 'depth1 zero'),
    ]
    for tok, name in pairs: check(f"{name} in audit", tok in t, f"missing {tok!r}")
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH186 may land)")
    for sib in ["TMPIMAGE107-AUDIT.md","TMPIMAGE106-AUDIT.md","TMPIMAGE105-AUDIT.md","STATUS92-AUDIT.md","STATUS91-AUDIT.md","STATUS90-AUDIT.md","ASSETS106-AUDIT.md","ASSETS105-AUDIT.md","ASSETS104-AUDIT.md","PUSH186-AUDIT.md","PUSH185-AUDIT.md","PUSH184-AUDIT.md","PUSH183-AUDIT.md","HEALTH115-AUDIT.md","HEALTH114-AUDIT.md","RELEASE88-AUDIT.md","RELEASE87-AUDIT.md"]:
        print(f"{sib}_LIVE present={os.path.lexists(ROOT / sib)} (snapshot-or-absent, printed not asserted)")
    feed_names = sorted(os.listdir(FEEDS)) if FEEDS.is_dir() else None
    link = FEEDS / "mu_basecore-8f10084c"; rl = os.readlink(link) if link.is_symlink() else None
    print(f"FEEDS_LIVE names={feed_names} readlink_8f={rl}")
    check("feeds count 2 live", feed_names is not None and len(feed_names) == 2, f"names={feed_names}")
    check("mu dir-not-link live", (FEEDS / "mu_basecore-89034cbb").is_dir() and not (FEEDS / "mu_basecore-89034cbb").is_symlink())
    check("8f symlink readlink live", link.is_symlink() and rl == "mu_basecore-89034cbb", f"rl={rl}")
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
    check("ASSETS107-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True); seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
        try: verify(seed_path.read_text(errors="replace"))
        finally: seed_path.unlink(missing_ok=True)
    else: verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}" + (" seed rc1 expected=1" if args.seed else ""))
    return 1 if FAILS else 0
if __name__ == "__main__": sys.exit(main())
