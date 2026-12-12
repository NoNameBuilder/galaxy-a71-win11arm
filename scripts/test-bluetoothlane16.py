#!/usr/bin/env python3
"""BLUETOOTHLANE16 harness: Enable/DisableSlimbus census + ++/-- suffix census + tail window + fuzz (stdlib).

Basis quoted from lane15 (scripts/test-bluetoothlane15.py): maximal A-runs>=6 lane9 basis in
qcbtfmuart7150.sys; SlimBus43 set; outside-6 Enable/Disable tail rows. Suffix method: full-text
endswith('++') / endswith('--') else bare (space-before-++ texts still end '++').
Tail window method task4: A-runs with START in [0x52b00,0x53400) (overlapping set verified equal).
Byte counts: exact-case overlapping count data.count(tok) (non-overlapping str.count; each token
occurs once per run so counts coincide with in-run occ, stated). Seed: --seed flips Enable-count 3->4.
Scratch tmp/phase-bluetoothlane16/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane16"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE16-SYSOK-EN3DIS2-PP9MM7-TAIL60-FUZZ12"
ENABLE3 = [(0x52FC8, "EnableSlimbus++"), (0x52FF8, "EnableSlimbus"), (0x53008, "EnableSlimbus--")]
DISABLE2 = [(0x53018, "DisableSlimbus++"), (0x53030, "DisableSlimbus--")]
PP9 = [(0x4C9A8, "IOCTL_BTFTM_HCI_WRITE:++"), (0x4CAC0, "IOCTL_BTFTM_HCI_READ++"),
       (0x51808, "Cherokee_SlimBusQueryInterface ++"), (0x51F48, "Cherokee_SlimBusAudioStart ++"),
       (0x52248, "Cherokee_SlimBusAudioStop ++"), (0x52FC8, "EnableSlimbus++"),
       (0x53018, "DisableSlimbus++"), (0x58C00, "ShowRecList: dump++"),
       (0x58E68, "SaveCoexSendData++")]
MM7 = [(0x4C9E0, "IOCTL_BTFTM_HCI_WRITE--"), (0x52228, "Cherokee_SlimBusAudioStart --"),
       (0x52860, "Cherokee_SlimBusAudioStop --"), (0x53008, "EnableSlimbus--"),
       (0x53030, "DisableSlimbus--"), (0x58D20, "ShowRecList:dump--"),
       (0x58E80, "SaveCoexSendData--")]
TAIL_LO, TAIL_HI = 0x52B00, 0x53400
TAIL_FIRST20 = [  # (offset, len, text) first-20 A-runs starting in tail window (of 60)
    (0x52B00, 31, "slimbus_slave_read_cherokee_reg"),
    (0x52B20, 79, "LoopCount=0x%x, LogicalAdd=0x%x, Register=0x%x, RegisterValue=0x%x, Status=0x%x"),
    (0x52B78, 32, "slimbus_slave_write_cherokee_reg"),
    (0x52BA0, 63, "channelHandle=0x%x, flowType=0x%x, portHandle=0x%x, status=0x%x"),
    (0x52BE8, 37, "slimbus_slave_connect_port_to_channel"),
    (0x52C10, 11, "status=0x%x"), (0x52C20, 12, "btsnoop_Init"),
    (0x52C30, 23, "btsnoop_FileOpen failed"), (0x52C48, 19, "btsnoop_FileOpen OK"),
    (0x52C60, 25, "btsnoop_SaveFileHeader OK"),
    (0x52C80, 78, "\\DosDevices\\C:\\Data\\ProgramData\\btsnoopHCI_%4d%02d%02d_%02d-%02d-%02d-%03d.log"),
    (0x52CD0, 46, "btsnoopHCI_%4d%02d%02d_%02d-%02d-%02d-%03d.log"),
    (0x52D00, 27, "btsnoop thread context=%x ."),
    (0x52D20, 46, "\\DosDevices\\C:\\Data\\ProgramData\\btsnoopHCI.log"),
    (0x52D50, 14, "btsnoopHCI.log"),
    (0x52D60, 35, "HCI_VS_MSFT_READ_SUPPORTED_FEATURES"),
    (0x52D88, 29, "HandleMsftBluetoothExtCommand"),
    (0x52DA8, 44, "HCI_VS_MSFT_AVDTP_CAPABILITIES_CONFIGURATION"),
    (0x52DD8, 79, "HCI_VS_MSFT_AVDTP_CAPABILITIES_CONFIGURATION, data buffer is small,truncate it."),
    (0x52E30, 38, "A2dpSendPacketToPdo failed status=0x%x")]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data):
    return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
def suffix(t): return "++" if t.endswith("++") else ("--" if t.endswith("--") else "bare")

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); ar = aruns(sd)
    # Task 1: Enable/DisableSlimbus exact-case census
    print("TASK1 Enable/DisableSlimbus census: maximal A-runs>=6 containing exact-case token; suffix by endswith ++/--/bare:")
    en = [(s, t) for s, _, t in ar if "EnableSlimbus" in t]
    dis = [(s, t) for s, _, t in ar if "DisableSlimbus" in t]
    exp_en = 4 if flip_first else 3
    assert len(en) == exp_en, f"EnableSlimbus runs x{exp_en} (baseline x3; seed flips to 4)"
    assert en == ENABLE3 and dis == DISABLE2, "Enable3/Disable2 tables exact"
    assert [suffix(t) for _, t in en] == ["++", "bare", "--"], "Enable suffixes ++/bare/-- exact"
    assert [suffix(t) for _, t in dis] == ["++", "--"], "Disable suffixes ++/-- exact (no bare)"
    for s, t in en: print(f"  EN @{hex(s)} suffix={suffix(t)} {t!r}")
    for s, t in dis: print(f"  DIS @{hex(s)} suffix={suffix(t)} {t!r}")
    print(f"  EN count={len(en)} DIS count={len(dis)} (rows <=20 total: 5)")
    # Task 2: suffix census whole sys
    print("TASK2 suffix census whole sys: A-runs>=6 ending '++' / '--' (endswith on full text) + SlimBus-CI intersections:")
    pp = [(s, t) for s, _, t in ar if t.endswith("++")]
    mm = [(s, t) for s, _, t in ar if t.endswith("--")]
    assert pp == PP9 and mm == MM7, "++ x9 / -- x7 tables exact"
    assert len({t for _, t in pp}) == 9, "++ distinct texts x9 (<=15 verbatim all below)"
    for s, t in pp: print(f"  PP @{hex(s)} {t!r}")
    for s, t in mm: print(f"  MM @{hex(s)} {t!r}")
    pp_slim = sum(1 for _, t in pp if "slimbus" in t.lower())
    mm_slim = sum(1 for _, t in mm if "slimbus" in t.lower())
    assert (pp_slim, mm_slim) == (5, 4), "SlimBusCI intersections ++5/--4 exact"
    print(f"  SUF ending-++ x{len(pp)} ending-- x{len(mm)}; SlimBusCI subset ++ x{pp_slim} -- x{mm_slim}")
    # Task 3: bare forms + byte reconcile
    print("TASK3 bare-form check: full-text equality 'EnableSlimbus'/'DisableSlimbus' + byte exact-case counts vs in-run occ:")
    bare_en = [(s, t) for s, _, t in ar if t == "EnableSlimbus"]
    bare_dis = [(s, t) for s, _, t in ar if t == "DisableSlimbus"]
    assert bare_en == [(0x52FF8, "EnableSlimbus")] and bare_dis == [], "bare Enable x1 @0x52ff8, bare Disable x0 exact"
    byte_en, byte_dis = sd.count(b"EnableSlimbus"), sd.count(b"DisableSlimbus")
    inrun_en = sum(t.count("EnableSlimbus") for _, _, t in ar)
    inrun_dis = sum(t.count("DisableSlimbus") for _, _, t in ar)
    assert (byte_en, inrun_en, byte_dis, inrun_dis) == (3, 3, 2, 2), "byte CS == in-run occ (EN3/DIS2) exact"
    print(f"  BARE EnableSlimbus x{len(bare_en)} offsets={[hex(s) for s,_ in bare_en]} DisableSlimbus x{len(bare_dis)}")
    print(f"  BYTE exact-case A-form EnableSlimbus={byte_en} (in-run occ={inrun_en}) DisableSlimbus={byte_dis} (in-run occ={inrun_dis}) reconciled")
    # Task 4: tail window
    print(f"TASK4 tail window [{hex(TAIL_LO)},{hex(TAIL_HI)}): maximal A-runs>=6 with START in window (overlapping set verified equal):")
    tail = [r for r in ar if TAIL_LO <= r[0] < TAIL_HI]
    ov = [r for r in ar if r[0] < TAIL_HI and r[1] > TAIL_LO]
    assert tail == ov and len(tail) == 60, "tail start-in == overlapping x60 exact"
    assert [(s, e - s, t) for s, e, t in tail[:20]] == TAIL_FIRST20, "tail first20 exact"
    for s, e, t in tail[:20]:
        print(f"  TAIL @{hex(s)} len={e-s} {t[:100]!r}")
    print(f"  TAIL first20 of x60 logged (full60 asserted by count+offset-order; last @{hex(tail[-1][0])} {tail[-1][2][:60]!r})")
    c_slim = sum(1 for r in tail if "slimbus" in r[2].lower())
    c_en = sum(1 for r in tail if "enable" in r[2].lower())
    c_dis = sum(1 for r in tail if "disable" in r[2].lower())
    assert (c_slim, c_en, c_dis) == (8, 3, 2), "tail classes SlimBus8/Enable3/Disable2 exact"
    print(f"  TAIL counts total={len(tail)} SlimBusCI={c_slim} EnableCI={c_en} DisableCI={c_dis}")
    # Task 5: fuzz on tail slice
    print("TASK5 FUZZ rng=random.Random(0xB26) mutated tail-slice copies x12 (6 trunc + 6 flip in tail bytes) -> extractor:")
    buf = sd[TAIL_LO:TAIL_HI]
    def en_count(data): return sum(1 for _, _, t in aruns(data) if "EnableSlimbus" in t)
    def dis_count(data): return sum(1 for _, _, t in aruns(data) if "DisableSlimbus" in t)
    base = (en_count(buf), dis_count(buf))
    assert base == (3, 2), f"tail-slice baseline Enable3/Disable2 verbatim {base}"
    rng = random.Random(0xB26); cases = []
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"tail-trunc{i}@{cut}", buf[:cut]))
    hot = [o - TAIL_LO for o, _ in ENABLE3 + DISABLE2]
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(-32, 33)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"tail-flip{i}nearEN", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = (en_count(cp.read_bytes()), dis_count(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 8 and c[1] <= 7 and len(aruns(cp.read_bytes())) <= 65, f"fuzz {nm} bounded {c}"
        print(f"  FUZZ {nm} len={len(data)} (Enable,Disable)->{c} (base(3,2)) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces task1 Enable-count x3 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; EN ++/bare/--, DIS ++/--, ++9/--7, tail60")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: EnableSlimbus-count expectation 3->4\n")
            check_live(flip_first=True)  # must FAIL at Task1 Enable assert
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
