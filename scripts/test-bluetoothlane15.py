#!/usr/bin/env python3
"""BLUETOOTHLANE15 harness: SlimBus outside-6 tail + SlimBusAudio-6 table + slave-10 + fuzz (stdlib).

Basis quoted from lane14 (scripts/test-bluetoothlane14.py): SlimBus maximal A>=6/U>=4 runs containing
'slimbus' CI x43 all-A in qcbtfmuart7150.sys, cherokee geography bounds [0x44a90,0x52b78] inclusive,
Audio CI x6. Outside-6 = slimbus runs with offset > 0x52b78 (lane12 cherokee max start).
Suffix method (task3): text endswith ' ++' -> '++', elif endswith ' --' -> '--', else 'bare';
Start/Stop by exact-case 'AudioStart'/'AudioStop' substring. Enable/Disable/read/write flags
are CI substring tests on lower() text (note 'disable' does not contain 'enable').
Seed: --seed flips slimbus-total expectation 43->44 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane15/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane15"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE15-SYSOK-SLIM43-OUT6-AUD6-GAPS-FUZZ12"
SLIM43 = [  # (offset, len, text) offset-sorted slimbus A-runs x43 (lane14 basis)
    (0x44B20, 62, "SlimBus communicate normally, change the event status to 0x0. "),
    (0x4A038, 46, "Registry Slimbus pnp Call back fail, error:%X."),
    (0x4A2C0, 44, "Unregister Slimbus pnp Call back, status: %X"),
    (0x4CCF8, 25, "IOCTL_BTFTM_TEST_SLIMBUS."),
    (0x4CD30, 33, "Slimbus interface open status=%d."),
    (0x4CD58, 24, "IOCTL_BTFTM_TEST_SLIMBUS"),
    (0x4CD78, 36, "SlimbusPinConnectivityTestResult=%d."),
    (0x4CE60, 39, "IOCTL_BTHHFP_SLIMBUS_SLAVE_DEVICE_START"),
    (0x4D088, 38, "IOCTL_BTHHFP_SLIMBUS_SLAVE_DEVICE_STOP"),
    (0x4D1D8, 51, "slimbus interface close. Complete request directly."),
    (0x51808, 33, "Cherokee_SlimBusQueryInterface ++"),
    (0x51858, 30, "Cherokee_SlimBusQueryInterface"),
    (0x518A0, 50, "Query slimbus driver interface failure status=0x%x"),
    (0x518D8, 74, "Query slimbus driver interface successfully status=0x%x, phyAddress=0x%x ."),
    (0x51930, 33, "notificationSlimbusChangeCallback"),
    (0x519E8, 56, "Get the right slimbus instance already, return directly."),
    (0x51A30, 26, "SlimbusIoTargetQueryRemove"),
    (0x51A50, 29, "SlimbusIoTargetRemoveComplete"),
    (0x51A70, 29, "SlimbusIoTargetRemoveCanceled"),
    (0x51AD8, 25, "slimbus_slave_port_enable"),
    (0x51C98, 27, "slimbus_sharedChannel_alloc"),
    (0x51CD8, 28, "slimbus_sharedChannel_enable"),
    (0x51D30, 38, "slimbus_slave_next_define_data_channel"),
    (0x51D88, 32, "slimbus_slave_do_reconfigure_now"),
    (0x51E30, 34, "slimbus_slave_alloc_resource_group"),
    (0x51F48, 29, "Cherokee_SlimBusAudioStart ++"),
    (0x51F90, 26, "Cherokee_SlimBusAudioStart"),
    (0x52228, 29, "Cherokee_SlimBusAudioStart --"),
    (0x52248, 28, "Cherokee_SlimBusAudioStop ++"),
    (0x52298, 25, "Cherokee_SlimBusAudioStop"),
    (0x52860, 28, "Cherokee_SlimBusAudioStop --"),
    (0x528B0, 34, "Cherokee_SlimBusGetSlavePortHandle"),
    (0x52998, 26, "Cherokee_SlimBusOpenDevice"),
    (0x529B8, 27, "Cherokee_SlimBusCloseDevice"),
    (0x52A20, 29, "Cherokee_SlimBusGetLogicalAdd"),
    (0x52B00, 31, "slimbus_slave_read_cherokee_reg"),
    (0x52B78, 32, "slimbus_slave_write_cherokee_reg"),
    (0x52BE8, 37, "slimbus_slave_connect_port_to_channel"),
    (0x52FC8, 15, "EnableSlimbus++"),
    (0x52FF8, 13, "EnableSlimbus"),
    (0x53008, 15, "EnableSlimbus--"),
    (0x53018, 16, "DisableSlimbus++"),
    (0x53030, 16, "DisableSlimbus--")]
GEO_MAX = 0x52B78
SL_LO, SL_HI = 0x44000, 0x54000

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def slim_runs(data):
    return [r for r in allruns(data) if "slimbus" in r[3].lower()]
def audio_runs(data):
    return [r for r in slim_runs(data) if "slimbusaudio" in r[3].lower()]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes()
    # Task 1: Slim43 full table
    print("TASK1 SlimBus43 re-derive (offset-sorted 43 rows offset/len/text <=100c truncate-stated; max len74):")
    sl = slim_runs(sd)
    exp_n = 44 if flip_first else 43
    assert len(sl) == exp_n, f"slimbus runs x{exp_n} (baseline x43; seed flips to 44; drift headline if !=43)"
    assert sl == [(o, o + ln, "A", t) for o, ln, t in SLIM43], "slimbus43 table exact (lane14 MATCH, no drift)"
    for i, (s, e, enc, t) in enumerate(sl, 1):
        print(f"  SLIM[{i}] @{hex(s)} {enc} len={e-s} {t[:100]!r}")
    print(f"  SLIM43 set MATCH lane14 (no drift): x{len(sl)} rows logged")
    # Task 2: outside-6 tail
    print("TASK2 outside-geography x6 (slimbus offset > 0x52b78): ALL texts verbatim + Enable/Disable CI flags:")
    out6 = [r for r in sl if r[0] > GEO_MAX]
    assert len(out6) == 6 and out6[0][0] == 0x52BE8 and out6[-1][0] == 0x53030, "outside6 x6 range 0x52be8..0x53030 exact"
    exp_flags = [(False, False), (True, False), (True, False), (True, False), (False, True), (False, True)]
    got_flags = [("enable" in t.lower(), "disable" in t.lower()) for _, _, _, t in out6]
    assert got_flags == exp_flags, "outside6 Enable/Disable flags exact (Enable3 Disable2 neither1)"
    for s, e, enc, t in out6:
        print(f"  OUT @{hex(s)} len={e-s} EnableCI={'YES' if 'enable' in t.lower() else 'no'} DisableCI={'YES' if 'disable' in t.lower() else 'no'} {t!r}")
    assert out6[-1][3] == "DisableSlimbus--" and out6[-1][1] - out6[-1][0] == 16, "last-offset outside run verbatim exact"
    print(f"  OUT last-offset run full text={out6[-1][3]!r} @{hex(out6[-1][0])} len={out6[-1][1]-out6[-1][0]}")
    # Task 3: Audio-6 full + suffixes + gaps
    print("TASK3 SlimBusAudio x6 full rows + Start/Stop + suffix (++ /-- /bare by endswith) + consecutive-offset gaps:")
    aud = audio_runs(sd)
    assert len(aud) == 6, "Audio6 x6 exact"
    def suffix(t): return "++" if t.endswith(" ++") else ("--" if t.endswith(" --") else "bare")
    kinds = [("Start" if "AudioStart" in t else "Stop", suffix(t)) for _, _, _, t in aud]
    assert kinds == [("Start", "++"), ("Start", "bare"), ("Start", "--"),
                     ("Stop", "++"), ("Stop", "bare"), ("Stop", "--")], "Audio6 Start3/Stop3 suffix2-2-2 exact"
    gaps = [aud[i + 1][0] - aud[i][0] for i in range(len(aud) - 1)]
    assert gaps == [72, 664, 32, 80, 1480], "Audio6 consecutive gaps exact"
    for (s, e, enc, t), (kind, suf) in zip(aud, kinds):
        print(f"  AUD @{hex(s)} len={e-s} {kind} suffix={suf} {t!r}")
    print(f"  AUD Start x3 Stop x3; suffix ++ x2 -- x2 bare x2; gaps {gaps} (byte diffs of sorted starts)")
    # Task 4: slave-10 subset
    print("TASK4 slave-10 subset (slimbus runs containing 'slave' CI): texts full (all <=60c) + read/write CI presence:")
    slave = [r for r in sl if "slave" in r[3].lower()]
    assert len(slave) == 10, "slave-subset x10 exact"
    assert [(s, t) for s, _, _, t in slave] == [(o, t) for o, _, t in SLIM43 if "slave" in t.lower()], "slave10 texts exact subset"
    rw = [("read" in t.lower(), "write" in t.lower()) for _, _, _, t in slave]
    assert sum(1 for a, _ in rw if a) == 1 and sum(1 for _, b in rw if b) == 1, "read CI x1 write CI x1 exact"
    for (s, e, enc, t), (rd, wr) in zip(slave, rw):
        print(f"  SLAVE @{hex(s)} len={e-s} readCI={'YES' if rd else 'no'} writeCI={'YES' if wr else 'no'} {t!r}")
    print("  SLAVE read x1 (slimbus_slave_read_cherokee_reg) write x1 (slimbus_slave_write_cherokee_reg)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB25) mutated sys-slice copies x12 (6 trunc + 6 flip in slimbus bytes) -> extractor, bounded <=48:")
    buf = sd[SL_LO:SL_HI]
    base = (len(slim_runs(buf)), len(audio_runs(buf)))
    assert base == (43, 6), f"slice baseline reproduces slimbus43/Audio6 verbatim {base}"
    rng = random.Random(0xB25); cases = []
    hot = [o - SL_LO for o, _, _ in SLIM43]
    for i in range(6):
        cut = rng.randrange(200, len(buf))
        cases.append((f"slice-trunc{i}@{cut}", buf[:cut]))
    for i in range(6):
        m = bytearray(buf)
        for _ in range(rng.randrange(1, 5)):
            pos = max(0, min(len(m) - 1, rng.choice(hot) + rng.randrange(0, 40)))
            m[pos] ^= rng.randrange(1, 256)
        cases.append((f"slice-flip{i}inslimbus", bytes(m)))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for idx, (nm, data) in enumerate(cases):
        cp = TMP / f"case{idx:02d}.bin"; cp.write_bytes(data); ts = time.monotonic()
        c = (len(slim_runs(cp.read_bytes())), len(audio_runs(cp.read_bytes()))); el = time.monotonic() - ts
        assert el < 2.0 and c[0] <= 48 and c[1] <= 48, f"fuzz {nm} bounded {c}<=48"
        print(f"  FUZZ {nm} len={len(data)} (slimbus,audio)->{c} (base(43,6)) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces Audio6 count x6 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; out6 Enable3/Disable2, Audio gaps 72/664/32/80/1480")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: slimbus-total expectation 43->44\n")
            check_live(flip_first=True)  # must FAIL at Task1 total assert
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
