#!/usr/bin/env python3
"""ASSETS117 snapshot tokens: df deltas/gate vs ASSETS116, img census 15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD 4eb0bd03 parent 97793941 grandparent 010b8177 (PUSH192 may land). Stdlib only. No hashing, no walks/du; out/ listdir+stat only. --seed: flip df token in tmp audit copy under tmp/phase-assets117/ -> FAIL rc1."""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS117-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets117"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
EXPECTED_IMGS = {"Mu-a71-boot-bisect.img", "Mu-a71-boot-memmaprev.img", "Mu-a71-boot-pristine.img", "Mu-a71-boot-r08rev.img", "Mu-a71-boot-r09rev.img", "Mu-a71-boot-r11rev.img", "Mu-a71-boot-seclog.img", "Mu-a71-boot.img", "Mu-a71-boot10.img", "Mu-a71-boot11.img", "Mu-a71-boot12-fd12.img", "Mu-a71-boot12.img", "Mu-a71-boot9.img", "a71-esp-rehearsal.img", "a71-winpe.img"}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF = 8114003968
DF_END = 8113778688
DF_TOKEN = "DF_FREE 8114003968"
DF_FLIPPED = "DF_FREE 8114003969"
BASES = [("116 start",8120250368,678330368),("116 end",8120197120,678277120),("115 start",8129691648,687771648),("115 end",8124850176,682930176),("114 start",8134885376,692965376),("114 end",8134713344,692793344),("113 start",8144498688,702578688),("113 end",8144228352,702308352),("112 start",8146513920,704593920),("112 end",8146345984,704425984),("111 start",8157057024,715137024),("111 end",8156082176,714162176),("110 start",8159399936,717479936),("110 end",8158867456,716947456),("109 start",8168980480,727060480),("109 end",8172650496,730730496),("108 start",8174690304,732770304),("108 end",8174174208,732254208),("107 start",8180285440,738365440),("107 end",8178036736,736116736),("106 start",8189480960,747560960),("106 end",8188452864,746532864),("105 start",8192868352,750948352),("105 end",8195878912,753958912),("104 start",8200982528,759062528),("104 end",8192176128,750256128),("103 start",8207802368,765882368),("103 end",8206319616,764399616),("102 start",8214323200,772403200),("102 end",8214110208,772190208),("101 start",8226762752,784842752),("101 end",8224411648,782491648),("100 start",8238333952,796413952),("100 end",8232910848,790990848),("99 start",8245518336,803598336),("99 end",8241876992,799956992),("98 start",8247971840,806051840),("98 end",8245596160,803676160),("97 start",8225357824,783437824),("97 end",8256729088,814809088),("96 start",8269012992,827092992),("96 end",8262897664,820977664),("95 start",8267870208,825950208),("95 end",8267149312,825229312),("94 start",8272089088,830169088),("94 end",8271847424,829927424),("93 start",8273739776,831819776),("93 end",8273690624,831770624),("92 start",8288169984,846249984),("92 end",8288092160,846172160),("91 start",8293601280,851681280),("91 end",8260710400,818790400),("TMPIMAGE100 probe",8227926016,786006016),("TMPIMAGE102 probe",8211337216,769417216),("TMPIMAGE107 probe",8185745408,743825408)]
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
        ('DF_FREE 8114003968', 'df token as found'),
        ('4eb0bd0302050585f76168a26bdf5b7940336770', '4eb0bd03 full HEAD'),
        ('4eb0bd03', '4eb0bd03 token'), ('4eb0bd0', '4eb0bd0 token'),
        ('PUSH196 may land', 'PUSH196 may land'),
        ('977939417929662d845c80a97eacc12ce922d913', '97793941 full HEAD'),
        ('97793941', '97793941 token'), ('9779394', '9779394 token'),
        ('010b8177d0ba24b3c1a23accaa5e1540a7774f51', '010b8177 full parent'),
        ('010b8177', '010b8177 token'), ('010b817', '010b817 token'),
        ('bab4323c', 'bab4323c token'),
        ('734e6ab1271e2e0bb0a49171027612666fdbaa8d', '734e6ab1 full HEAD'),
        ('734e6ab1', '734e6ab1 token'), ('734e6ab', '734e6ab token'),
        ('bab4323c622dc8e8413d3308c8aab2bbf9b2e344', 'bab4323c full parent'),
        ('bab4323c', 'bab4323c token'), ('bab4323', 'bab4323 token'),
        ('d89975f1b3abdb7c7eabf63c33137f122be85991', 'd89975f1 full grandparent'),
        ('d89975f1', 'd89975f1 token'), ('d89975f', 'd89975f token'),
        ('6ba012e9a1378bd96f3a83325801fcd8ab7e1f35', '6ba012e9 full'),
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
        ('PUSH195 may land', 'PUSH195 may land'), ('PUSH194 may land', 'PUSH194 may land'), ('PUSH193 may land', 'PUSH193 may land'), ('PUSH192 may land', 'PUSH192 may land'), ('PUSH191 may land', 'PUSH191 may land'), ('PUSH190 may land', 'PUSH190 may land'), ('PUSH189 may land', 'PUSH189 may land'), ('PUSH188 may land', 'PUSH188 may land'), ('PUSH187 may land', 'PUSH187 may land'),
        ('PUSH186 may land', 'PUSH186 may land'), ('PUSH185 may land', 'PUSH185 may land'),
        ('PUSH184 may land', 'PUSH184 may land'),
        ('7441920000', 'gate'), ('8114003968-7441920000=672083968', 'arith gate'), ('672083968', 'gate margin'), ('PASS', 'gate PASS'),
        ('8113778688', 'end DF'), ('-225280', 'end delta'), ('8113778688-8114003968=-225280', 'end arith'),
        ('671858688', 'end margin'), ('8113778688-7441920000=671858688', 'end arith gate'), ('8113778688-8129691648=-15912960', 'end vs 115 start'), ('8113778688-8124850176=-11071488', 'end vs 115 end'),
        ('8113778688-8134885376=-21106688', 'end vs 114 start'), ('8113778688-8134713344=-20934656', 'end vs 114 end'),
        ('single snapshots not growth evidence', 'volatility'),
        ('356787644', 'mu du'), ('356787644-356787644=0', 'mu du arith'), ('1564672', 'size'),
        ('5b82dc20', 'fd12 sha token'), ('5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15', 'fd12 sha full'),
        ('10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d', 'r09rev sha'),
        ('IMG_COUNT 15', 'IMG_COUNT'), ('FEEDS_COUNT 2', 'FEEDS_COUNT'),
        ('mu_basecore-8f10084c -> mu_basecore-89034cbb', 'symlink token'),
        ('Mu-a71-boot-r09rev.img` PRESENT', 'r09rev PRESENT'),
        ('Mu-a71-boot12.img` PRESENT', 'boot12 PRESENT'),
        ('Mu-a71-boot12-fd12.img` PRESENT', 'fd12 PRESENT'),
        ('TMPIMAGE118-AUDIT.md` PRESENT', 'TMPIMAGE118 PRESENT'), ('TMPIMAGE117-AUDIT.md` PRESENT', 'TMPIMAGE117 PRESENT'), ('TMPIMAGE116-AUDIT.md` PRESENT', 'TMPIMAGE116 PRESENT'),
        ('TMPIMAGE115-AUDIT.md` PRESENT', 'TMPIMAGE115 PRESENT'),
        ('TMPIMAGE114-AUDIT.md` PRESENT', 'TMPIMAGE114 PRESENT'),
        ('TMPIMAGE113-AUDIT.md` PRESENT', 'TMPIMAGE113 PRESENT'),
        ('TMPIMAGE112-AUDIT.md` PRESENT', 'TMPIMAGE112 PRESENT'),
        ('TMPIMAGE111-AUDIT.md` PRESENT', 'TMPIMAGE111 PRESENT'),
        ('STATUS99-AUDIT.md` PRESENT', 'STATUS99 PRESENT'),
        ('STATUS98-AUDIT.md` PRESENT', 'STATUS98 PRESENT'),
        ('STATUS97-AUDIT.md` PRESENT', 'STATUS97 PRESENT'),
        ('STATUS96-AUDIT.md` PRESENT', 'STATUS96 PRESENT'),
        ('STATUS95-AUDIT.md` PRESENT', 'STATUS95 PRESENT'),
        ('STATUS94-AUDIT.md` PRESENT', 'STATUS94 PRESENT'),
        ('ASSETS113-AUDIT.md` PRESENT', 'ASSETS113 PRESENT'),
        ('ASSETS112-AUDIT.md` PRESENT', 'ASSETS112 PRESENT'),
        ('ASSETS111-AUDIT.md` PRESENT', 'ASSETS111 PRESENT'),
        ('ASSETS110-AUDIT.md` PRESENT', 'ASSETS110 PRESENT'),
        ('ASSETS109-AUDIT.md` PRESENT', 'ASSETS109 PRESENT'),
        ('ASSETS108-AUDIT.md` PRESENT', 'ASSETS108 PRESENT'),
        ('PUSH195-AUDIT.md` ABSENT', 'PUSH195 ABSENT'), ('PUSH193-AUDIT.md` ABSENT', 'PUSH193 ABSENT'),
        ('PUSH192-AUDIT.md` PRESENT', 'PUSH192 PRESENT'), ('PUSH196-AUDIT.md` ABSENT', 'PUSH196 ABSENT'),
        ('PUSH191-AUDIT.md` PRESENT', 'PUSH191 PRESENT'),
        ('PUSH190-AUDIT.md` PRESENT', 'PUSH190 PRESENT'),
        ('PUSH189-AUDIT.md` PRESENT', 'PUSH189 PRESENT'),
        ('PUSH188-AUDIT.md` PRESENT', 'PUSH188 PRESENT'),
        ('PUSH187-AUDIT.md` PRESENT', 'PUSH187 PRESENT'),
        ('PUSH186-AUDIT.md` PRESENT', 'PUSH186 PRESENT'),
        ('PUSH185-AUDIT.md` PRESENT', 'PUSH185 PRESENT'),
        ('HEALTH130-AUDIT.md` ABSENT', 'HEALTH130 ABSENT'), ('HEALTH129-AUDIT.md` PRESENT', 'HEALTH129 PRESENT'), ('HEALTH128-AUDIT.md` PRESENT', 'HEALTH128 PRESENT'), ('HEALTH125-AUDIT.md` PRESENT', 'HEALTH125 PRESENT'),
        ('HEALTH124-AUDIT.md` PRESENT', 'HEALTH124 PRESENT'),
        ('HEALTH123-AUDIT.md` PRESENT', 'HEALTH123 PRESENT'),
        ('HEALTH122-AUDIT.md` PRESENT', 'HEALTH122 PRESENT'),
        ('HEALTH121-AUDIT.md` PRESENT', 'HEALTH121 PRESENT'),
        ('HEALTH120-AUDIT.md` PRESENT', 'HEALTH120 PRESENT'),
        ('HEALTH119-AUDIT.md` PRESENT', 'HEALTH119 PRESENT'),
        ('HEALTH118-AUDIT.md` PRESENT', 'HEALTH118 PRESENT'),
        ('HEALTH117-AUDIT.md` PRESENT', 'HEALTH117 PRESENT'),
        ('RELEASE98-AUDIT.md` PRESENT', 'RELEASE98 PRESENT'), ('ASSETS116-AUDIT.md` PRESENT', 'ASSETS116 PRESENT'), ('TMPIMAGE119-AUDIT.md` ABSENT', 'TMPIMAGE119 ABSENT'), ('RELEASE97-AUDIT.md` PRESENT', 'RELEASE97 PRESENT'), ('RELEASE95-AUDIT.md` PRESENT', 'RELEASE95 PRESENT'),
        ('RELEASE94-AUDIT.md` PRESENT', 'RELEASE94 PRESENT'),
        ('RELEASE93-AUDIT.md` PRESENT', 'RELEASE93 PRESENT'),
        ('RELEASE92-AUDIT.md` PRESENT', 'RELEASE92 PRESENT'),
        ('RELEASE91-AUDIT.md` PRESENT', 'RELEASE91 PRESENT'),
        ('RELEASE90-AUDIT.md` PRESENT', 'RELEASE90 PRESENT'),
        ('RELEASE89-AUDIT.md` PRESENT', 'RELEASE89 PRESENT'),
        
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
        ('14.764', 'hours 111 fd10'), ('16.268', 'hours 111 drivers2'), ('14.768', 'hours 111 pack10'),
        ('14.732', 'hours 112 fd10'), ('16.236', 'hours 112 drivers2'), ('14.735', 'hours 112 pack10'),
        ('14.743', 'hours tmp114 fd10'), ('16.247', 'hours tmp114 drivers2'), ('14.747', 'hours tmp114 pack10'),
        ('14.698', 'hours 113 fd10'), ('16.202', 'hours 113 drivers2'), ('14.702', 'hours 113 pack10'),
        ('14.602', 'hours now fd10'), ('16.106', 'hours now drivers2'), ('14.606', 'hours now pack10'),
        ('STATUS101-AUDIT.md` PRESENT', 'STATUS101 PRESENT'),
        ('STATUS100-AUDIT.md` PRESENT', 'STATUS100 PRESENT'),
        ('ASSETS114-AUDIT.md` PRESENT', 'ASSETS114 PRESENT'),
        ('PUSH194-AUDIT.md` ABSENT', 'PUSH194 ABSENT'),
        ('HEALTH127-AUDIT.md` PRESENT', 'HEALTH127 PRESENT'),
        ('HEALTH126-AUDIT.md` PRESENT', 'HEALTH126 PRESENT'),
        ('RELEASE96-AUDIT.md` PRESENT', 'RELEASE96 PRESENT'),
        ('14.574', 'hours 115 fd10'), ('16.078', 'hours 115 drivers2'), ('14.578', 'hours 115 pack10'), ('14.528', 'hours 116 fd10'), ('16.032', 'hours 116 drivers2'), ('14.532', 'hours 116 pack10'), ('14.496', 'hours now fd10'), ('16.0', 'hours now drivers2'), ('14.499', 'hours now pack10'),
        ('STALE_CANDIDATE_COUNT 0', 'stale-0'), ('depth1_file_sum=16173', 'fd10 depth1'), ('depth1_file_sum=0', 'depth1 zero'),
    ]
    for label, base, margin in BASES:
        pairs.append((str(base), f'{label} baseline'))
        pairs.append((f'{DF}-{base}={DF-base}', f'arith {label}'))
        pairs.append((str(DF-base), f'delta {label}'))
        pairs.append((str(margin), f'{label} margin'))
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH192 may land)")
    for sib in ["TMPIMAGE119-AUDIT.md","ASSETS116-AUDIT.md","PUSH196-AUDIT.md","HEALTH130-AUDIT.md","RELEASE98-AUDIT.md","TMPIMAGE118-AUDIT.md","STATUS101-AUDIT.md","ASSETS115-AUDIT.md","PUSH195-AUDIT.md","HEALTH129-AUDIT.md","HEALTH128-AUDIT.md","RELEASE98-AUDIT.md","TMPIMAGE117-AUDIT.md","STATUS100-AUDIT.md","ASSETS114-AUDIT.md","PUSH194-AUDIT.md","HEALTH127-AUDIT.md","HEALTH126-AUDIT.md","RELEASE96-AUDIT.md","TMPIMAGE116-AUDIT.md","TMPIMAGE115-AUDIT.md","TMPIMAGE114-AUDIT.md","TMPIMAGE113-AUDIT.md","TMPIMAGE112-AUDIT.md","TMPIMAGE111-AUDIT.md","STATUS99-AUDIT.md","STATUS98-AUDIT.md","STATUS97-AUDIT.md","STATUS96-AUDIT.md","STATUS95-AUDIT.md","STATUS94-AUDIT.md","ASSETS113-AUDIT.md","ASSETS112-AUDIT.md","ASSETS111-AUDIT.md","ASSETS110-AUDIT.md","ASSETS109-AUDIT.md","ASSETS108-AUDIT.md","PUSH193-AUDIT.md","PUSH192-AUDIT.md","PUSH191-AUDIT.md","PUSH190-AUDIT.md","PUSH189-AUDIT.md","PUSH188-AUDIT.md","PUSH187-AUDIT.md","PUSH186-AUDIT.md","PUSH185-AUDIT.md","HEALTH125-AUDIT.md","HEALTH124-AUDIT.md","HEALTH123-AUDIT.md","HEALTH122-AUDIT.md","HEALTH121-AUDIT.md","HEALTH120-AUDIT.md","HEALTH119-AUDIT.md","HEALTH118-AUDIT.md","HEALTH117-AUDIT.md","RELEASE95-AUDIT.md","RELEASE94-AUDIT.md","RELEASE93-AUDIT.md","RELEASE92-AUDIT.md","RELEASE91-AUDIT.md","RELEASE90-AUDIT.md","RELEASE89-AUDIT.md","RELEASE88-AUDIT.md"]:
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
    check("ASSETS117-AUDIT.md present", AUDIT.is_file())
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
