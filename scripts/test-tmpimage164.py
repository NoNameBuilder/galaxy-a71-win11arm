#!/usr/bin/env python3
"""TMPIMAGE164 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE164-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage164")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    'PHASE_DIRS_EXCL_OWN 29',
    'NONZERO_PHASE_DIRS_LIVE 5',
    'ZERO_PHASE_DIRS_LIVE 24',
    'NONZERO_TOTAL_BYTES_DEPTH2 7621522',
    'NONZERO_TOTAL_BYTES_DU 1366768546',
    'ALL_PHASE_DU_TOTAL 1367091377',
    'STALE_CANDIDATE_COUNT 0',
    'STALE_CANDIDATE_TOTAL_BYTES 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0',
    'STALE_CANDIDATE_TOTAL_BYTES_DU 0',
    '1366644356',
    '929689528+430722241=1360411769',
    '1360411769+6232587=1366644356',
    '1668659+11997+5816676=7497332',
    '7621522-7696738=-75216',
    '1366768546-1366843762=-75216',
    '1367091377-1367166593=-75216',
    '29-29=0',
    '5-8=-3',
    '24-21=3',
    '78613-6382=72231',
    '72231+2985=75216',
    '50500+18925+9188=78613',
    '0+0+6382=6382',
    '7696738-78613=7618125',
    '7618125+6382=7624507',
    '7624507-2985=7621522',
    '1366843762-78613=1366765149',
    '1366765149+6382=1366771531',
    '1366771531-2985=1366768546',
    '1367166593-78613=1367087980',
    '1367087980+6382=1367094362',
    '1367094362-2985=1367091377',
    '11997+1668659+117808+5816676+6382=7621522',
    '430722241+929689528+117808+6232587+6382=1366768546',
    '1366768546+322831=1367091377',
    '7497332+117808=7615140',
    '1366644356+117808=1366762164',
    '7852814336-7866617856=-13803520',
    '7852814336-7867883520=-15069184',
    '7852814336-7876157440=-23343104',
    '7852814336-7876366336=-23552000',
    '7852814336-7886258176=-33443840',
    '7852814336-7891591168=-38776832',
    '7852814336-7893991424=-41177088',
    '7852814336-7903961088=-51146752',
    '7852814336-7908208640=-55394304',
    '7852814336-7909314560=-56500224',
    '7852814336-7908319232=-55504896',
    '7852814336-7922634752=-69820416',
    '7852814336-7930617856=-77803520',
    '7852814336-7932739584=-79925248',
    '7852814336-7938396160=-85581824',
    '7852814336-7947882496=-95068160',
    '7852814336-7954300928=-101486592',
    '7852814336-7961772032=-108957696',
    '7852814336-7967043584=-114229248',
    '7852814336-7968624640=-115810304',
    '7852814336-7971840000=-119025664',
    '7852814336-7979261952=-126447616',
    '7852814336-7990595584=-137781248',
    '7852814336-7992934400=-140120064',
    '7852814336',
    '7866617856',
    '7867883520',
    '7876157440',
    '7876366336',
    '7886258176',
    '7891591168',
    '7893991424',
    '7903961088',
    '7908208640',
    '7909314560',
    '7908319232',
    '7922634752',
    '7930617856',
    '7932739584',
    '7938396160',
    '7947882496',
    '7954300928',
    '7961772032',
    '7967043584',
    '7968624640',
    '7971840000',
    '7979261952',
    '7990595584',
    '7992934400',
    'DF_FREE_LIVE 7852814336',
    '929689528',
    '430722241',
    '6232587',
    '117808',
    '322831',
    '50500',
    '18925',
    '9188',
    '2985',
    '78613',
    '6382',
    '-75216',
    '-13803520',
    '-15069184',
    '-23343104',
    '-23552000',
    '-33443840',
    '-38776832',
    '-41177088',
    '-51146752',
    '-55394304',
    '-56500224',
    '-55504896',
    '-69820416',
    '-77803520',
    '-79925248',
    '-85581824',
    '-95068160',
    '-101486592',
    '-108957696',
    '-114229248',
    '-115810304',
    '-119025664',
    '-126447616',
    '-137781248',
    '-140120064',
    '12.112',
    '11.490',
    '11.366',
    '9.255',
    '0.003',
    '0.017',
    '0.008',
    '0.026',
    '2026-12-12T07:12:10+02:00',
    '2026-12-11T07:12:10+02:00',
    '2026-12-12T20:26:37+02:00',
    '2026-12-12T21:56:52+02:00',
    '2026-12-12T20:26:51+02:00',
    '2026-12-12T20:26:13+02:00',
    '13.241',
    '14.745',
    '13.245',
    '13.275',
    '14.779',
    '13.278',
    '13.307',
    '14.812',
    '13.311',
    '13.334',
    '14.839',
    '13.338',
    '13.359',
    '14.863',
    '13.363',
    '13.383',
    '14.887',
    '13.386',
    '13.409',
    '14.913',
    '13.413',
    '13.434',
    '14.938',
    '13.438',
    '13.459',
    '14.963',
    '13.463',
    '13.490',
    '14.994',
    '13.494',
    '13.511',
    '15.015',
    '13.515',
    '13.542',
    '15.046',
    '13.546',
    '13.565',
    '15.069',
    '13.569',
    '13.590',
    '15.094',
    '13.594',
    '13.616',
    '15.120',
    '13.620',
    '13.636',
    '15.140',
    '13.640',
    '13.663',
    '15.167',
    '13.667',
    '13.691',
    '15.196',
    '13.695',
    '13.714',
    '15.218',
    '13.718',
    '13.739',
    '15.243',
    '13.742',
    '13.761',
    '15.266',
    '13.765',
    '13.784',
    '15.289',
    '13.788',
    '13.812',
    '15.316',
    '13.816',
    'HOLD-not-stale',
    'STALE-SPEC',
    'RECLAIMABLE-GUARD-SPEC',
    'reclaim-after-crossings+G1..G6',
    'G1',
    'G6',
    'STOCKXBL_PRESENT True',
    'STOCKXBL_XBL_ELF_PRESENT True',
    '4194304',
    'ASSETS157-AUDIT.md',
    'TMPIMAGE163-AUDIT.md',
    'tmp/phase-status131',
    'tmp/phase-release136',
    'tmp/phase-hangsynth120',
    'tmp/phase-shafix78',
    'tmp/phase-assets157',
    'tmp/phase-stocksess28',
    'tmp/phase-push221',
    'tmp/phase-tmpimage164',
    'tmp/phase-fd10',
    'tmp/phase-drivers2',
    'tmp/phase-pack10',
    'tmp/phase-ipa',
    'tmp/phase-assets156',
    'tmp/phase-hangsynth119',
    'tmp/phase-health158',
    'tmp/phase-push220',
    'tmp/stockxbl/xbl.elf',
    'REPORT ONLY',
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 29(?!\d)",
    r"1366644356(?!\d)",
]

def check(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = [t for t in TOKENS if t not in text]
    for pat in REGEX_TOKENS:
        if not re.search(pat, text):
            fails.append(pat)
    return list(dict.fromkeys(fails))

def live_fails():
    fails = []
    xbl = os.path.join(ROOT, "tmp", "stockxbl", "xbl.elf")
    if not os.path.isfile(xbl):
        fails.append("tmp/stockxbl/xbl.elf missing")
    elif os.path.getsize(xbl) != 4194304:
        fails.append("tmp/stockxbl/xbl.elf size != 4194304")
    return fails

def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(SIZE_TOKEN, SIZE_FLIPPED)
        open(seed, "w", encoding="utf-8").write(text)
        fails = check(seed)
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
