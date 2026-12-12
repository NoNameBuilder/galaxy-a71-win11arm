#!/usr/bin/env python3
"""WIFILANE6 harness: qcwlan registry value-name census + Parameters-adjacent windows (stdlib only).

List source: tasked 8 names (Parameters + BoardDataFileName, BoardDataCtlFileName,
DBFileName, FWFileName, MacLocation, LoadDppBDF, NaNMaxReqs); exact spellings
re-derived live from qcwlan runs quoted in WIFILANE3-AUDIT.md section 2c
(pMpRegParameters->BoardDataFilePath/BoardDataFileName/MacLocation @0x1f6588/
0x1f65c0/0x1f65f8, scn->FWFileName @0x1f6528/0x1f6558) plus the UTF-16LE
whole-run sequence @0x1df858-0x1df960. BoardDataFilePath is therefore censused
as a WIFILANE3-derived 9th token (labelled DERIVED).

Method: CI byte find per token, ASCII and UTF-16LE separately (A/U). Runs =
ASCII [\\x20-\\x7e]{4,} + UTF-16LE (?:[\\x20-\\x7e]\\x00){4,}, combined sorted,
run offset = run start, start-in windows. Parameters window: +-512B around
each UTF-16 Parameters hit. Value windows: +-256B around designated hit
centres, <=3 centres/name, <=20 quoted runs total.

Seed: --seed writes a mutated census copy into tmp/phase-wifilane6/ and a
mutated-vs-live census compare must FAIL rc1 (expected). No audit doc (policy).
Scratch removed on exit in all modes; normal mode asserts scratch absent.
"""
import copy, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane6"
VERDICT = "WIFILANE6-QCWLAN-LOGJOIN4-UTF16SEQ-ISOLATED3-PARAMS-SHARED1"
SYS = {
 "qcwlan7150.sys": ("vendor/drivers/Drivers/WLAN/qcwlan7150.sys", 2604808,
        "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16", 20446, 613, 576),
 "qcsubsys7150.sys": ("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys", 784600,
        "ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb", 4317, 201, 139),
}
# 8 tasked names + DERIVED 9th (BoardDataFilePath, WIFILANE3 section 2c tail)
NAMES8 = ["Parameters", "BoardDataFileName", "BoardDataCtlFileName", "DBFileName",
          "FWFileName", "MacLocation", "LoadDppBDF", "NaNMaxReqs"]
DERIVED = "BoardDataFilePath"
NAMES9 = NAMES8 + [DERIVED]
PARAM_A_HITS = [0x189b9e,0x18a797,0x18a8fc,0x18c6e7,0x18cba3,0x190cd5,0x190df7,0x190e7c,
 0x191913,0x191b84,0x191eb4,0x19550f,0x1966fa,0x196799,0x198cf6,0x199cc9,0x19a192,0x19a49a,
 0x19a542,0x19b01d,0x19b0e8,0x19e285,0x19fce5,0x19fd54,0x1a7c9f,0x1a7ccf,0x1a7cff,0x1b01cb,
 0x1b241b,0x1bf969,0x1bf9d5,0x1c4b9f,0x1c4d6f,0x1c98fb,0x1ca37a,0x1cbaa7,
 0x1cc5cc,0x1ccd30,0x1ccdb8,0x1cceb8,0x1cd2d8,0x1cd497,0x1cd7a8,0x1f6599,0x1f65d1,0x1f6609,
 0x207fc3,0x20808b,0x213fbd,0x213fdc]
QCWLAN_CENSUS = {
 "Parameters": (PARAM_A_HITS, [0x198c08]),
 "BoardDataFileName": ([0x1f65dd, 0x1f7838], [0x1df8c8]),
 "BoardDataCtlFileName": ([], [0x1df888]),
 "DBFileName": ([0x1f66e1, 0x1f6711], [0x1df948]),
 "FWFileName": ([0x1f6531, 0x1f6561], [0x1df870]),
 "MacLocation": ([0x1f6615, 0x1f6664, 0x1f668c], [0x1df930]),
 "LoadDppBDF": ([], [0x1df918]),
 "NaNMaxReqs": ([], [0x1df858]),
 "BoardDataFilePath": ([0x1f65a5], [0x1df8f0]),
}
QCSUBSYS_CENSUS = {"Parameters": ([0xb6e6a], [0x36c50, 0xb74b0])}
for _n in NAMES9[1:]:
    QCSUBSYS_CENSUS[_n] = ([], [])
