#!/usr/bin/env python3
"""BLUETOOTHLANE10 harness: sys %w/%W wide-format census + board/nvm CI run census + fuzz (stdlib).

Basis quoted from lane9 (scripts/test-bluetoothlane9.py): maximal runs A>=6 (ASCII [\\x20-\\x7e]{6,}) /
U>=4 ((?:[\\x20-\\x7e]\\x00){4,} UTF16LE) in qcbtfmuart7150.sys, offset-sorted; sys cf02bd6e...406280B.
%w matching is CASE-SENSITIVE '%w'; '%W' counted separately case-sensitive. Wide token regex
r'%w[A-Za-z]?' (the %w plus following conversion letter when alpha, else bare %w).
board/nvm matching CI substring on decoded run text. Nvm classes are overlapping occurrence
counts over nvm-CI runs: contains-.bin (CI) / contains-%w (CS) / contains-space.
Neighbors task4: previous/next maximal A-run in A-only offset order around @0x4b0a8 run.
Seed: --seed flips %w-total expectation 11->12 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane10/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane10"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE10-SYSOK-PCTW11A-PCTW0-BOARD5-NVM53-WZ20NODRIFT-FUZZ15"
SOC = "SoC_INIT. Can't find the board id's nvm file, Open the dafault .bin file"
WZ_OFF = 0x4B0A8
WZ_TEXT = "Nvm file path is %wZ"
# (offset, form, text, wide-token via r'%w[A-Za-z]?')
PCTW11 = [
    (0x47D60, "A", "DriverDeviceAdd, The deivce id is %ws", "%ws"),
    (0x49580, "A", "FdoOpenDevice, Target device name: %wZ.", "%wZ"),
    (0x4A878, "A", "SoC_INIT, Patch file path is %wZ", "%wZ"),
    (0x4AA00, "A", "SoC_INIT, Nvm file path is %wZ", "%wZ"),
    (0x4AF18, "A", "NVM file path = %ws", "%ws"),
    (0x4B0A8, "A", "Nvm file path is %wZ", "%wZ"),
    (0x4B490, "A", "Patch file path = %ws", "%ws"),
    (0x4B588, "A", "Patch file path is %wZ", "%wZ"),
    (0x51260, "A", "SoC_INIT, Config file path is %wZ", "%wZ"),
    (0x51340, "A", "SoC_INIT, Patch file path is %wZ", "%wZ"),
    (0x5F960, "A", "p%w+q4", "%w")]
BOARD5 = [
    (0x443A8, "A", "failed to get the board id, bt_error=0x%02X"),
    (0x443D8, "A", "bt_hci_qca_get_board_id"),
    (0x443F0, "A", "boardIDMSB=0x%x, boardIDLSB=0x%x"),
    (0x4B0C0, "A", SOC),
    (0x511E0, "U", "qcromebtboard_21.nvm")]
NVM_FIRST20 = [  # distinct nvm-CI run texts, first-20 in offset order (of 50 distinct)
    "Failed to send NVM_ACCESS_SET command to controller, Tag = 0x%02X, %d, Length = %d, error = 0x%X, BytesRet = %d.",
    "QCOM\\BT_NVMTAG36.PROVISION",
    "NVMTAG36 Response: ReturnStatus=0x%x, ExpectedBufferSize=0x%x, REQRESP_DATA buffer size=0x%x",
    "NVMTAG36, haven't saved the dpp data to global variable. ",
    "NVMTAG36 Responsestatus = 0x%x!",
    "QCOM\\BT_NVMTAG83.PROVISION",
    "NVMTAG83 Response: ReturnStatus=0x%x, ExpectedBufferSize=0x%x, REQRESP_DATA buffer size=0x%x",
    "NVMTAG83, haven't saved the dpp data to global variable. ",
    "NVMTAG83 Responsestatus = 0x%x!",
    "SetNVMTag36_DppData", "SetNVMTag83_DppData", "SetNVMTag36", "SetNVMTag83", "SetNVMTag192",
    "length invalid. nvm_length=%d, nvm_index=%d, nvm_ptr->tag_len=%d ",
    "SetNVMTag", "nvm_length = %d.", "Got Tag %d from NVM data.",
    "length mis-match nvm_ptr->tag_len=%d,  TagLength=%d.", "NVMTAG6"]
NVM_DISTINCT50 = {
    "%s do not exist, skip download nvm, status = 0x%x", "+FdoDevDownLoadNVM_cherokee",
    "+FdoDevDownLoadNVM_rome_1", "6NVMTAG64", "Change nvm baud rate to registry setting.",
    "DownLoadNVM fail, error = 0x%8X",
    "Failed to send NVM_ACCESS_SET command to controller, Tag = 0x%02X, %d, Length = %d, error = 0x%X, BytesRet = %d.",
    "FdoDevDownLoadNVM_cherokee", "FdoDevDownLoadNVM_rome_1", "Got Tag %d from NVM data.",
    "NVM TLV include BT TAG and FM TAG! ", "NVM TLV include BT TAG! ", "NVM TLV include FM TAG! ",
    "NVM baud rate and registry baud rate have same baud rate.",
    "NVM baud rate index=%d, registry baud rate index=%d .", "NVM download failed, status = %8X",
    "NVM downloaded successfully.", "NVM file loaded and parsed successfully. gNumOfTags = %d",
    "NVM file path = %ws", "NVMTAG192", "NVMTAG200", "NVMTAG36",
    "NVMTAG36 Response: ReturnStatus=0x%x, ExpectedBufferSize=0x%x, REQRESP_DATA buffer size=0x%x",
    "NVMTAG36 Responsestatus = 0x%x!", "NVMTAG36, haven't saved the dpp data to global variable. ",
    "NVMTAG6", "NVMTAG64", "NVMTAG83",
    "NVMTAG83 Response: ReturnStatus=0x%x, ExpectedBufferSize=0x%x, REQRESP_DATA buffer size=0x%x",
    "NVMTAG83 Responsestatus = 0x%x!", "NVMTAG83, haven't saved the dpp data to global variable. ",
    "Nvm file path is %wZ", "QCOM\\BT_NVMTAG36.PROVISION", "QCOM\\BT_NVMTAG83.PROVISION",
    "SetNVMBaudRate", "SetNVMTag", "SetNVMTag192", "SetNVMTag36", "SetNVMTag36_DppData",
    "SetNVMTag83", "SetNVMTag83_DppData", "SoC_INIT, Nvm file path is %wZ", SOC,
    "length invalid. nvm_length=%d, nvm_index=%d, nvm_ptr->tag_len=%d ",
    "length mis-match nvm_ptr->tag_len=%d,  TagLength=%d.", "nvm_length = %d.",
    "nvm_tlv_3.0.bin", "nvm_tlv_3.2.bin", "qcromebtboard_21.nvm",
    "use the default BT addr in the NVM file"}
SL_LO, SL_HI = 0x44000, 0x60000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def census(data):
    rs = allruns(data)
    return (sum(1 for r in rs if "%w" in r[3]), sum(1 for r in rs if "%W" in r[3]),
            sum(1 for r in rs if "board" in r[3].lower()), sum(1 for r in rs if "nvm" in r[3].lower()))

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH (drift headline if FAIL)"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); runs = allruns(sd)
    # Task 1: %w / %W census
    print("TASK1 wide-format census: maximal runs A>=6/U>=4 containing '%w' (case-sensitive); '%W' counted separately (CS)")
    tok_re = re.compile(r"%w[A-Za-z]?")
    pw = [(s, enc, t, tok_re.findall(t)) for s, _, enc, t in runs if "%w" in t]
    exp_n = 12 if flip_first else 11
    assert len(pw) == exp_n, f"%w runs x{exp_n} (baseline x11; seed flips to 12)"
    assert [(s, enc, t) for s, enc, t, _ in pw] == [(o, f, t) for o, f, t, _ in PCTW11], "%w runs table exact"
    assert [tk[0] for *_, tk in pw] == [w for _, _, _, w in PCTW11], "%w wide-tokens exact (%ws x3, %wZ x7, bare %w x1)"
    cntw = Counter(enc for _, enc, _, _ in pw)
    assert dict(cntw) == {"A": 11}, "%w per-form A11/U0 exact"
    pW = [r for r in runs if "%W" in r[3]]
    assert pW == [], "%W runs x0 exact (both forms)"
    for s, enc, t, tk in pw:
        print(f"  PCTW @{hex(s)} {enc} token={tk} {t!r}")
    print(f"  PCTW counts total={len(pw)} A={cntw.get('A',0)} U={cntw.get('U',0)}; PCTW-upper counts total=0 A=0 U=0")
    ext = [(s, t) for s, _, t in [(r[0], r[2], r[3]) for r in runs if "%w" in r[3]]
           if re.search(r"\.(bin|tlv|dat)", t, re.I)]
    assert ext == [], "%w runs with file-ext token (.bin/.tlv/.dat CI) x0 exact"
    print(f"  PCTW file-ext-token runs x0 (no %w run text contains .bin/.tlv/.dat)")
    # Task 2: board CI
    print("TASK2 board CI census: maximal runs containing 'board' CI substring")
    bd = [(s, e2, enc, t) for s, e2, enc, t in runs if "board" in t.lower()]
    assert [(s, enc, t) for s, _, enc, t in bd] == BOARD5, "board runs table exact x5"
    cntb = Counter(enc for _, _, enc, _ in bd)
    assert dict(cntb) == {"A": 4, "U": 1}, "board per-form A4/U1 exact"
    for s, _, enc, t in bd[:12]:
        print(f"  BOARD @{hex(s)} {enc} {t!r}")
    both = [(s, enc) for s, _, enc, t in bd if "nvm" in t.lower()]
    assert both == [(0x4B0C0, "A"), (0x511E0, "U")], "board+nvm runs x2 exact"
    soc_in = any(s == 0x4B0C0 and t == SOC for s, _, _, t in bd)
    assert soc_in, "SoC sentence present in board set"
    print(f"  BOARD counts total={len(bd)} A={cntb['A']} U={cntb['U']}; also-nvm x{len(both)} {[(hex(s), e) for s, e in both]}; SoC-sentence in-set=YES @0x4b0c0")
    # Task 3: nvm CI
    print("TASK3 nvm CI census: maximal runs containing 'nvm' CI substring; classes overlapping occ counts")
    nv = [(s, e2, enc, t) for s, e2, enc, t in runs if "nvm" in t.lower()]
    assert len(nv) == 53, "nvm occ x53 exact"
    cntn = Counter(enc for _, _, enc, _ in nv)
    assert dict(cntn) == {"A": 42, "U": 11}, "nvm per-form A42/U11 exact"
    distinct = {t for _, _, _, t in nv}
    assert len(NVM_DISTINCT50) == 50 and distinct == NVM_DISTINCT50, "nvm distinct texts x50 exact set"
    first20 = []
    for _, _, _, t in nv:
        if t not in first20: first20.append(t)
    assert first20[:20] == NVM_FIRST20, "nvm distinct first20 (offset-order) exact"
    print(f"  NVM counts occ={len(nv)} A={cntn['A']} U={cntn['U']} distinct={len(distinct)}")
    print(f"  NVM distinct first20 offset-order (<=20 listed): {NVM_FIRST20}")
    c_bin = sum(1 for r in nv if ".bin" in r[3].lower())
    c_w = sum(1 for r in nv if "%w" in r[3])
    c_sp = sum(1 for r in nv if " " in r[3])
    assert (c_bin, c_w, c_sp) == (5, 3, 27), "nvm classes .bin5/%w3/space27 exact (occ, overlapping)"
    print(f"  NVM classes (overlapping occ): contains-.bin CI x{c_bin}, contains-%w CS x{c_w}, contains-space x{c_sp}")
    soc_nvm = [(s, enc) for s, _, enc, t in nv if t == SOC]
    assert soc_nvm == [(0x4B0C0, "A")], "SoC membership in nvm set @0x4b0c0 A"
    print(f"  NVM SoC-sentence membership=YES A@0x4b0c0 (offset {hex(soc_nvm[0][0])})")
    # Task 4: %wZ neighbor pair
    print("TASK4 Nvm-%wZ run re-extract + adjacent A-runs (A-only offset order, +-1 run-index)")
    wz = [r for r in runs if r[0] == WZ_OFF and r[2] == "A"]
    assert len(wz) == 1 and wz[0][3] == WZ_TEXT and wz[0][1] - wz[0][0] == 20, "%wZ run verbatim/len20 MATCH lane9 (no drift)"
    print(f"  WZ A@{hex(WZ_OFF)} len={wz[0][1]-wz[0][0]} text={WZ_TEXT!r} MATCH lane9 token (no drift)")
    aruns_only = [(s, e2, t) for s, e2, enc, t in runs if enc == "A"]
    idx = [i for i, r in enumerate(aruns_only) if r[0] == WZ_OFF][0]
    prev_r, next_r = aruns_only[idx - 1], aruns_only[idx + 1]
    assert prev_r[2] == "FdoDevDownLoadNVM_cherokee" and prev_r[0] == 0x4AF30, "prev A-run exact"
    assert next_r[2] == SOC and next_r[0] == 0x4B0C0, "next A-run = SoC sentence exact"
    print(f"  NB prev-A @{hex(prev_r[0])} {prev_r[2][:80]!r} (<=80c)")
    print(f"  NB next-A @{hex(next_r[0])} {next_r[2][:80]!r} (<=80c)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB20) mutated sys-slice copies (flips in %w/board run bytes + truncations) x15 -> census extractor")
    buf = sd[SL_LO:SL_HI]
    base = census(buf)
    assert base == (11, 0, 5, 53), f"slice baseline census verbatim %w11/%W0/board5/nvm53 {base}"
    rng = random.Random(0xB20); cases = []
    hot = [s - SL_LO for s, _, _, _ in pw] + [s - SL_LO for s, _, _, _ in bd]
    for i in range(8):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(7):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(-64, 65)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}nearhot", bytes(m)))
    assert len(cases) == 15
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx2, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx2:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = census(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and all(c[k] <= base[k] + 5 for k in range(4)), f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} census(pctw,pctW,board,nvm)->{c} (base{base}) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x15 no crash/hang total {tot:.3f}s; baseline reproduces task1 %w-count x11 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; %w A11 %W0 board A4/U1 nvm A42/U11")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: %w-total expectation 11->12\n")
            check_live(flip_first=True)  # must FAIL at Task1 %w assert
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
