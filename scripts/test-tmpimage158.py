#!/usr/bin/env python3
"""TMPIMAGE158 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE158-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage158")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7626527",
    "NONZERO_TOTAL_BYTES_DU 1366773551",
    "ALL_PHASE_DU_TOTAL 1367096382",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7626527-7618257=8270",
    "1366773551-1366765281=8270",
    "1367096382-1367088112=8270",
    "29-28=1",
    "7-5=2",
    "22-23=-1",
    "3439+1711+6237=11387",
    "11387-3117=8270",
    "7618257-3117=7615140",
    "7615140+11387=7626527",
    "3439+11997+1668659+117808+5816676+1711+6237=7626527",
    "3439+430722241+929689528+117808+6232587+1711+6237=1366773551",
    "1366773551+322831=1367096382",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "1366762164+3439+1711+6237=1366773551",
    "7891591168-7893991424=-2400256",
    "7891591168-7903961088=-12369920",
    "7891591168-7908208640=-16617472",
    "7891591168-7909314560=-17723392",
    "7891591168-7908319232=-16728064",
    "7891591168-7922634752=-31043584",
    "7891591168-7930617856=-39026688",
    "7891591168-7932739584=-41148416",
    "7891591168-7938396160=-46804992",
    "7891591168-7947882496=-56291328",
    "7891591168-7954300928=-62709760",
    "7891591168-7961772032=-70180864",
    "7891591168-7967043584=-75452416",
    "7891591168-7968624640=-77033472",
    "7891591168-7971840000=-80248832",
    "7891591168-7979261952=-87670784",
    "7891591168-7990595584=-99004416",
    "7891591168-7992934400=-101343232",
    "7891591168",
    "7893991424",
    "7903961088",
    "7908208640",
    "7909314560",
    "7908319232",
    "7922634752",
    "7930617856",
    "7932739584",
    "7938396160",
    "7947882496",
    "7954300928",
    "7961772032",
    "7967043584",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7891591168",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3117",
    "3439",
    "1711",
    "6237",
    "11387",
    "8270",
    "-2400256",
    "-12369920",
    "-16617472",
    "-17723392",
    "-16728064",
    "-31043584",
    "-39026688",
    "-41148416",
    "-46804992",
    "-56291328",
    "-62709760",
    "-70180864",
    "-75452416",
    "-77033472",
    "-80248832",
    "-87670784",
    "-99004416",
    "-101343232",
    "11.944",
    "11.322",
    "11.198",
    "9.087",
    "2026-12-12T07:02:04+02:00",
    "2026-12-11T07:02:04+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.409",
    "14.913",
    "13.413",
    "13.434",
    "14.938",
    "13.438",
    "13.459",
    "14.963",
    "13.463",
    "13.490",
    "14.994",
    "13.494",
    "13.511",
    "15.015",
    "13.515",
    "13.542",
    "15.046",
    "13.546",
    "13.565",
    "15.069",
    "13.569",
    "13.590",
    "15.094",
    "13.594",
    "13.616",
    "15.120",
    "13.620",
    "13.636",
    "15.140",
    "13.640",
    "13.663",
    "15.167",
    "13.667",
    "13.691",
    "15.196",
    "13.695",
    "13.714",
    "15.218",
    "13.718",
    "13.739",
    "15.243",
    "13.742",
    "13.761",
    "15.266",
    "13.765",
    "13.784",
    "15.289",
    "13.788",
    "13.812",
    "15.316",
    "13.816",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS152-AUDIT.md",
    "TMPIMAGE157-AUDIT.md",
    "tmp/phase-status127",
    "tmp/phase-release131",
    "tmp/phase-hangsynth116",
    "tmp/phase-health154",
    "tmp/phase-assets152",
    "tmp/phase-stockready29",
    "tmp/phase-push217",
    "tmp/phase-assets151",
    "tmp/phase-release130",
    "tmp/phase-phoneready26",
    "tmp/phase-tmpimage158",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