PARAM_QUOTED = [
 (0x198a08,0x198a44,"A","Mp11AllocatStaticConfiguration: Failed to allocate %d bytes."),
 (0x198a48,0x198a7a,"A","Registry: Read %.*S. Use configuration value: %ld."),
 (0x198bb0,0x198bcb,"A","MpReadRegistryConfiguration"),
 (0x198bd0,0x198bff,"A","%s, Open registry failed, used default configs."),
 (0x198c08,0x198c1c,"U","Parameters"),
 (0x198c20,0x198c38,"U","AsfPrintCtrl"),
 (0x198c40,0x198c54,"U","categories"),
 (0x198c58,0x198c6a,"U","verbosity"),
 (0x198cc0,0x198cdd,"A","Unable to Open Configuration."),
 (0x198ce0,0x198d02,"A","Unable to read subkey parameters. "),
 (0x198d08,0x198d2c,"A","Unable to read subkey AsfPrintCtrl. "),
 (0x198d30,0x198d4a,"A","Unable to read subkey %s. "),
 (0x198df0,0x198e24,"A","module = %s, Unable to read subkey verbosity value. "),
]
VALUE_QUOTED = [
 (0x1df858,0x1df86c,"U","NaNMaxReqs"),
 (0x1df870,0x1df884,"U","FWFileName"),
 (0x1df888,0x1df8b0,"U","BoardDataCtlFileName"),
 (0x1df8b8,0x1df8c3,"A","bdwlctl.bin"),
 (0x1df8c8,0x1df8ea,"U","BoardDataFileName"),
 (0x1df8f0,0x1df912,"U","BoardDataFilePath"),
 (0x1df918,0x1df92c,"U","LoadDppBDF"),
 (0x1df930,0x1df946,"U","MacLocation"),
 (0x1df948,0x1df95c,"U","DBFileName"),
 (0x1df960,0x1df968,"A","data.msc"),
 (0x1f6508,0x1f6525,"A",r"\SystemRoot\System32\drivers" + "\\"),
 (0x1f6528,0x1f654f,"A","%s: scn->FWFileName add default PATH %s"),
 (0x1f6558,0x1f6582,"A","%s: scn->FWFileName path+nameFromRegKey %s"),
 (0x1f6588,0x1f65b9,"A","%s: len=%d pMpRegParameters->BoardDataFilePath %s"),
 (0x1f65c0,0x1f65f1,"A","%s: len=%d pMpRegParameters->BoardDataFileName %s"),
 (0x1f65f8,0x1f6623,"A","%s: len=%d pMpRegParameters->MacLocation %s"),
 (0x1f6628,0x1f6642,"A","%s: boarddata_Path+Name %s"),
 (0x1f66d8,0x1f66ff,"A","%s: scn->DBFileName add default PATH %s"),
 (0x1f6708,0x1f6732,"A","%s: scn->DBFileName path+nameFromRegKey %s"),
 (0x1f7838,0x1f786e,"A","BoarddataFileName registry exist failed,  get from DPP"),
]
CENTRES = {
 "BoardDataFileName": [0x1df8c8, 0x1f65dd, 0x1f7838],
 "BoardDataCtlFileName": [0x1df888],
 "DBFileName": [0x1df948, 0x1f66e1, 0x1f6711],
 "FWFileName": [0x1df870, 0x1f6531, 0x1f6561],
 "MacLocation": [0x1df930, 0x1f6615, 0x1f6664],
 "LoadDppBDF": [0x1df918],
 "NaNMaxReqs": [0x1df858],
 "BoardDataFilePath": [0x1df8f0, 0x1f65a5],
}
WINDOW_COUNTS = {0x1df8c8:15, 0x1f65dd:13, 0x1f7838:12, 0x1df888:15, 0x1df948:17,
 0x1f66e1:13, 0x1f6711:14, 0x1df870:15, 0x1f6531:13, 0x1f6561:13, 0x1df930:18,
 0x1f6615:13, 0x1f6664:13, 0x1df918:17, 0x1df858:13, 0x1df8f0:16, 0x1f65a5:12}
