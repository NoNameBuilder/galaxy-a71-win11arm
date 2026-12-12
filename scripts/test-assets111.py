#!/usr/bin/env python3
"""ASSETS111 snapshot tokens: df deltas/gate vs ASSETS110, img census 15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD bab4323c parent d89975f1 (PUSH188 may land). Stdlib only. No hashing, no walks/du; out/ listdir+stat only. --seed: flip df token in tmp audit copy under tmp/phase-assets111/ -> FAIL rc1."""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS111-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets111"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
EXPECTED_IMGS = {"Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img", "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img", "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img", "Mu-a71-boot-seclog.img", "Mu-a71-boot.img", "Mu-a71-boot10.img", "Mu-a71-boot11.img", "Mu-a71-boot12-fd12.img", "Mu-a71-boot12.img", "Mu-a71-boot9.img", "a71-esp-rehearsal.img", "a71-winpe.img"}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF_TOKEN = "DF_FREE 8157057024"
DF_FLIPPED = "DF_FREE 8157057025"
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
        ('DF_FREE 8157057024', 'df token as found'),
        ('d89975f1', 'd89975f1 token'),
        ('bab4323c622dc8e8413d3308c8aab2bbf9b2e344', 'bab4323c full HEAD'),
        ('bab4323c', 'bab4323c token'), ('bab4323', 'bab4323 token'),
        ('d89975f1b3abdb7c7eabf63c33137f122be85991', 'd89975f1 full parent'),
        ('d89975f1', 'd89975f1 token'), ('d89975f', 'd89975f token'),
        ('6ba012e9a1378bd96f3a83325801fcd8ab7e1f35', '6ba012e9 full grandparent'),
        ('6ba012e9', '6ba012e9 token'), ('6ba012e', '6ba012e token'),
        ('fd10e1ea54a120cda0bdddc00d653707e3d911b4', 'fd10e1ea full'),
        ('fd10e1ea', 'fd10e1ea token'), ('fd10e1e', 'fd10e1e token'),
        ('f126b665e9719c4106ae0d35727b0cf772b92724', 'f126b665 full'),
        ('f126b665', 'f126b665 token'), ('f126b66', 'f126b66 token'),
        ('81a61ef697866bde912abf4cabe3df993bfe2d26', '81a61ef6 full'),
        ('81a61ef6', '81a61ef6 token'), ('81a61ef', '81a61ef token'),
        ('c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2', 'c10d4bc4 full'),
        ('c10d4bc4', 'c10d4bc4 token'), ('c10d4bc', 'c10d4bc token'),
        ('de3948362bd730439c2c831342b6714c22606d04', 'de394836 full'),
        ('de394836', 'de394836 token'), ('de39483', 'de39483 token'),
        ('PUSH190 may land', 'PUSH190 may land'), ('PUSH189 may land', 'PUSH189 may land'), ('PUSH188 may land', 'PUSH188 may land'), ('PUSH187 may land', 'PUSH187 may land'),
        ('PUSH186 may land', 'PUSH186 may land'), ('PUSH185 may land', 'PUSH185 may land'),
        ('PUSH184 may land', 'PUSH184 may land'),
        ('8159399936', '110 start'), ('8157057024-8159399936=-2342912', 'arith 110 start'), ('-2342912', 'delta 110 start'),
        ('717479936', '110 start margin'),
        ('8158867456', '110 end'), ('8157057024-8158867456=-1810432', 'arith 110 end'), ('-1810432', 'delta 110 end'),
        ('716947456', '110 end margin'),
        ('8168980480', '109 start'), ('8157057024-8168980480=-11923456', 'arith 109 start'), ('-11923456', 'delta 109 start'),
        ('727060480', '109 start margin'),
        ('8172650496', '109 end'), ('8157057024-8172650496=-15593472', 'arith 109 end'), ('-15593472', 'delta 109 end'),
        ('730730496', '109 end margin'),
        ('8174690304', '108 start'), ('8157057024-8174690304=-17633280', 'arith 108 start'), ('-17633280', 'delta 108 start'),
        ('732770304', '108 start margin'),
        ('8174174208', '108 end'), ('8157057024-8174174208=-17117184', 'arith 108 end'), ('-17117184', 'delta 108 end'),
        ('732254208', '108 end margin'),
        ('8180285440', '107 start'), ('8157057024-8180285440=-23228416', 'arith 107 start'), ('-23228416', 'delta 107 start'),
        ('738365440', '107 start margin'),
        ('8178036736', '107 end'), ('8157057024-8178036736=-20979712', 'arith 107 end'), ('-20979712', 'delta 107 end'),
        ('736116736', '107 end margin'),
        ('8189480960', '106 start'), ('8157057024-8189480960=-32423936', 'arith 106 start'), ('-32423936', 'delta 106 start'),
        ('8188452864', '106 end'), ('8157057024-8188452864=-31395840', 'arith 106 end'), ('-31395840', 'delta 106 end'),
        ('8192868352', '105 start'), ('8157057024-8192868352=-35811328', 'arith 105 start'), ('-35811328', 'delta 105 start'),
        ('8195878912', '105 end'), ('8157057024-8195878912=-38821888', 'arith 105 end'), ('-38821888', 'delta 105 end'),
        ('8200982528', '104 start'), ('8157057024-8200982528=-43925504', 'arith 104 start'), ('-43925504', 'delta 104 start'),
        ('8192176128', '104 end'), ('8157057024-8192176128=-35119104', 'arith 104 end'), ('-35119104', 'delta 104 end'),
        ('8207802368', '103 start'), ('8157057024-8207802368=-50745344', 'arith 103 start'), ('-50745344', 'delta 103 start'),
        ('8206319616', '103 end'), ('8157057024-8206319616=-49262592', 'arith 103 end'), ('-49262592', 'delta 103 end'),
        ('8214323200', '102 start'), ('8157057024-8214323200=-57266176', 'arith 102 start'), ('-57266176', 'delta 102 start'),
        ('8214110208', '102 end'), ('8157057024-8214110208=-57053184', 'arith 102 end'), ('-57053184', 'delta 102 end'),
        ('8226762752', '101 start'), ('8157057024-8226762752=-69705728', 'arith 101 start'), ('-69705728', 'delta 101 start'),
        ('8224411648', '101 end'), ('8157057024-8224411648=-67354624', 'arith 101 end'), ('-67354624', 'delta 101 end'),
        ('8238333952', '100 start'), ('8157057024-8238333952=-81276928', 'arith 100 start'), ('-81276928', 'delta 100 start'),
        ('8232910848', '100 end'), ('8157057024-8232910848=-75853824', 'arith 100 end'), ('-75853824', 'delta 100 end'),
        ('8245518336', '99 start'), ('8157057024-8245518336=-88461312', 'arith 99 start'), ('-88461312', 'delta 99 start'),
        ('8241876992', '99 end'), ('8157057024-8241876992=-84819968', 'arith 99 end'), ('-84819968', 'delta 99 end'),
        ('8247971840', '98 start'), ('8157057024-8247971840=-90914816', 'arith 98 start'), ('-90914816', 'delta 98 start'),
        ('8245596160', '98 end'), ('8157057024-8245596160=-88539136', 'arith 98 end'), ('-88539136', 'delta 98 end'),
        ('8225357824', '97 start'), ('8157057024-8225357824=-68300800', 'arith 97 start'), ('-68300800', 'delta 97 start'),
        ('8256729088', '97 end'), ('8157057024-8256729088=-99672064', 'arith 97 end'), ('-99672064', 'delta 97 end'),
        ('8269012992', '96 start'), ('8157057024-8269012992=-111955968', 'arith 96 start'), ('-111955968', 'delta 96 start'),
        ('8262897664', '96 end'), ('8157057024-8262897664=-105840640', 'arith 96 end'), ('-105840640', 'delta 96 end'),
        ('8273739776', '93 start'), ('8157057024-8273739776=-116682752', 'arith 93 start'), ('-116682752', 'delta 93 start'),
        ('8288169984', '92 start'), ('8157057024-8288169984=-131112960', 'arith 92 start'), ('-131112960', 'delta 92 start'),
        ('8293601280', '91 start'), ('8157057024-8293601280=-136544256', 'arith 91 start'), ('-136544256', 'delta 91 start'),
        ('8227926016', 'TMPIMAGE100 probe'), ('8157057024-8227926016=-70868992', 'arith TMPIMAGE100 probe'), ('-70868992', 'delta TMPIMAGE100 probe'),
        ('8211337216', 'TMPIMAGE102 probe'), ('8157057024-8211337216=-54280192', 'arith TMPIMAGE102 probe'), ('-54280192', 'delta TMPIMAGE102 probe'),
        ('8185745408', 'TMPIMAGE107 probe'), ('8157057024-8185745408=-28688384', 'arith TMPIMAGE107 probe'), ('-28688384', 'delta TMPIMAGE107 probe'),
        ('7441920000', 'gate'), ('8157057024-7441920000=715137024', 'arith gate'), ('715137024', 'gate margin'), ('PASS', 'gate PASS'),
        ('8156082176', 'end DF'), ('-974848', 'end delta'), ('8156082176-8157057024=-974848', 'end arith'),
        ('714162176', 'end margin'), ('8156082176-7441920000=714162176', 'end arith gate'),
        ('8156082176-8159399936=-3317760', 'end vs 110 start'), ('8156082176-8158867456=-2785280', 'end vs 110 end'),
        ('single snapshots not growth evidence', 'volatility'),
        ('356787644', 'mu du'), ('356787644-356787644=0', 'mu du arith'), ('1564672', 'size'),
        ('5b82dc20', 'fd12 sha token'), ('5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15', 'fd12 sha full'),
        ('10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d', 'r09rev sha'),
        ('IMG_COUNT 15', 'IMG_COUNT'), ('FEEDS_COUNT 2', 'FEEDS_COUNT'),
        ('mu_basecore-8f10084c -> mu_basecore-89034cbb', 'symlink token'),
        ('Mu-a71-boot-r09rev.img` PRESENT', 'r09rev PRESENT'),
        ('Mu-a71-boot12.img` PRESENT', 'boot12 PRESENT'),
        ('Mu-a71-boot12-fd12.img` PRESENT', 'fd12 PRESENT'),
        ('TMPIMAGE112-AUDIT.md` PRESENT', 'TMPIMAGE112 PRESENT'),
        ('TMPIMAGE111-AUDIT.md` PRESENT', 'TMPIMAGE111 PRESENT'),
        ('TMPIMAGE110-AUDIT.md` PRESENT', 'TMPIMAGE110 PRESENT'),
        ('STATUS95-AUDIT.md` PRESENT', 'STATUS95 PRESENT'),
        ('STATUS94-AUDIT.md` PRESENT', 'STATUS94 PRESENT'),
        ('STATUS93-AUDIT.md` PRESENT', 'STATUS93 PRESENT'),
        ('ASSETS110-AUDIT.md` PRESENT', 'ASSETS110 PRESENT'),
        ('ASSETS109-AUDIT.md` PRESENT', 'ASSETS109 PRESENT'),
        ('ASSETS108-AUDIT.md` PRESENT', 'ASSETS108 PRESENT'),
        ('ASSETS107-AUDIT.md` PRESENT', 'ASSETS107 PRESENT'),
        ('PUSH190-AUDIT.md` ABSENT', 'PUSH190 ABSENT'),
        ('PUSH189-AUDIT.md` ABSENT', 'PUSH189 ABSENT'),
        ('PUSH188-AUDIT.md` PRESENT', 'PUSH188 PRESENT'),
        ('PUSH187-AUDIT.md` PRESENT', 'PUSH187 PRESENT'),
        ('PUSH186-AUDIT.md` PRESENT', 'PUSH186 PRESENT'),
        ('PUSH185-AUDIT.md` PRESENT', 'PUSH185 PRESENT'),
        ('PUSH184-AUDIT.md` PRESENT', 'PUSH184 PRESENT'),
        ('HEALTH121-AUDIT.md` PRESENT', 'HEALTH121 PRESENT'),
        ('HEALTH120-AUDIT.md` PRESENT', 'HEALTH120 PRESENT'),
        ('HEALTH119-AUDIT.md` PRESENT', 'HEALTH119 PRESENT'),
        ('HEALTH118-AUDIT.md` PRESENT', 'HEALTH118 PRESENT'),
        ('HEALTH117-AUDIT.md` PRESENT', 'HEALTH117 PRESENT'),
        ('HEALTH116-AUDIT.md` PRESENT', 'HEALTH116 PRESENT'),
        ('RELEASE92-AUDIT.md` PRESENT', 'RELEASE92 PRESENT'),
        ('RELEASE91-AUDIT.md` PRESENT', 'RELEASE91 PRESENT'),
        ('RELEASE90-AUDIT.md` PRESENT', 'RELEASE90 PRESENT'),
        ('RELEASE89-AUDIT.md` PRESENT', 'RELEASE89 PRESENT'),
        ('RELEASE88-AUDIT.md` PRESENT', 'RELEASE88 PRESENT'),
        ('RELEASE87-AUDIT.md` PRESENT', 'RELEASE87 PRESENT'),
        ('1366644356', 'HOLD reclaim'),
        ('2026-12-12T20:26:37+02:00', 'fd10 crossing'), ('2026-12-12T21:56:52+02:00', 'drivers2 crossing'), ('2026-12-12T20:26:51+02:00', 'pack10 crossing'),
        ('14.991', 'hours 104 fd10'), ('16.495', 'hours 104 drivers2'), ('14.995', 'hours 104 pack10'),
        ('14.946', 'hours 105 fd10'), ('16.451', 'hours 105 drivers2'), ('14.95', 'hours 105 pack10'),
        ('14.918', 'hours 106 fd10'), ('16.422', 'hours 106 drivers2'), ('14.922', 'hours 106 pack10'),
        ('14.912', 'hours tmp107 fd10'), ('16.416', 'hours tmp107 drivers2'), ('14.916', 'hours tmp107 pack10'),
        ('14.894', 'hours 107 fd10'), ('16.399', 'hours 107 drivers2'), ('14.898', 'hours 107 pack10'),
        ('14.863', 'hours 108 fd10'), ('16.367', 'hours 108 drivers2'), ('14.866', 'hours 108 pack10'),
        ('14.843', 'hours 109 fd10'), ('16.347', 'hours 109 drivers2'), ('14.847', 'hours 109 pack10'),
        ('14.812', 'hours 110 fd10'), ('16.316', 'hours 110 drivers2'), ('14.816', 'hours 110 pack10'),
        ('14.764', 'hours now fd10'), ('16.268', 'hours now drivers2'), ('14.768', 'hours now pack10'),
        ('STALE_CANDIDATE_COUNT 0', 'stale-0'), ('depth1_file_sum=16173', 'fd10 depth1'), ('depth1_file_sum=0', 'depth1 zero'),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH188 may land)")
    for sib in ["TMPIMAGE112-AUDIT.md","TMPIMAGE111-AUDIT.md","TMPIMAGE110-AUDIT.md","STATUS95-AUDIT.md","STATUS94-AUDIT.md","STATUS93-AUDIT.md","ASSETS110-AUDIT.md","ASSETS109-AUDIT.md","ASSETS108-AUDIT.md","ASSETS107-AUDIT.md","PUSH190-AUDIT.md","PUSH189-AUDIT.md","PUSH188-AUDIT.md","PUSH187-AUDIT.md","PUSH186-AUDIT.md","PUSH185-AUDIT.md","PUSH184-AUDIT.md","HEALTH121-AUDIT.md","HEALTH120-AUDIT.md","HEALTH119-AUDIT.md","HEALTH118-AUDIT.md","HEALTH117-AUDIT.md","HEALTH116-AUDIT.md","HEALTH115-AUDIT.md","RELEASE92-AUDIT.md","RELEASE91-AUDIT.md","RELEASE90-AUDIT.md","RELEASE89-AUDIT.md","RELEASE88-AUDIT.md","RELEASE87-AUDIT.md"]:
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
    check("ASSETS111-AUDIT.md present", AUDIT.is_file())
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
