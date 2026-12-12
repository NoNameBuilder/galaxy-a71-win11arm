#!/usr/bin/env python3
"""BLUETOOTHLANE11 harness: board5 verbatim + failed-board +-256B window + id variants + fuzz (stdlib).

Basis quoted from lane10 (scripts/test-bluetoothlane10.py): maximal runs A>=6/U>=4 lane9 basis in
qcbtfmuart7150.sys; board CI runs x5; window method lane9 (maximal runs overlapping [center-256,
center+256), start<HI and end>LO, offset-sorted); neighbors = prev/next maximal A-run in A-only
file order (lane10 task4 method). Token counts: CI byte-substring in lowered sys bytes, A-form =
tok bytes, U-form = tok utf16le bytes in lowered stream, overlapping step-1 offsets.
Seed: --seed flips board-total expectation 5->6 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane11/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane11"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE11-SYSOK-BOARD5-WIN13A13-CHEROKEE39-FUZZ12"
SOC = "SoC_INIT. Can't find the board id's nvm file, Open the dafault .bin file"
CENTER = 0x443A8
LO, HI = CENTER - 256, CENTER + 256
BOARD5 = [  # (off,end,form,text) lens 43/23/32/72/40; also-nvm flags F/F/F/T/T
    (0x443A8, 0x443D3, "A", "failed to get the board id, bt_error=0x%02X"),
    (0x443D8, 0x443EF, "A", "bt_hci_qca_get_board_id"),
    (0x443F0, 0x44410, "A", "boardIDMSB=0x%x, boardIDLSB=0x%x"),
    (0x4B0C0, 0x4B108, "A", SOC),
    (0x511E0, 0x51208, "U", "qcromebtboard_21.nvm")]
WINDOW13 = [
    (0x442A8, 0x442BD, "A", "4. Enable RTS failed."),
    (0x442C0, 0x442D4, "A", "5. Read OK. Test OK."),
    (0x442D8, 0x44307, "A", "Failed to get SoC version info, bt_error=0x%02X"),
    (0x44310, 0x4433B, "A", "Failed to set fm mute mode, bt_error=0x%02X"),
    (0x44340, 0x44372, "A", "bt_hci_qca_edl_patch_get_build_info, ByteReturn=%d"),
    (0x44380, 0x443A4, "A", "bt_hci_qca_edl_patch_get_build_info:"),
    (0x443A8, 0x443D3, "A", "failed to get the board id, bt_error=0x%02X"),
    (0x443D8, 0x443EF, "A", "bt_hci_qca_get_board_id"),
    (0x443F0, 0x44410, "A", "boardIDMSB=0x%x, boardIDLSB=0x%x"),
    (0x44418, 0x44423, "A", "status=0x%x"),
    (0x44428, 0x44451, "A", "bt_hci_qca_enhanced_power_control_enable "),
    (0x44458, 0x44480, "A", "bt_hci_qca_enhanced_power_control_enable"),
    (0x44488, 0x444BD, "A", "Failed to get WiPower charging status bt_error=0x%02X")]
TOKENS = [  # (tok, A offsets, U offsets) CI byte counts in lowered sys bytes
    ("board id", [0x443BA, 0x4B0D9], []),
    ("boardid", [0x443F0, 0x44401], []),
    ("board_id", [0x443E7], []),
    ("cherokee", [0x44A90, 0x49367, 0x4AB92, 0x4ABD9, 0x4AC02, 0x4AF0B, 0x4AF42, 0x4B485,
                  0x4B4BC, 0x4B616, 0x4B63F, 0x4B66A, 0x4B69D, 0x4B6D1, 0x4B72D, 0x4B87E,
                  0x4BA3E, 0x4BA56, 0x4BA6E, 0x4BA86, 0x4BA9E, 0x4BAB6, 0x51808, 0x51858,
                  0x51A96, 0x51B3E, 0x51BC6, 0x51F48, 0x51F90, 0x52228, 0x52248, 0x52298,
                  0x52860, 0x528B0, 0x52998, 0x529B8, 0x52A20, 0x52B13, 0x52B8C], [])]
SL_LO, SL_HI = 0x44000, 0x52000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def find_all(data, pat):
    out, i = [], 0
    while True:
        j = data.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1
def board_count(data):
    return sum(1 for r in allruns(data) if "board" in r[3].lower())

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); runs = allruns(sd)
    # Task 1: board5 full
    print("TASK1 board5: maximal runs A>=6/U>=4 containing 'board' CI, ALL rows offset/form/full-text:")
    bd = [r for r in runs if "board" in r[3].lower()]
    exp_n = 6 if flip_first else 5
    assert len(bd) == exp_n, f"board runs x{exp_n} (baseline x5; seed flips to 6)"
    assert bd == BOARD5, "board5 table exact (offset/end/form/text)"
    for s, e, enc, t in bd:
        print(f"  BOARD @{hex(s)}..{hex(e)} {enc} len={e-s} also-nvm={'YES' if 'nvm' in t.lower() else 'no'} {t!r}")
    assert [("nvm" in t.lower()) for _, _, _, t in bd] == [False, False, False, True, True], "also-nvm flags F/F/F/T/T exact"
    assert bd[3][3] == SOC, "SoC sentence confirm in board5 @0x4b0c0"
    print("  BOARD5 lens 43/23/32/72/40; SoC sentence row4 A@0x4b0c0 CONFIRMED")
    # Task 2: failed-board window
    print(f"TASK2 failed-board window [{hex(LO)},{hex(HI)}) center A@0x443a8 run start (re-derived): maximal runs overlapping window:")
    win = [r for r in runs if r[0] < HI and r[1] > LO]
    assert win == WINDOW13, "window13 table exact"
    cnt = Counter(enc for _, _, enc, _ in win)
    assert dict(cnt) == {"A": 13}, "window per-form A13/U0 exact"
    c_bin = sum(1 for r in win if re.search(r"\.bin|\.tlv", r[3], re.I))
    c_pct = sum(1 for r in win if "%" in r[3])
    c_nvm = sum(1 for r in win if "nvm" in r[3].lower())
    c_brd = sum(1 for r in win if "board" in r[3].lower())
    assert (c_bin, c_pct, c_nvm, c_brd) == (0, 7, 0, 3), "window classes bintlv0/pct7/nvm0/board3 exact"
    for s, e, enc, t in win[:15]:
        print(f"  WIN @{hex(s)}..{hex(e)} {enc} {t!r}")
    print(f"  WIN counts total={len(win)} A={cnt['A']} U={cnt.get('U',0)} contains-.bin|.tlv={c_bin} contains-%={c_pct} contains-nvmCI={c_nvm} contains-boardCI={c_brd}")
    aruns_only = [(s, e, t) for s, e, enc, t in runs if enc == "A"]
    idx = [i for i, r in enumerate(aruns_only) if r[0] == CENTER][0]
    prev_r, next_r = aruns_only[idx - 1], aruns_only[idx + 1]
    assert prev_r == (0x44380, 0x443A4, "bt_hci_qca_edl_patch_get_build_info:"), "prev A-run exact"
    assert next_r == (0x443D8, 0x443EF, "bt_hci_qca_get_board_id"), "next A-run exact"
    print(f"  NB prev-A @{hex(prev_r[0])} {prev_r[2][:80]!r} (<=80c)")
    print(f"  NB next-A @{hex(next_r[0])} {next_r[2][:80]!r} (<=80c)")
    # Task 3: board-id variants
    print("TASK3 board-id token variants: CI byte-substring counts in lowered sys bytes (A=tok bytes, U=tok utf16le in lowered):")
    low = sd.lower()
    for tok, wa, wu in TOKENS[:3]:
        oa = find_all(low, tok.encode()); ou = find_all(low, tok.encode("utf-16le"))
        assert oa == wa and ou == wu, f"{tok!r} offsets exact"
        print(f"  TOK {tok!r} A-form count={len(oa)} offsets={[hex(x) for x in oa]} U-form count={len(ou)}")
    print("  TOK table: 'board id' A2/U0, 'boardid' A2/U0, 'board_id' A1/U0")
    # Task 4: cherokee run + counts
    print("TASK4 FdoDevDownLoadNVM_cherokee run @0x4af30 re-extract + cherokee byte counts:")
    ch = [r for r in runs if r[0] == 0x4AF30 and r[2] == "A"]
    assert len(ch) == 1 and ch[0][3] == "FdoDevDownLoadNVM_cherokee" and ch[0][1] - ch[0][0] == 26, "cherokee run verbatim/len26 MATCH lane10 (no drift)"
    print(f"  CHER A@0x4af30 len={ch[0][1]-ch[0][0]} text={ch[0][3]!r} MATCH lane10 token (no drift)")
    tok, wa, wu = TOKENS[3]
    oa = find_all(low, tok.encode()); ou = find_all(low, tok.encode("utf-16le"))
    assert oa == wa and ou == wu, "cherokee offsets exact x39"
    print(f"  TOK 'cherokee' A-form count={len(oa)} U-form count={len(ou)} A-offsets-head={[hex(x) for x in oa[:5]]}")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB21) mutated sys-slice copies x12 (6 trunc + 6 flip in board-window bytes) -> run extractor")
    buf = sd[SL_LO:SL_HI]
    base_b = board_count(buf)
    assert base_b == 5, f"slice baseline board-CI count x5 verbatim {base_b}"
    rng = random.Random(0xB21); cases = []
    hot = [s - SL_LO for s, _, _, _ in BOARD5]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(-128, 129)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}nearboard", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx2, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx2:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = board_count(cp.read_bytes()); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 5 + 5, f"fuzz {nm} bounded board={c}"
        print(f"  FUZZ {nm} len={len(data)} boardCI->{c} (base5) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces board5 count x5 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; window13 A13 classes 0/7/0/3, cherokee A39/U0")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: board-total expectation 5->6\n")
            check_live(flip_first=True)  # must FAIL at Task1 board assert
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