JOINED_LOG = {"BoardDataFileName", "DBFileName", "FWFileName", "MacLocation", "BoardDataFilePath"}
ISOLATED_UONLY = {"BoardDataCtlFileName", "LoadDppBDF", "NaNMaxReqs"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data, n=4):
    return [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{%d,}" % n, data)]
def uruns(data, n=4):
    return [(m.start(), m.end(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){%d,}" % n, data)]
def byte_hits(data, token):
    out = {}; low = data.lower()
    for enc, pat in (("A", token.encode()), ("U", token.encode("utf-16le"))):
        hits = []; i = 0; needle = pat.lower()
        while True:
            j = low.find(needle, i)
            if j < 0: break
            hits.append(j); i = j + 1
        out[enc] = hits
    return out
def census(data):
    out = {}
    for name in NAMES9:
        h = byte_hits(data, name)
        out[name] = (h["A"], h["U"])
    return out
def window(allruns, centre, half):
    return [r for r in allruns if centre - half <= r[0] <= centre + half]

def check_live(expect_wlan=None, expect_sub=None):
    expect_wlan = QCWLAN_CENSUS if expect_wlan is None else expect_wlan
    expect_sub = QCSUBSYS_CENSUS if expect_sub is None else expect_sub
    datas = {}; allruns = {}
    for name, (rel, size, want, na, nu, nu8) in SYS.items():
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{name} size/sha pin MATCH WIFILANE5"
        datas[name] = p.read_bytes()
        A = aruns(datas[name]); U = uruns(datas[name]); U8 = uruns(datas[name], 8)
        assert (len(A), len(U), len(U8)) == (na, nu, nu8), f"{name} run totals A{na}/U{nu}/U8{nu8}"
        allruns[name] = sorted(A + U)
    wlan, sub = datas["qcwlan7150.sys"], datas["qcsubsys7150.sys"]
    wruns = allruns["qcwlan7150.sys"]
    # -- Task 1: census exact (CI A/U byte hits)
    cw = census(wlan); cs = census(sub)
    assert cw == expect_wlan, "qcwlan census A/U exact x9 (8 tasked + DERIVED BoardDataFilePath)"
    assert cs == expect_sub, "qcsubsys census A/U exact x9"
    assert len(cw["Parameters"][0]) == 50 and cw["Parameters"][1] == [0x198c08], "qcwlan Parameters A50/U1 whole U @0x198c08"
    assert [ (s,t) for s,e,enc,t in wruns if enc=="U" and t=="Parameters" ] == [(0x198c08,"Parameters")], "qcwlan Parameters whole-U x1"
    assert wlan.count(b"Parameters") == 22, "qcwlan Parameters case-sensitive A x22 clarifier"
    for name in NAMES9[1:]:
        a, u = cw[name]
        assert len(u) == 1 and [t for s,e,enc,t in wruns if enc=="U" and t.lower()==name.lower()] == [name], f"{name} whole-U x1 exact case"
    # re-derive WIFILANE3 section 2c tail spellings live from runs (source pin)
    tails = []
    for s,e,enc,t in wruns:
        m = re.search(r"pMpRegParameters->([A-Za-z]+)", t)
        if m: tails.append((s, m.group(1)))
    assert tails == [(0x1f6588,"BoardDataFilePath"), (0x1f65c0,"BoardDataFileName"), (0x1f65f8,"MacLocation")], "derived pMpRegParameters tails x3 exact"
    scntails = []
    for s,e,enc,t in wruns:
        m = re.search(r"scn->(FWFileName|DBFileName) ", t)
        if m: scntails.append((s, m.group(1)))
    assert scntails == [(0x1f6528,"FWFileName"), (0x1f6558,"FWFileName"), (0x1f66d8,"DBFileName"), (0x1f6708,"DBFileName")], "derived scn-> tails x4 exact"
    # -- Task 2a: Parameters UTF16 +-512B window (x1 hit)
    pwin = window(wruns, 0x198c08, 512)
    assert len(pwin) == 26, "Parameters U +-512 window runs x26"
    assert pwin[0] == PARAM_QUOTED[0], "Parameters window head @0x198a08"
    assert len(PARAM_QUOTED) == 13 and len(PARAM_QUOTED) <= 15, "Parameters quoted x13 <=15"
    assert all(q in pwin for q in PARAM_QUOTED), "Parameters quoted subset of +-512 window exact"
    assert [r for r in pwin if r[3] in NAMES9[1:]] == [], "Parameters window: no whole value-name run"
    assert any(r[3] == "MpReadRegistryConfiguration" for r in pwin), "Parameters window has MpReadRegistryConfiguration"
    assert 0x1df858 - 0x198c08 == 0x46c50, "Parameters U to UTF16 seq head distance 0x46c50"
    # -- Task 2b: value-name +-256B windows, <=3 centres/name, <=20 quoted total
    assert all(len(v) <= 3 for v in CENTRES.values()), "value centres <=3/name"
    unionwins = []
    for name, centres in CENTRES.items():
        for c in centres:
            w = window(wruns, c, 256)
            assert len(w) == WINDOW_COUNTS[c], f"{name} window @{hex(c)} runs x{WINDOW_COUNTS[c]}"
            assert c in cw[name][0] or c in cw[name][1], f"{name} centre is a live hit"
            unionwins += w
            # no whole Parameters run and no Registry path run in ANY value window
            assert [r for r in w if r[3] == "Parameters"] == [], f"{name} @{hex(c)} no whole Parameters run"
            assert [r for r in w if r"\registry" in r[3].lower()] == [], f"{name} @{hex(c)} no Registry path run"
    assert len(VALUE_QUOTED) == 20 and len(VALUE_QUOTED) <= 20, "value quoted x20 <=20"
    assert all(q in unionwins for q in VALUE_QUOTED), "value quoted subset of designated +-256 windows exact"
    # UTF16 sequence: one +-256 window (@BoardDataFileName U) contains all 9 whole-U names + 2 defaults
    seqwin = window(wruns, 0x1df8c8, 256)
    seqnames = [r[3] for r in seqwin if r[3] in NAMES9[1:]]
    assert seqnames == ["NaNMaxReqs","FWFileName","BoardDataCtlFileName","BoardDataFileName","BoardDataFilePath","LoadDppBDF","MacLocation","DBFileName"], "UTF16 seq x8 names in one window order"
    assert [r for r in seqwin if r[3] in ("bdwlctl.bin","data.msc")] == [VALUE_QUOTED[3], VALUE_QUOTED[9]], "UTF16 seq defaults bdwlctl.bin/data.msc"
    # -- Task 3: queried-by-name verdicts
    for name in ("BoardDataFilePath","BoardDataFileName","MacLocation"):
        assert any(f"pMpRegParameters->{name}" in t for _,_,_,t in wruns), f"{name} JOINED pMpRegParameters log"
    for name in ("FWFileName","DBFileName"):
        assert any(f"scn->{name} path+nameFromRegKey" in t for _,_,_,t in wruns), f"{name} JOINED RegKey log"
    assert any(t == "BoarddataFileName registry exist failed,  get from DPP" for _,_,_,t in wruns), "BoardDataFileName JOINED registry-exist log @0x1f7838"
    # CI hit @0x1f7838 is case-variant Boarddata... (cs A x1 only @0x1f65dd)
    assert wlan.count(b"BoardDataFileName") == 1, "BoardDataFileName case-sensitive A x1 clarifier"
    for name in ISOLATED_UONLY:
        assert cw[name][0] == [] and len(cw[name][1]) == 1, f"{name} ISOLATED U-only"
    assert JOINED_LOG | ISOLATED_UONLY == set(NAMES9[1:]) and not (JOINED_LOG & ISOLATED_UONLY), "join partition x9 exact"
    assert all(len(cw[n][0]) + len(cw[n][1]) > 0 for n in NAMES9[1:]), "no ABSENT value name in qcwlan"
    # -- Task 4: qcsubsys cross-check, shared set
    shared8 = {n for n in NAMES8 if (cs[n][0] or cs[n][1]) and (cw[n][0] or cw[n][1])}
    assert shared8 == {"Parameters"}, "shared 8-name set qcsubsys+qcwlan == {Parameters}"
    assert cs[DERIVED] == ([], []), "DERIVED BoardDataFilePath absent qcsubsys"
    print(f"live OK: {VERDICT}; shas MATCH WIFILANE5 (qcwlan d0633f09 2604808B, qcsubsys ec282849 784600B); "
          "list source=tasked8+WIFILANE3s2c tails (DERIVED BoardDataFilePath); "
          "qcwlan census Parameters A50/U1, BoardDataFileName A2/U1, BoardDataCtl A0/U1, DBFileName A2/U1, FWFileName A2/U1, MacLocation A3/U1, LoadDppBDF A0/U1, NaNMaxReqs A0/U1, BoardDataFilePath A1/U1; "
          "Parameters +-512 window x26 head@0x198a08 Mp11Allocat..., quoted x13; value windows quoted x20<=20 centres<=3/name; "
          "joined-log: BoardDataFileName/BoardDataFilePath/MacLocation (pMpRegParameters), FWFileName/DBFileName (scn path+nameFromRegKey); "
          "isolated-U-only: BoardDataCtlFileName/LoadDppBDF/NaNMaxReqs; UTF16 seq @0x1df858 no Parameters; qcsubsys Parameters A1/U2, values x0; shared={Parameters}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            bad = copy.deepcopy(QCWLAN_CENSUS)
            bad["BoardDataFileName"] = (bad["BoardDataFileName"][0], [0x0])
            (TMP / "seed-table.txt").write_text(f"{VERDICT}\nmutated BoardDataFileName U->[0x0]\n{bad!r}\n")
            check_live(expect_wlan=bad)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
