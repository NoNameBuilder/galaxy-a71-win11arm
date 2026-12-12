#!/usr/bin/env python3
"""ASSETS108 snapshot tokens: df deltas/gate vs ASSETS107, img census 15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD 6ba012e9 parent fd10e1ea (PUSH187 may land). Stdlib only. No hashing, no walks/du; out/ listdir+stat only. --seed: flip df token in tmp audit copy under tmp/phase-assets108/ -> FAIL rc1."""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS108-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets108"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
EXPECTED_IMGS = {"Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img", "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img", "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img", "Mu-a71-boot-seclog.img", "Mu-a71-boot.img", "Mu-a71-boot10.img", "Mu-a71-boot11.img", "Mu-a71-boot12-fd12.img", "Mu-a71-boot12.img", "Mu-a71-boot9.img", "a71-esp-rehearsal.img", "a71-winpe.img"}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 8174690304"
DF_FLIPPED = "DF_FREE 8174690305"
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
        ('DF_FREE 8174690304', 'df token as found'),
        ('6ba012e9a1378bd96f3a83325801fcd8ab7e1f35', '6ba012e9 full HEAD'),
        ('6ba012e9', '6ba012e9 token'),
        ('6ba012e', '6ba012e token'),
        ('fd10e1ea54a120cda0bdddc00d653707e3d911b4', 'fd10e1ea full parent'),
        ('fd10e1ea', 'fd10e1ea token'),
        ('fd10e1e', 'fd10e1e token'),
        ('f126b665e9719c4106ae0d35727b0cf772b92724', 'f126b665 full grandparent'),
        ('f126b665', 'f126b665 token'),
        ('f126b66', 'f126b66 token'),
        ('81a61ef697866bde912abf4cabe3df993bfe2d26', '81a61ef6 full'),
        ('81a61ef6', '81a61ef6 token'),
        ('81a61ef', '81a61ef token'),
        ('c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2', 'c10d4bc4 full'),
        ('c10d4bc4', 'c10d4bc4 token'),
        ('c10d4bc', 'c10d4bc token'),
        ('de3948362bd730439c2c831342b6714c22606d04', 'de394836 full'),
        ('de394836', 'de394836 token'),
        ('de39483', 'de39483 token'),
        ('PUSH187 may land', 'PUSH187 may land'),
        ('PUSH186 may land', 'PUSH186 may land'),
        ('PUSH185 may land', 'PUSH185 may land'),
        ('PUSH184 may land', 'PUSH184 may land'),
        ('8180285440', '107 start'),
        ('8174690304-8180285440=-5595136', 'arith 107 start'),
        ('-5595136', 'delta 107 start'),
        ('738365440', '107 start margin'),
        ('8178036736', '107 end'),
        ('8174690304-8178036736=-3346432', 'arith 107 end'),
        ('-3346432', 'delta 107 end'),
        ('736116736', '107 end margin'),
        ('8189480960', '106 start'),
        ('8174690304-8189480960=-14790656', 'arith 106 start'),
        ('-14790656', 'delta 106 start'),
        ('747560960', '106 start margin'),
        ('8188452864', '106 end'),
        ('8174690304-8188452864=-13762560', 'arith 106 end'),
        ('-13762560', 'delta 106 end'),
        ('746532864', '106 end margin'),
        ('8192868352', '105 start'),
        ('8174690304-8192868352=-18178048', 'arith 105 start'),
        ('8195878912', '105 end'),
        ('8174690304-8195878912=-21188608', 'arith 105 end'),
        ('8200982528', '104 start'),
        ('8174690304-8200982528=-26292224', 'arith 104 start'),
        ('8192176128', '104 end'),
        ('8174690304-8192176128=-17485824', 'arith 104 end'),
        ('8207802368', '103 start'),
        ('8174690304-8207802368=-33112064', 'arith 103 start'),
        ('8214323200', '102 start'),
        ('8174690304-8214323200=-39632896', 'arith 102 start'),
        ('8226762752', '101 start'),
        ('8174690304-8226762752=-52072448', 'arith 101 start'),
        ('8238333952', '100 start'),
        ('8174690304-8238333952=-63643648', 'arith 100 start'),
        ('8245518336', '99 start'),
        ('8174690304-8245518336=-70828032', 'arith 99 start'),
        ('8247971840', '98 start'),
        ('8174690304-8247971840=-73281536', 'arith 98 start'),
        ('8225357824', '97 start'),
        ('8174690304-8225357824=-50667520', 'arith 97 start'),
        ('8256729088', '97 end'),
        ('8174690304-8256729088=-82038784', 'arith 97 end'),
        ('8269012992', '96 start'),
        ('8174690304-8269012992=-94322688', 'arith 96 start'),
        ('8273739776', '93 start'),
        ('8174690304-8273739776=-99049472', 'arith 93 start'),
        ('8288169984', '92 start'),
        ('8174690304-8288169984=-113479680', 'arith 92 start'),
        ('8293601280', '91 start'),
        ('8174690304-8293601280=-118910976', 'arith 91 start'),
        ('8227926016', 'TMPIMAGE100 probe'),
        ('8174690304-8227926016=-53235712', 'arith TMPIMAGE100 probe'),
        ('8211337216', 'TMPIMAGE102 probe'),
        ('8174690304-8211337216=-36646912', 'arith TMPIMAGE102 probe'),
        ('8185745408', 'TMPIMAGE107 probe'),
        ('8174690304-8185745408=-11055104', 'arith TMPIMAGE107 probe'),
        ('7441920000', 'gate'),
        ('8174690304-7441920000=732770304', 'arith gate'),
        ('732770304', 'gate margin'),
        ('PASS', 'gate PASS'),
        ('8174174208', 'end DF'),
        ('-516096', 'end delta'),
        ('8174174208-8174690304=-516096', 'end arith'),
        ('732254208', 'end margin'),
        ('8174174208-7441920000=732254208', 'end arith gate'),
        ('8174174208-8180285440=-6111232', 'end vs 107 start'),
        ('8174174208-8178036736=-3862528', 'end vs 107 end'),
        ('8174174208-8189480960=-15306752', 'end vs 106 start'),
        ('8174174208-8188452864=-14278656', 'end vs 106 end'),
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
        ('TMPIMAGE109-AUDIT.md` ABSENT', 'TMPIMAGE109 ABSENT'),
        ('TMPIMAGE108-AUDIT.md` PRESENT', 'TMPIMAGE108 PRESENT'),
        ('TMPIMAGE107-AUDIT.md` PRESENT', 'TMPIMAGE107 PRESENT'),
        ('STATUS93-AUDIT.md` PRESENT', 'STATUS93 PRESENT'),
        ('STATUS92-AUDIT.md` PRESENT', 'STATUS92 PRESENT'),
        ('STATUS91-AUDIT.md` PRESENT', 'STATUS91 PRESENT'),
        ('ASSETS107-AUDIT.md` PRESENT', 'ASSETS107 PRESENT'),
        ('ASSETS106-AUDIT.md` PRESENT', 'ASSETS106 PRESENT'),
        ('ASSETS105-AUDIT.md` PRESENT', 'ASSETS105 PRESENT'),
        ('PUSH187-AUDIT.md` ABSENT', 'PUSH187 ABSENT'),
        ('PUSH186-AUDIT.md` PRESENT', 'PUSH186 PRESENT'),
        ('PUSH185-AUDIT.md` PRESENT', 'PUSH185 PRESENT'),
        ('PUSH184-AUDIT.md` PRESENT', 'PUSH184 PRESENT'),
        ('HEALTH116-AUDIT.md` PRESENT', 'HEALTH116 PRESENT'),
        ('HEALTH115-AUDIT.md` PRESENT', 'HEALTH115 PRESENT'),
        ('RELEASE89-AUDIT.md` PRESENT', 'RELEASE89 PRESENT'),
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
        ('14.894', 'hours 107 fd10'),
        ('16.399', 'hours 107 drivers2'),
        ('14.898', 'hours 107 pack10'),
        ('14.863', 'hours now fd10'),
        ('16.367', 'hours now drivers2'),
        ('14.866', 'hours now pack10'),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH187 may land)")
    for sib in ["TMPIMAGE109-AUDIT.md","TMPIMAGE108-AUDIT.md","TMPIMAGE107-AUDIT.md","STATUS93-AUDIT.md","STATUS92-AUDIT.md","STATUS91-AUDIT.md","ASSETS107-AUDIT.md","ASSETS106-AUDIT.md","ASSETS105-AUDIT.md","PUSH187-AUDIT.md","PUSH186-AUDIT.md","PUSH185-AUDIT.md","PUSH184-AUDIT.md","HEALTH116-AUDIT.md","HEALTH115-AUDIT.md","HEALTH114-AUDIT.md","RELEASE89-AUDIT.md","RELEASE88-AUDIT.md","RELEASE87-AUDIT.md"]:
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
    check("ASSETS108-AUDIT.md present", AUDIT.is_file())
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
