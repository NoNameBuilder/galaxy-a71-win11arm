#!/usr/bin/env python3
"""ASSETS122 snapshot tokens: df deltas/gate vs ASSETS121, img census 15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD 2833b38d parent afac6fd4 (PUSH196 may land). Stdlib only. No hashing, no walks/du; out/ listdir+stat only. --seed: flip df token in tmp audit copy under tmp/phase-assets122/ -> FAIL rc1."""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS122-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets122"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
EXPECTED_IMGS = {'a71-winpe.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot10.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r11rev.img', 'a71-esp-rehearsal.img', 'Mu-a71-boot.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot11.img', 'Mu-a71-boot9.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot12.img', 'Mu-a71-boot-bisect.img'}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF = 8083636224
DF_END = 8082812928
DF_TOKEN = "DF_FREE 8083636224"
DF_FLIPPED = "DF_FREE 8083636225"
BASES = [('121 start', 8090972160, 649052160), ('121 end', 8092643328, 650723328), ('120 start', 8099696640, 657776640), ('120 end', 8097738752, 655818752), ('TMPIMAGE123 probe', 8096612352, 654692352), ('119 start', 8107913216, 665993216), ('119 end', 8107454464, 665534464), ('TMPIMAGE122 probe', 8106909696, 664989696), ('118 start', 8110493696, 668573696), ('118 end', 8109654016, 667734016), ('117 start', 8114003968, 672083968), ('117 end', 8113778688, 671858688), ('116 start', 8120250368, 678330368), ('116 end', 8120197120, 678277120), ('115 start', 8129691648, 687771648), ('115 end', 8124850176, 682930176), ('114 start', 8134885376, 692965376), ('114 end', 8134713344, 692793344), ('113 start', 8144498688, 702578688), ('113 end', 8144228352, 702308352), ('112 start', 8146513920, 704593920), ('112 end', 8146345984, 704425984), ('111 start', 8157057024, 715137024), ('111 end', 8156082176, 714162176), ('110 start', 8159399936, 717479936), ('110 end', 8158867456, 716947456), ('109 start', 8168980480, 727060480), ('109 end', 8172650496, 730730496), ('108 start', 8174690304, 732770304), ('108 end', 8174174208, 732254208), ('107 start', 8180285440, 738365440), ('107 end', 8178036736, 736116736), ('106 start', 8189480960, 747560960), ('106 end', 8188452864, 746532864), ('105 start', 8192868352, 750948352), ('105 end', 8195878912, 753958912), ('104 start', 8200982528, 759062528), ('104 end', 8192176128, 750256128), ('103 start', 8207802368, 765882368), ('103 end', 8206319616, 764399616), ('102 start', 8214323200, 772403200), ('102 end', 8214110208, 772190208), ('101 start', 8226762752, 784842752), ('101 end', 8224411648, 782491648), ('100 start', 8238333952, 796413952), ('100 end', 8232910848, 790990848), ('99 start', 8245518336, 803598336), ('99 end', 8241876992, 799956992), ('98 start', 8247971840, 806051840), ('98 end', 8245596160, 803676160), ('97 start', 8225357824, 783437824), ('97 end', 8256729088, 814809088), ('96 start', 8269012992, 827092992), ('96 end', 8262897664, 820977664), ('95 start', 8267870208, 825950208), ('95 end', 8267149312, 825229312), ('94 start', 8272089088, 830169088), ('94 end', 8271847424, 829927424), ('93 start', 8273739776, 831819776), ('93 end', 8273690624, 831770624), ('92 start', 8288169984, 846249984), ('92 end', 8288092160, 846172160), ('91 start', 8293601280, 851681280), ('91 end', 8260710400, 818790400), ('TMPIMAGE100 probe', 8227926016, 786006016), ('TMPIMAGE102 probe', 8211337216, 769417216), ('TMPIMAGE107 probe', 8185745408, 743825408)]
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
        ('DF_FREE 8083636224','df token as found'),
        ('2833b38d51106d1894d5cb548f5fa50b9e0f9c24','2833b38d full HEAD'),
        ('2833b38d','2833b38d token'),
        ('2833b38','2833b38 token'),
        ('afac6fd4f94dd2ead073879c58c213d6e3fff67b','afac6fd4 full HEAD'),
        ('afac6fd4','afac6fd4 token'),
        ('afac6fd','afac6fd token'),
        ('67566c6d297be3c4ddb700d1294692d533bcf411','67566c6d full HEAD'),
        ('67566c6d','67566c6d token'),
        ('67566c6','67566c6 token'),
        ('4eb0bd0302050585f76168a26bdf5b7940336770','4eb0bd03 full HEAD'),
        ('4eb0bd03','4eb0bd03 token'),
        ('4eb0bd0','4eb0bd0 token'),
        ('977939417929662d845c80a97eacc12ce922d913','97793941 full HEAD'),
        ('97793941','97793941 token'),
        ('9779394','9779394 token'),
        ('010b8177d0ba24b3c1a23accaa5e1540a7774f51','010b8177 full HEAD'),
        ('010b8177','010b8177 token'),
        ('010b817','010b817 token'),
        ('734e6ab1271e2e0bb0a49171027612666fdbaa8d','734e6ab1 full HEAD'),
        ('734e6ab1','734e6ab1 token'),
        ('734e6ab','734e6ab token'),
        ('bab4323c622dc8e8413d3308c8aab2bbf9b2e344','bab4323c full HEAD'),
        ('bab4323c','bab4323c token'),
        ('bab4323','bab4323 token'),
        ('d89975f1b3abdb7c7eabf63c33137f122be85991','d89975f1 full HEAD'),
        ('d89975f1','d89975f1 token'),
        ('d89975f','d89975f token'),
        ('6ba012e9a1378bd96f3a83325801fcd8ab7e1f35','6ba012e9 full HEAD'),
        ('6ba012e9','6ba012e9 token'),
        ('6ba012e','6ba012e token'),
        ('fd10e1ea54a120cda0bdddc00d653707e3d911b4','fd10e1ea full HEAD'),
        ('fd10e1ea','fd10e1ea token'),
        ('fd10e1e','fd10e1e token'),
        ('f126b665e9719c4106ae0d35727b0cf772b92724','f126b665 full HEAD'),
        ('f126b665','f126b665 token'),
        ('f126b66','f126b66 token'),
        ('81a61ef697866bde912abf4cabe3df993bfe2d26','81a61ef6 full HEAD'),
        ('81a61ef6','81a61ef6 token'),
        ('81a61ef','81a61ef token'),
        ('c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2','c10d4bc4 full HEAD'),
        ('c10d4bc4','c10d4bc4 token'),
        ('c10d4bc','c10d4bc token'),
        ('de3948362bd730439c2c831342b6714c22606d04','de394836 full HEAD'),
        ('de394836','de394836 token'),
        ('de39483','de39483 token'),
        ('7441920000','gate'),
        ('8083636224-7441920000=641716224','arith gate'),
        ('641716224','gate margin'),
        ('PASS','gate PASS'),
        ('8082812928','end DF'),
        ('-823296','end delta'),
        ('8082812928-8083636224=-823296','end arith'),
        ('640892928','end margin'),
        ('8082812928-7441920000=640892928','end arith gate'),
        ('8082812928-8090972160=-8159232','end vs 121 start'),
        ('8082812928-8092643328=-9830400','end vs 121 end'),
        ('8082812928-8099696640=-16883712','end vs 120 start'),
        ('8082812928-8097738752=-14925824','end vs 120 end'),
        ('8082812928-8096612352=-13799424','end vs TMPIMAGE123 probe'),
        ('8082812928-8107913216=-25100288','end vs 119 start'),
        ('8082812928-8107454464=-24641536','end vs 119 end'),
        ('single snapshots not growth evidence','volatility'),
        ('356787644','mu du'),
        ('356787644-356787644=0','mu du arith'),
        ('1564672','size'),
        ('5b82dc20','fd12 sha token'),
        ('5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15','fd12 sha full'),
        ('10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d','r09rev sha'),
        ('IMG_COUNT 15','IMG_COUNT'),
        ('FEEDS_COUNT 2','FEEDS_COUNT'),
        ('mu_basecore-8f10084c -> mu_basecore-89034cbb','symlink token'),
        ('Mu-a71-boot-r09rev.img` PRESENT','r09rev PRESENT'),
        ('Mu-a71-boot12.img` PRESENT','boot12 PRESENT'),
        ('Mu-a71-boot12-fd12.img` PRESENT','fd12 PRESENT'),
        ('1366644356','HOLD reclaim'),
        ('2026-12-12T20:26:37+02:00','fd10 crossing'),
        ('2026-12-12T21:56:52+02:00','drivers2 crossing'),
        ('2026-12-12T20:26:51+02:00','pack10 crossing'),
        ('STALE_CANDIDATE_COUNT 0','stale-0'),
        ('depth1_file_sum=16173','fd10 depth1'),
        ('depth1_file_sum=0','depth1 zero'),
        ('PUSH201 may land','PUSH201 may land'),
        ('PUSH200 may land','PUSH200 may land'),
        ('PUSH199 may land','PUSH199 may land'),
        ('PUSH198 may land','PUSH198 may land'),
        ('PUSH197 may land','PUSH197 may land'),
        ('PUSH196 may land','PUSH196 may land'),
        ('PUSH195 may land','PUSH195 may land'),
        ('PUSH194 may land','PUSH194 may land'),
        ('PUSH193 may land','PUSH193 may land'),
        ('PUSH192 may land','PUSH192 may land'),
        ('PUSH191 may land','PUSH191 may land'),
        ('PUSH190 may land','PUSH190 may land'),
        ('PUSH189 may land','PUSH189 may land'),
        ('PUSH188 may land','PUSH188 may land'),
        ('PUSH187 may land','PUSH187 may land'),
        ('PUSH186 may land','PUSH186 may land'),
        ('PUSH185 may land','PUSH185 may land'),
        ('PUSH184 may land','PUSH184 may land'),
        ('TMPIMAGE125-AUDIT.md` ABSENT','TMPIMAGE125-AUDIT.md ABSENT'),
        ('TMPIMAGE124-AUDIT.md` PRESENT','TMPIMAGE124-AUDIT.md PRESENT'),
        ('TMPIMAGE123-AUDIT.md` PRESENT','TMPIMAGE123-AUDIT.md PRESENT'),
        ('TMPIMAGE122-AUDIT.md` PRESENT','TMPIMAGE122-AUDIT.md PRESENT'),
        ('TMPIMAGE121-AUDIT.md` PRESENT','TMPIMAGE121-AUDIT.md PRESENT'),
        ('TMPIMAGE120-AUDIT.md` PRESENT','TMPIMAGE120-AUDIT.md PRESENT'),
        ('TMPIMAGE119-AUDIT.md` PRESENT','TMPIMAGE119-AUDIT.md PRESENT'),
        ('TMPIMAGE118-AUDIT.md` PRESENT','TMPIMAGE118-AUDIT.md PRESENT'),
        ('TMPIMAGE117-AUDIT.md` PRESENT','TMPIMAGE117-AUDIT.md PRESENT'),
        ('TMPIMAGE116-AUDIT.md` PRESENT','TMPIMAGE116-AUDIT.md PRESENT'),
        ('TMPIMAGE115-AUDIT.md` PRESENT','TMPIMAGE115-AUDIT.md PRESENT'),
        ('TMPIMAGE114-AUDIT.md` PRESENT','TMPIMAGE114-AUDIT.md PRESENT'),
        ('TMPIMAGE113-AUDIT.md` PRESENT','TMPIMAGE113-AUDIT.md PRESENT'),
        ('TMPIMAGE112-AUDIT.md` PRESENT','TMPIMAGE112-AUDIT.md PRESENT'),
        ('STATUS105-AUDIT.md` ABSENT','STATUS105-AUDIT.md ABSENT'),
        ('STATUS104-AUDIT.md` PRESENT','STATUS104-AUDIT.md PRESENT'),
        ('STATUS103-AUDIT.md` PRESENT','STATUS103-AUDIT.md PRESENT'),
        ('STATUS102-AUDIT.md` PRESENT','STATUS102-AUDIT.md PRESENT'),
        ('STATUS101-AUDIT.md` PRESENT','STATUS101-AUDIT.md PRESENT'),
        ('STATUS100-AUDIT.md` PRESENT','STATUS100-AUDIT.md PRESENT'),
        ('STATUS99-AUDIT.md` PRESENT','STATUS99-AUDIT.md PRESENT'),
        ('STATUS98-AUDIT.md` PRESENT','STATUS98-AUDIT.md PRESENT'),
        ('STATUS97-AUDIT.md` PRESENT','STATUS97-AUDIT.md PRESENT'),
        ('STATUS96-AUDIT.md` PRESENT','STATUS96-AUDIT.md PRESENT'),
        ('STATUS95-AUDIT.md` PRESENT','STATUS95-AUDIT.md PRESENT'),
        ('ASSETS121-AUDIT.md` PRESENT','ASSETS121-AUDIT.md PRESENT'),
        ('ASSETS120-AUDIT.md` PRESENT','ASSETS120-AUDIT.md PRESENT'),
        ('ASSETS119-AUDIT.md` PRESENT','ASSETS119-AUDIT.md PRESENT'),
        ('ASSETS118-AUDIT.md` PRESENT','ASSETS118-AUDIT.md PRESENT'),
        ('ASSETS117-AUDIT.md` PRESENT','ASSETS117-AUDIT.md PRESENT'),
        ('ASSETS116-AUDIT.md` PRESENT','ASSETS116-AUDIT.md PRESENT'),
        ('ASSETS115-AUDIT.md` PRESENT','ASSETS115-AUDIT.md PRESENT'),
        ('ASSETS114-AUDIT.md` PRESENT','ASSETS114-AUDIT.md PRESENT'),
        ('ASSETS113-AUDIT.md` PRESENT','ASSETS113-AUDIT.md PRESENT'),
        ('ASSETS112-AUDIT.md` PRESENT','ASSETS112-AUDIT.md PRESENT'),
        ('ASSETS111-AUDIT.md` PRESENT','ASSETS111-AUDIT.md PRESENT'),
        ('ASSETS110-AUDIT.md` PRESENT','ASSETS110-AUDIT.md PRESENT'),
        ('ASSETS109-AUDIT.md` PRESENT','ASSETS109-AUDIT.md PRESENT'),
        ('PUSH200-AUDIT.md` ABSENT','PUSH200-AUDIT.md ABSENT'),
        ('PUSH199-AUDIT.md` ABSENT','PUSH199-AUDIT.md ABSENT'),
        ('PUSH198-AUDIT.md` ABSENT','PUSH198-AUDIT.md ABSENT'),
        ('PUSH197-AUDIT.md` ABSENT','PUSH197-AUDIT.md ABSENT'),
        ('PUSH196-AUDIT.md` ABSENT','PUSH196-AUDIT.md ABSENT'),
        ('PUSH195-AUDIT.md` PRESENT','PUSH195-AUDIT.md PRESENT'),
        ('PUSH194-AUDIT.md` PRESENT','PUSH194-AUDIT.md PRESENT'),
        ('PUSH193-AUDIT.md` PRESENT','PUSH193-AUDIT.md PRESENT'),
        ('PUSH192-AUDIT.md` PRESENT','PUSH192-AUDIT.md PRESENT'),
        ('PUSH191-AUDIT.md` PRESENT','PUSH191-AUDIT.md PRESENT'),
        ('PUSH190-AUDIT.md` PRESENT','PUSH190-AUDIT.md PRESENT'),
        ('PUSH189-AUDIT.md` PRESENT','PUSH189-AUDIT.md PRESENT'),
        ('PUSH188-AUDIT.md` PRESENT','PUSH188-AUDIT.md PRESENT'),
        ('PUSH187-AUDIT.md` PRESENT','PUSH187-AUDIT.md PRESENT'),
        ('PUSH186-AUDIT.md` PRESENT','PUSH186-AUDIT.md PRESENT'),
        ('HEALTH134-AUDIT.md` ABSENT','HEALTH134-AUDIT.md ABSENT'),
        ('HEALTH133-AUDIT.md` ABSENT','HEALTH133-AUDIT.md ABSENT'),
        ('HEALTH132-AUDIT.md` ABSENT at start snapshot','HEALTH132-AUDIT.md ABSENT at start'),
        ('HEALTH132-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot','HEALTH132 start-absent end-present'),
        ('HEALTH131-AUDIT.md` PRESENT','HEALTH131-AUDIT.md PRESENT'),
        ('HEALTH130-AUDIT.md` PRESENT','HEALTH130-AUDIT.md PRESENT'),
        ('HEALTH129-AUDIT.md` PRESENT','HEALTH129-AUDIT.md PRESENT'),
        ('HEALTH128-AUDIT.md` PRESENT','HEALTH128-AUDIT.md PRESENT'),
        ('HEALTH127-AUDIT.md` PRESENT','HEALTH127-AUDIT.md PRESENT'),
        ('HEALTH126-AUDIT.md` PRESENT','HEALTH126-AUDIT.md PRESENT'),
        ('HEALTH125-AUDIT.md` PRESENT','HEALTH125-AUDIT.md PRESENT'),
        ('HEALTH124-AUDIT.md` PRESENT','HEALTH124-AUDIT.md PRESENT'),
        ('HEALTH123-AUDIT.md` PRESENT','HEALTH123-AUDIT.md PRESENT'),
        ('HEALTH122-AUDIT.md` PRESENT','HEALTH122-AUDIT.md PRESENT'),
        ('HEALTH121-AUDIT.md` PRESENT','HEALTH121-AUDIT.md PRESENT'),
        ('HEALTH120-AUDIT.md` PRESENT','HEALTH120-AUDIT.md PRESENT'),
        ('HEALTH119-AUDIT.md` PRESENT','HEALTH119-AUDIT.md PRESENT'),
        ('HEALTH118-AUDIT.md` PRESENT','HEALTH118-AUDIT.md PRESENT'),
        ('RELEASE102-AUDIT.md` PRESENT','RELEASE102-AUDIT.md PRESENT'),
        ('RELEASE101-AUDIT.md` PRESENT','RELEASE101-AUDIT.md PRESENT'),
        ('RELEASE100-AUDIT.md` PRESENT','RELEASE100-AUDIT.md PRESENT'),
        ('RELEASE99-AUDIT.md` PRESENT','RELEASE99-AUDIT.md PRESENT'),
        ('RELEASE98-AUDIT.md` PRESENT','RELEASE98-AUDIT.md PRESENT'),
        ('RELEASE97-AUDIT.md` PRESENT','RELEASE97-AUDIT.md PRESENT'),
        ('RELEASE96-AUDIT.md` PRESENT','RELEASE96-AUDIT.md PRESENT'),
        ('RELEASE95-AUDIT.md` PRESENT','RELEASE95-AUDIT.md PRESENT'),
        ('RELEASE94-AUDIT.md` PRESENT','RELEASE94-AUDIT.md PRESENT'),
        ('RELEASE93-AUDIT.md` PRESENT','RELEASE93-AUDIT.md PRESENT'),
        ('RELEASE92-AUDIT.md` PRESENT','RELEASE92-AUDIT.md PRESENT'),
        ('RELEASE91-AUDIT.md` PRESENT','RELEASE91-AUDIT.md PRESENT'),
        ('RELEASE90-AUDIT.md` PRESENT','RELEASE90-AUDIT.md PRESENT'),
        ('14.991','hours ASSETS104 start'),
        ('16.495','hours ASSETS104 start'),
        ('14.995','hours ASSETS104 start'),
        ('14.946','hours ASSETS105 start'),
        ('16.451','hours ASSETS105 start'),
        ('14.95','hours ASSETS105 start'),
        ('14.918','hours ASSETS106 start'),
        ('16.422','hours ASSETS106 start'),
        ('14.922','hours ASSETS106 start'),
        ('14.912','hours TMPIMAGE107 probe'),
        ('16.416','hours TMPIMAGE107 probe'),
        ('14.916','hours TMPIMAGE107 probe'),
        ('14.894','hours ASSETS107 start'),
        ('16.399','hours ASSETS107 start'),
        ('14.898','hours ASSETS107 start'),
        ('14.863','hours ASSETS108 start'),
        ('16.367','hours ASSETS108 start'),
        ('14.866','hours ASSETS108 start'),
        ('14.843','hours ASSETS109 start'),
        ('16.347','hours ASSETS109 start'),
        ('14.847','hours ASSETS109 start'),
        ('14.812','hours ASSETS110 start'),
        ('16.316','hours ASSETS110 start'),
        ('14.816','hours ASSETS110 start'),
        ('14.764','hours ASSETS111 start'),
        ('16.268','hours ASSETS111 start'),
        ('14.768','hours ASSETS111 start'),
        ('14.732','hours ASSETS112 start'),
        ('16.236','hours ASSETS112 start'),
        ('14.735','hours ASSETS112 start'),
        ('14.743','hours TMPIMAGE114 probe'),
        ('16.247','hours TMPIMAGE114 probe'),
        ('14.747','hours TMPIMAGE114 probe'),
        ('14.698','hours ASSETS113 start'),
        ('16.202','hours ASSETS113 start'),
        ('14.702','hours ASSETS113 start'),
        ('14.602','hours ASSETS114 start'),
        ('16.106','hours ASSETS114 start'),
        ('14.606','hours ASSETS114 start'),
        ('14.574','hours ASSETS115 start'),
        ('16.078','hours ASSETS115 start'),
        ('14.578','hours ASSETS115 start'),
        ('14.528','hours ASSETS116 start'),
        ('16.032','hours ASSETS116 start'),
        ('14.532','hours ASSETS116 start'),
        ('14.496','hours ASSETS117 start'),
        ('16.0','hours ASSETS117 start'),
        ('14.499','hours ASSETS117 start'),
        ('14.467','hours ASSETS118 start'),
        ('15.971','hours ASSETS118 start'),
        ('14.471','hours ASSETS118 start'),
        ('14.432','hours ASSETS119 start'),
        ('15.937','hours ASSETS119 start'),
        ('14.436','hours ASSETS119 start'),
        ('14.424','hours TMPIMAGE122 probe'),
        ('15.928','hours TMPIMAGE122 probe'),
        ('14.428','hours TMPIMAGE122 probe'),
        ('14.407','hours ASSETS120 start'),
        ('15.911','hours ASSETS120 start'),
        ('14.410','hours ASSETS120 start'),
        ('14.405','hours TMPIMAGE123 probe'),
        ('15.909','hours TMPIMAGE123 probe'),
        ('14.409','hours TMPIMAGE123 probe'),
        ('14.373','hours ASSETS121 start'),
        ('15.877','hours ASSETS121 start'),
        ('14.377','hours ASSETS121 start'),
        ('14.361','hours ASSETS121 end'),
        ('15.866','hours ASSETS121 end'),
        ('14.365','hours ASSETS121 end'),
        ('14.337','hours this lane start'),
        ('15.841','hours this lane start'),
        ('14.34','hours this lane start'),
        ('14.335','hours this lane end'),
        ('15.839','hours this lane end'),
        ('14.339','hours this lane end'),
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH196 may land)")
    for sib in ['TMPIMAGE125-AUDIT.md', 'TMPIMAGE124-AUDIT.md', 'TMPIMAGE123-AUDIT.md', 'TMPIMAGE122-AUDIT.md', 'TMPIMAGE121-AUDIT.md', 'TMPIMAGE120-AUDIT.md', 'TMPIMAGE119-AUDIT.md', 'TMPIMAGE118-AUDIT.md', 'TMPIMAGE117-AUDIT.md', 'TMPIMAGE116-AUDIT.md', 'TMPIMAGE115-AUDIT.md', 'TMPIMAGE114-AUDIT.md', 'TMPIMAGE113-AUDIT.md', 'TMPIMAGE112-AUDIT.md', 'STATUS105-AUDIT.md', 'STATUS104-AUDIT.md', 'STATUS103-AUDIT.md', 'STATUS102-AUDIT.md', 'STATUS101-AUDIT.md', 'STATUS100-AUDIT.md', 'STATUS99-AUDIT.md', 'STATUS98-AUDIT.md', 'STATUS97-AUDIT.md', 'STATUS96-AUDIT.md', 'STATUS95-AUDIT.md', 'ASSETS121-AUDIT.md', 'ASSETS120-AUDIT.md', 'ASSETS119-AUDIT.md', 'ASSETS118-AUDIT.md', 'ASSETS117-AUDIT.md', 'ASSETS116-AUDIT.md', 'ASSETS115-AUDIT.md', 'ASSETS114-AUDIT.md', 'ASSETS113-AUDIT.md', 'ASSETS112-AUDIT.md', 'ASSETS111-AUDIT.md', 'ASSETS110-AUDIT.md', 'ASSETS109-AUDIT.md', 'PUSH200-AUDIT.md', 'PUSH199-AUDIT.md', 'PUSH198-AUDIT.md', 'PUSH197-AUDIT.md', 'PUSH196-AUDIT.md', 'PUSH195-AUDIT.md', 'PUSH194-AUDIT.md', 'PUSH193-AUDIT.md', 'PUSH192-AUDIT.md', 'PUSH191-AUDIT.md', 'PUSH190-AUDIT.md', 'PUSH189-AUDIT.md', 'PUSH188-AUDIT.md', 'PUSH187-AUDIT.md', 'PUSH186-AUDIT.md', 'HEALTH134-AUDIT.md', 'HEALTH133-AUDIT.md', 'HEALTH132-AUDIT.md', 'HEALTH131-AUDIT.md', 'HEALTH130-AUDIT.md', 'HEALTH129-AUDIT.md', 'HEALTH128-AUDIT.md', 'HEALTH127-AUDIT.md', 'HEALTH126-AUDIT.md', 'HEALTH125-AUDIT.md', 'HEALTH124-AUDIT.md', 'HEALTH123-AUDIT.md', 'HEALTH122-AUDIT.md', 'HEALTH121-AUDIT.md', 'HEALTH120-AUDIT.md', 'HEALTH119-AUDIT.md', 'HEALTH118-AUDIT.md', 'RELEASE102-AUDIT.md', 'RELEASE101-AUDIT.md', 'RELEASE100-AUDIT.md', 'RELEASE99-AUDIT.md', 'RELEASE98-AUDIT.md', 'RELEASE97-AUDIT.md', 'RELEASE96-AUDIT.md', 'RELEASE95-AUDIT.md', 'RELEASE94-AUDIT.md', 'RELEASE93-AUDIT.md', 'RELEASE92-AUDIT.md', 'RELEASE91-AUDIT.md', 'RELEASE90-AUDIT.md']:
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
    check("ASSETS122-AUDIT.md present", AUDIT.is_file())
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
