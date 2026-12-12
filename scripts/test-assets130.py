#!/usr/bin/env python3
"""ASSETS130 snapshot tokens: df deltas/gate vs ASSETS129/TMPIMAGE132, img census 15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD 6231dd3d parent 72398650 (PUSH201 may land). Stdlib only. No hashing, no walks/du; out/ listdir+stat only. --seed: flip df token in tmp audit copy under tmp/phase-assets130/ -> FAIL rc1."""
import argparse, os, stat as statmod, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ASSETS130-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-assets130"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
EXPECTED_IMGS = {'a71-winpe.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot9.img', 'Mu-a71-boot10.img', 'Mu-a71-boot12.img', 'Mu-a71-boot11.img', 'Mu-a71-boot.img', 'a71-esp-rehearsal.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-bisect.img'}
FEED_NAMES = ["mu_basecore-89034cbb", "mu_basecore-8f10084c"]
RECLAIM = ["phase-fd10", "phase-drivers2", "phase-pack10"]
GATE = 7441920000
DF = 8042201088
DF_END = 8039444480
DF_TOKEN = "DF_FREE 8042201088"
DF_FLIPPED = "DF_FREE 8042201089"
BASES = [('129 start', 8047902720, 605982720), ('129 end', 8046788608, 604868608), ('TMPIMAGE132 probe', 8042741760, 600821760), ('128 start', 8054505472, 612585472), ('128 end', 8057540608, 615620608), ('127 start', 8065097728, 623177728), ('127 end', 8065060864, 623140864), ('TMPIMAGE130 probe', 8066498560, 624578560), ('126 start', 8070307840, 628387840), ('126 end', 8072560640, 630640640), ('TMPIMAGE129 probe', 8061521920, 619601920), ('125 start', 8072224768, 630304768), ('125 end', 8071442432, 629522432), ('124 start', 8073437184, 631517184), ('124 end', 8073355264, 631435264), ('TMPIMAGE128 probe', 8076046336, 634126336), ('TMPIMAGE127 probe', 8074383360, 632463360), ('123 start', 8081547264, 639627264), ('123 end', 8080502784, 638582784), ('TMPIMAGE126 probe', 8082350080, 640430080), ('TMPIMAGE125 probe', 8081694720, 639774720), ('122 start', 8083636224, 641716224), ('122 end', 8082812928, 640892928), ('121 start', 8090972160, 649052160), ('121 end', 8092643328, 650723328), ('120 start', 8099696640, 657776640), ('120 end', 8097738752, 655818752), ('TMPIMAGE123 probe', 8096612352, 654692352), ('119 start', 8107913216, 665993216), ('119 end', 8107454464, 665534464), ('TMPIMAGE122 probe', 8106909696, 664989696), ('118 start', 8110493696, 668573696), ('118 end', 8109654016, 667734016), ('117 start', 8114003968, 672083968), ('117 end', 8113778688, 671858688), ('116 start', 8120250368, 678330368), ('116 end', 8120197120, 678277120), ('115 start', 8129691648, 687771648), ('115 end', 8124850176, 682930176), ('114 start', 8134885376, 692965376), ('114 end', 8134713344, 692793344), ('113 start', 8144498688, 702578688), ('113 end', 8144228352, 702308352), ('112 start', 8146513920, 704593920), ('112 end', 8146345984, 704425984), ('111 start', 8157057024, 715137024), ('111 end', 8156082176, 714162176), ('110 start', 8159399936, 717479936), ('110 end', 8158867456, 716947456), ('109 start', 8168980480, 727060480), ('109 end', 8172650496, 730730496), ('108 start', 8174690304, 732770304), ('108 end', 8174174208, 732254208), ('107 start', 8180285440, 738365440), ('107 end', 8178036736, 736116736), ('106 start', 8189480960, 747560960), ('106 end', 8188452864, 746532864), ('105 start', 8192868352, 750948352), ('105 end', 8195878912, 753958912), ('104 start', 8200982528, 759062528), ('104 end', 8192176128, 750256128), ('103 start', 8207802368, 765882368), ('103 end', 8206319616, 764399616), ('102 start', 8214323200, 772403200), ('102 end', 8214110208, 772190208), ('101 start', 8226762752, 784842752), ('101 end', 8224411648, 782491648), ('100 start', 8238333952, 796413952), ('100 end', 8232910848, 790990848), ('99 start', 8245518336, 803598336), ('99 end', 8241876992, 799956992), ('98 start', 8247971840, 806051840), ('98 end', 8245596160, 803676160), ('97 start', 8225357824, 783437824), ('97 end', 8256729088, 814809088), ('96 start', 8269012992, 827092992), ('96 end', 8262897664, 820977664), ('95 start', 8267870208, 825950208), ('95 end', 8267149312, 825229312), ('94 start', 8272089088, 830169088), ('94 end', 8271847424, 829927424), ('93 start', 8273739776, 831819776), ('93 end', 8273690624, 831770624), ('92 start', 8288169984, 846249984), ('92 end', 8288092160, 846172160), ('91 start', 8293601280, 851681280), ('91 end', 8260710400, 818790400), ('TMPIMAGE100 probe', 8227926016, 786006016), ('TMPIMAGE102 probe', 8211337216, 769417216), ('TMPIMAGE107 probe', 8185745408, 743825408)]
ANC = [('6231dd3d31c28a9bc84118d822d6ab51a1738b3c', '6231dd3d', '6231dd3'), ('7239865004e928306c729bdf495ce47e1eb37e12', '72398650', '7239865'), ('96d31c0a3fe152080698bc9cd83d2ee00f9a65d2', '96d31c0a', '96d31c0'), ('3a13fea440d8c50295ae8aafbf9112c0821d7a5f', '3a13fea4', '3a13fea'), ('24df06a69a2937cf9f18dbc8788b46e7671af0f1', '24df06a6', '24df06a'), ('329b31ec857478b29510eb0e336f76d547dc5f0b', '329b31ec', '329b31e'), ('2833b38d51106d1894d5cb548f5fa50b9e0f9c24', '2833b38d', '2833b38'), ('afac6fd4f94dd2ead073879c58c213d6e3fff67b', 'afac6fd4', 'afac6fd'), ('67566c6d297be3c4ddb700d1294692d533bcf411', '67566c6d', '67566c6'), ('4eb0bd0302050585f76168a26bdf5b7940336770', '4eb0bd03', '4eb0bd0'), ('977939417929662d845c80a97eacc12ce922d913', '97793941', '9779394'), ('010b8177d0ba24b3c1a23accaa5e1540a7774f51', '010b8177', '010b817'), ('734e6ab1271e2e0bb0a49171027612666fdbaa8d', '734e6ab1', '734e6ab'), ('bab4323c622dc8e8413d3308c8aab2bbf9b2e344', 'bab4323c', 'bab4323'), ('d89975f1b3abdb7c7eabf63c33137f122be85991', 'd89975f1', 'd89975f'), ('6ba012e9a1378bd96f3a83325801fcd8ab7e1f35', '6ba012e9', '6ba012e'), ('fd10e1ea54a120cda0bdddc00d653707e3d911b4', 'fd10e1ea', 'fd10e1e'), ('f126b665e9719c4106ae0d35727b0cf772b92724', 'f126b665', 'f126b66'), ('81a61ef697866bde912abf4cabe3df993bfe2d26', '81a61ef6', '81a61ef'), ('c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2', 'c10d4bc4', 'c10d4bc')]
SIB_PAIRS = [('`TMPIMAGE132-AUDIT.md` PRESENT', 'TMPIMAGE132-AUDIT.md PRESENT'), ('`TMPIMAGE131-AUDIT.md` PRESENT', 'TMPIMAGE131-AUDIT.md PRESENT'), ('`TMPIMAGE130-AUDIT.md` PRESENT', 'TMPIMAGE130-AUDIT.md PRESENT'), ('`TMPIMAGE129-AUDIT.md` PRESENT', 'TMPIMAGE129-AUDIT.md PRESENT'), ('`TMPIMAGE128-AUDIT.md` PRESENT', 'TMPIMAGE128-AUDIT.md PRESENT'), ('`TMPIMAGE127-AUDIT.md` PRESENT', 'TMPIMAGE127-AUDIT.md PRESENT'), ('`TMPIMAGE126-AUDIT.md` PRESENT', 'TMPIMAGE126-AUDIT.md PRESENT'), ('`TMPIMAGE125-AUDIT.md` PRESENT', 'TMPIMAGE125-AUDIT.md PRESENT'), ('`TMPIMAGE124-AUDIT.md` PRESENT', 'TMPIMAGE124-AUDIT.md PRESENT'), ('`TMPIMAGE123-AUDIT.md` PRESENT', 'TMPIMAGE123-AUDIT.md PRESENT'), ('`TMPIMAGE122-AUDIT.md` PRESENT', 'TMPIMAGE122-AUDIT.md PRESENT'), ('`TMPIMAGE121-AUDIT.md` PRESENT', 'TMPIMAGE121-AUDIT.md PRESENT'), ('`TMPIMAGE120-AUDIT.md` PRESENT', 'TMPIMAGE120-AUDIT.md PRESENT'), ('`TMPIMAGE119-AUDIT.md` PRESENT', 'TMPIMAGE119-AUDIT.md PRESENT'), ('`TMPIMAGE118-AUDIT.md` PRESENT', 'TMPIMAGE118-AUDIT.md PRESENT'), ('`TMPIMAGE117-AUDIT.md` PRESENT', 'TMPIMAGE117-AUDIT.md PRESENT'), ('`TMPIMAGE116-AUDIT.md` PRESENT', 'TMPIMAGE116-AUDIT.md PRESENT'), ('`TMPIMAGE115-AUDIT.md` PRESENT', 'TMPIMAGE115-AUDIT.md PRESENT'), ('`TMPIMAGE114-AUDIT.md` PRESENT', 'TMPIMAGE114-AUDIT.md PRESENT'), ('`TMPIMAGE113-AUDIT.md` PRESENT', 'TMPIMAGE113-AUDIT.md PRESENT'), ('`TMPIMAGE112-AUDIT.md` PRESENT', 'TMPIMAGE112-AUDIT.md PRESENT'), ('`STATUS110-AUDIT.md` ABSENT', 'STATUS110-AUDIT.md ABSENT'), ('`STATUS109-AUDIT.md` PRESENT', 'STATUS109-AUDIT.md PRESENT'), ('`STATUS108-AUDIT.md` PRESENT', 'STATUS108-AUDIT.md PRESENT'), ('`STATUS107-AUDIT.md` PRESENT', 'STATUS107-AUDIT.md PRESENT'), ('`STATUS106-AUDIT.md` PRESENT', 'STATUS106-AUDIT.md PRESENT'), ('`STATUS105-AUDIT.md` PRESENT', 'STATUS105-AUDIT.md PRESENT'), ('`STATUS104-AUDIT.md` PRESENT', 'STATUS104-AUDIT.md PRESENT'), ('`STATUS103-AUDIT.md` PRESENT', 'STATUS103-AUDIT.md PRESENT'), ('`STATUS102-AUDIT.md` PRESENT', 'STATUS102-AUDIT.md PRESENT'), ('`STATUS101-AUDIT.md` PRESENT', 'STATUS101-AUDIT.md PRESENT'), ('`STATUS100-AUDIT.md` PRESENT', 'STATUS100-AUDIT.md PRESENT'), ('`STATUS99-AUDIT.md` PRESENT', 'STATUS99-AUDIT.md PRESENT'), ('`STATUS98-AUDIT.md` PRESENT', 'STATUS98-AUDIT.md PRESENT'), ('`STATUS97-AUDIT.md` PRESENT', 'STATUS97-AUDIT.md PRESENT'), ('`STATUS96-AUDIT.md` PRESENT', 'STATUS96-AUDIT.md PRESENT'), ('`STATUS95-AUDIT.md` PRESENT', 'STATUS95-AUDIT.md PRESENT'), ('`ASSETS129-AUDIT.md` PRESENT', 'ASSETS129-AUDIT.md PRESENT'), ('`ASSETS128-AUDIT.md` PRESENT', 'ASSETS128-AUDIT.md PRESENT'), ('`ASSETS127-AUDIT.md` PRESENT', 'ASSETS127-AUDIT.md PRESENT'), ('`ASSETS126-AUDIT.md` PRESENT', 'ASSETS126-AUDIT.md PRESENT'), ('`ASSETS125-AUDIT.md` PRESENT', 'ASSETS125-AUDIT.md PRESENT'), ('`ASSETS124-AUDIT.md` PRESENT', 'ASSETS124-AUDIT.md PRESENT'), ('`ASSETS123-AUDIT.md` PRESENT', 'ASSETS123-AUDIT.md PRESENT'), ('`ASSETS122-AUDIT.md` PRESENT', 'ASSETS122-AUDIT.md PRESENT'), ('`ASSETS121-AUDIT.md` PRESENT', 'ASSETS121-AUDIT.md PRESENT'), ('`ASSETS120-AUDIT.md` PRESENT', 'ASSETS120-AUDIT.md PRESENT'), ('`ASSETS119-AUDIT.md` PRESENT', 'ASSETS119-AUDIT.md PRESENT'), ('`ASSETS118-AUDIT.md` PRESENT', 'ASSETS118-AUDIT.md PRESENT'), ('`ASSETS117-AUDIT.md` PRESENT', 'ASSETS117-AUDIT.md PRESENT'), ('`ASSETS116-AUDIT.md` PRESENT', 'ASSETS116-AUDIT.md PRESENT'), ('`ASSETS115-AUDIT.md` PRESENT', 'ASSETS115-AUDIT.md PRESENT'), ('`ASSETS114-AUDIT.md` PRESENT', 'ASSETS114-AUDIT.md PRESENT'), ('`ASSETS113-AUDIT.md` PRESENT', 'ASSETS113-AUDIT.md PRESENT'), ('`ASSETS112-AUDIT.md` PRESENT', 'ASSETS112-AUDIT.md PRESENT'), ('`ASSETS111-AUDIT.md` PRESENT', 'ASSETS111-AUDIT.md PRESENT'), ('`ASSETS110-AUDIT.md` PRESENT', 'ASSETS110-AUDIT.md PRESENT'), ('`ASSETS109-AUDIT.md` PRESENT', 'ASSETS109-AUDIT.md PRESENT'), ('`PUSH207-AUDIT.md` ABSENT', 'PUSH207-AUDIT.md ABSENT'), ('`PUSH206-AUDIT.md` ABSENT', 'PUSH206-AUDIT.md ABSENT'), ('`PUSH205-AUDIT.md` ABSENT', 'PUSH205-AUDIT.md ABSENT'), ('`PUSH204-AUDIT.md` ABSENT', 'PUSH204-AUDIT.md ABSENT'), ('`PUSH203-AUDIT.md` ABSENT', 'PUSH203-AUDIT.md ABSENT'), ('`PUSH202-AUDIT.md` ABSENT', 'PUSH202-AUDIT.md ABSENT'), ('`PUSH201-AUDIT.md` PRESENT', 'PUSH201-AUDIT.md PRESENT'), ('`PUSH200-AUDIT.md` PRESENT', 'PUSH200-AUDIT.md PRESENT'), ('`PUSH199-AUDIT.md` PRESENT', 'PUSH199-AUDIT.md PRESENT'), ('`PUSH198-AUDIT.md` PRESENT', 'PUSH198-AUDIT.md PRESENT'), ('`PUSH197-AUDIT.md` PRESENT', 'PUSH197-AUDIT.md PRESENT'), ('`PUSH196-AUDIT.md` PRESENT', 'PUSH196-AUDIT.md PRESENT'), ('`PUSH195-AUDIT.md` PRESENT', 'PUSH195-AUDIT.md PRESENT'), ('`PUSH194-AUDIT.md` PRESENT', 'PUSH194-AUDIT.md PRESENT'), ('`PUSH193-AUDIT.md` PRESENT', 'PUSH193-AUDIT.md PRESENT'), ('`PUSH192-AUDIT.md` PRESENT', 'PUSH192-AUDIT.md PRESENT'), ('`PUSH191-AUDIT.md` PRESENT', 'PUSH191-AUDIT.md PRESENT'), ('`PUSH190-AUDIT.md` PRESENT', 'PUSH190-AUDIT.md PRESENT'), ('`PUSH189-AUDIT.md` PRESENT', 'PUSH189-AUDIT.md PRESENT'), ('`PUSH188-AUDIT.md` PRESENT', 'PUSH188-AUDIT.md PRESENT'), ('`PUSH187-AUDIT.md` PRESENT', 'PUSH187-AUDIT.md PRESENT'), ('`PUSH186-AUDIT.md` PRESENT', 'PUSH186-AUDIT.md PRESENT'), ('`PUSH185-AUDIT.md` PRESENT', 'PUSH185-AUDIT.md PRESENT'), ('`PUSH184-AUDIT.md` PRESENT', 'PUSH184-AUDIT.md PRESENT'), ('`HEALTH142-AUDIT.md` ABSENT', 'HEALTH142-AUDIT.md ABSENT'), ('`HEALTH141-AUDIT.md` ABSENT', 'HEALTH141-AUDIT.md ABSENT'), ('`HEALTH140-AUDIT.md` ABSENT', 'HEALTH140-AUDIT.md ABSENT'), ('`HEALTH139-AUDIT.md` ABSENT', 'HEALTH139-AUDIT.md ABSENT'), ('`HEALTH138-AUDIT.md` ABSENT', 'HEALTH138-AUDIT.md ABSENT'), ('`HEALTH137-AUDIT.md` PRESENT at start+end snapshots (26289 B start, 26523 B end)', 'HEALTH137-AUDIT.md PRESENT-churn'), ('`HEALTH136-AUDIT.md` PRESENT', 'HEALTH136-AUDIT.md PRESENT'), ('`HEALTH135-AUDIT.md` PRESENT', 'HEALTH135-AUDIT.md PRESENT'), ('`HEALTH134-AUDIT.md` PRESENT', 'HEALTH134-AUDIT.md PRESENT'), ('`HEALTH133-AUDIT.md` PRESENT', 'HEALTH133-AUDIT.md PRESENT'), ('`HEALTH132-AUDIT.md` PRESENT', 'HEALTH132-AUDIT.md PRESENT'), ('`HEALTH131-AUDIT.md` PRESENT', 'HEALTH131-AUDIT.md PRESENT'), ('`HEALTH130-AUDIT.md` PRESENT', 'HEALTH130-AUDIT.md PRESENT'), ('`HEALTH129-AUDIT.md` PRESENT', 'HEALTH129-AUDIT.md PRESENT'), ('`HEALTH128-AUDIT.md` PRESENT', 'HEALTH128-AUDIT.md PRESENT'), ('`HEALTH127-AUDIT.md` PRESENT', 'HEALTH127-AUDIT.md PRESENT'), ('`HEALTH126-AUDIT.md` PRESENT', 'HEALTH126-AUDIT.md PRESENT'), ('`HEALTH125-AUDIT.md` PRESENT', 'HEALTH125-AUDIT.md PRESENT'), ('`HEALTH124-AUDIT.md` PRESENT', 'HEALTH124-AUDIT.md PRESENT'), ('`HEALTH123-AUDIT.md` PRESENT', 'HEALTH123-AUDIT.md PRESENT'), ('`HEALTH122-AUDIT.md` PRESENT', 'HEALTH122-AUDIT.md PRESENT'), ('`HEALTH121-AUDIT.md` PRESENT', 'HEALTH121-AUDIT.md PRESENT'), ('`HEALTH120-AUDIT.md` PRESENT', 'HEALTH120-AUDIT.md PRESENT'), ('`HEALTH119-AUDIT.md` PRESENT', 'HEALTH119-AUDIT.md PRESENT'), ('`HEALTH118-AUDIT.md` PRESENT', 'HEALTH118-AUDIT.md PRESENT'), ('`RELEASE111-AUDIT.md` ABSENT', 'RELEASE111-AUDIT.md ABSENT'), ('`RELEASE110-AUDIT.md` ABSENT', 'RELEASE110-AUDIT.md ABSENT'), ('`RELEASE109-AUDIT.md` PRESENT', 'RELEASE109-AUDIT.md PRESENT'), ('`RELEASE108-AUDIT.md` PRESENT', 'RELEASE108-AUDIT.md PRESENT'), ('`RELEASE107-AUDIT.md` PRESENT', 'RELEASE107-AUDIT.md PRESENT'), ('`RELEASE106-AUDIT.md` PRESENT', 'RELEASE106-AUDIT.md PRESENT'), ('`RELEASE105-AUDIT.md` PRESENT', 'RELEASE105-AUDIT.md PRESENT'), ('`RELEASE104-AUDIT.md` PRESENT', 'RELEASE104-AUDIT.md PRESENT'), ('`RELEASE103-AUDIT.md` PRESENT', 'RELEASE103-AUDIT.md PRESENT'), ('`RELEASE102-AUDIT.md` PRESENT', 'RELEASE102-AUDIT.md PRESENT'), ('`RELEASE101-AUDIT.md` PRESENT', 'RELEASE101-AUDIT.md PRESENT'), ('`RELEASE100-AUDIT.md` PRESENT', 'RELEASE100-AUDIT.md PRESENT'), ('`RELEASE99-AUDIT.md` PRESENT', 'RELEASE99-AUDIT.md PRESENT'), ('`RELEASE98-AUDIT.md` PRESENT', 'RELEASE98-AUDIT.md PRESENT'), ('`RELEASE97-AUDIT.md` PRESENT', 'RELEASE97-AUDIT.md PRESENT'), ('`RELEASE96-AUDIT.md` PRESENT', 'RELEASE96-AUDIT.md PRESENT'), ('`RELEASE95-AUDIT.md` PRESENT', 'RELEASE95-AUDIT.md PRESENT'), ('`RELEASE94-AUDIT.md` PRESENT', 'RELEASE94-AUDIT.md PRESENT'), ('`RELEASE93-AUDIT.md` PRESENT', 'RELEASE93-AUDIT.md PRESENT'), ('`RELEASE92-AUDIT.md` PRESENT', 'RELEASE92-AUDIT.md PRESENT'), ('`RELEASE91-AUDIT.md` PRESENT', 'RELEASE91-AUDIT.md PRESENT'), ('`RELEASE90-AUDIT.md` PRESENT', 'RELEASE90-AUDIT.md PRESENT')]
HOUR_TOKENS = ['14.14', '14.141', '14.144', '14.162', '14.166', '14.176', '14.178', '14.18', '14.182', '14.191', '14.195', '14.201', '14.202', '14.205', '14.206', '14.215', '14.219', '14.241', '14.244', '14.245', '14.248', '14.249', '14.250', '14.253', '14.254', '14.257', '14.261', '14.273', '14.276', '14.277', '14.285', '14.289', '14.298', '14.302', '14.306', '14.335', '14.337', '14.339', '14.34', '14.361', '14.365', '14.373', '14.377', '14.405', '14.407', '14.409', '14.410', '14.424', '14.428', '14.432', '14.436', '14.467', '14.471', '14.496', '14.499', '14.528', '14.532', '14.574', '14.578', '14.602', '14.606', '14.698', '14.702', '14.732', '14.735', '14.743', '14.747', '14.764', '14.768', '14.812', '14.816', '14.843', '14.847', '14.863', '14.866', '14.894', '14.898', '14.912', '14.916', '14.918', '14.922', '14.946', '14.95', '14.991', '14.995', '15.64', '15.644', '15.645', '15.667', '15.68', '15.682', '15.696', '15.705', '15.707', '15.719', '15.745', '15.748', '15.753', '15.754', '15.762', '15.777', '15.789', '15.803', '15.806', '15.839', '15.841', '15.866', '15.877', '15.909', '15.911', '15.928', '15.937', '15.971', '16.0', '16.032', '16.078', '16.106', '16.202', '16.236', '16.247', '16.268', '16.316', '16.347', '16.367', '16.399', '16.416', '16.422', '16.451', '16.495', '14.116', '15.620', '14.120', '14.106', '15.610', '14.110', '14.098', '15.602', '14.102']
END5 = [('129 start', 8047902720), ('129 end', 8046788608), ('TMPIMAGE132 probe', 8042741760), ('128 start', 8054505472), ('128 end', 8057540608)]
CHECKS = 0
FAILS = []
def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok: FAILS.append(name)
    return ok
def verify(t):
    pairs = []
    for full,t8,s7 in ANC:
        pairs += [(full, t8+" full HEAD"), (t8, t8+" token"), (s7, s7+" token")]
    pairs += [
        (DF_TOKEN,'df token as found'),
        ("7441920000",'gate'),
        (f"{DF}-7441920000={DF-GATE}",'arith gate'),
        (str(600281088),'gate margin'),
        ('PASS','gate PASS'),
        (str(DF_END),'end DF'),
        (str(-2756608),'end delta'),
        (f"{DF_END}-{DF}={DF_END-DF}",'end arith'),
        (str(597524480),'end margin'),
        (f"{DF_END}-7441920000={DF_END-GATE}",'end arith gate'),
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
    ]
    for n in range(207,183,-1): pairs.append((f'PUSH{n} may land', f'PUSH{n} may land'))
    for lab,base in END5: pairs.append((f"{DF_END}-{base}={DF_END-base}", f'end vs {lab}'))
    for tok,name in SIB_PAIRS: pairs.append((tok,name))
    for tok in HOUR_TOKENS: pairs.append((tok, 'hours '+tok))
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
    print(f"HEAD_SHORT_LIVE {h} (volatile, printed not asserted; PUSH201 may land)")
    for sib in [n for n,_ in SIB_PAIRS]:
        nm=sib.split("`")[1] if "`" in sib else sib
        print(f"{nm}_LIVE present={os.path.lexists(ROOT / nm)} (snapshot-or-absent, printed not asserted)")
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
    check("ASSETS130-AUDIT.md present", AUDIT.is_file())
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
