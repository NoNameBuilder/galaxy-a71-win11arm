#!/usr/bin/env python3
"""BLUETOOTHLANE14 harness: SlimBus/slimbus CI maximal-run census in qcbtfmuart7150.sys + fuzz (stdlib).

Basis quoted from lane13 (scripts/test-bluetoothlane13.py): maximal runs A>=6/U>=4 lane9 basis
(offset-sorted); slimbus runs = maximal runs containing 'slimbus' CI substring (lower()).
Byte cross-check: CI counts in lowered sys bytes (A=tok bytes, U=tok utf16le in lowered, lane11
method). Position: startswith-CI 'slimbus' vs other (mid). Classes overlapping occ counts over
slimbus runs: Audio/slave/cherokee CI substrings, '%' CS. Geography bounds = lane12 cherokee
run-start range [0x44a90,0x52b78] inclusive. Seed: --seed flips slimbus A-run expectation 43->44.
Scratch tmp/phase-bluetoothlane14/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane14"
VD = ROOT / "vendor" / "drivers"
BTDIR = VD / "Drivers/Bluetooth/BTFMUART"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE14-SYSOK-SLIM43A-DIST43-AUDIO6-GEO37IN-FUZZ12"
SLIM43 = [  # (offset, len, text) offset-sorted slimbus A-runs x43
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
SL_LO, SL_HI = 0x44000, 0x54000
GEO_LO, GEO_HI = 0x44A90, 0x52B78

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def allruns(data):
    out = [(m.start(), m.end(), "A", m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{6,}", data)]
    out += [(m.start(), m.end(), "U", m.group().decode("utf-16le"))
            for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    return sorted(out)
def slim_runs(data):
    return [r for r in allruns(data) if "slimbus" in r[3].lower()]

def check_live(flip_first=False):
    sp = BTDIR / "qcbtfmuart7150.sys"
    assert sp.stat().st_size == SYS_SIZE and sha(sp) == SYS_SHA, "sys sha/size MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH")
    sd = sp.read_bytes(); runs = allruns(sd)
    # Task 1: slimbus runs + byte cross-check
    print("TASK1 SlimBus runs: maximal A>=6/U>=4 runs containing 'slimbus' CI; byte-CI occ cross-check (both numbers stated):")
    sl = slim_runs(sd)
    cntf = Counter(enc for _, _, enc, _ in sl)
    exp_a = 44 if flip_first else 43
    assert cntf.get("A", 0) == exp_a, f"slimbus A-runs x{exp_a} (baseline x43; seed flips to 44)"
    assert cntf.get("U", 0) == 0 and len(sl) == 43, "slimbus runs total x43 U0 exact"
    assert sl == [(o, o + ln, "A", t) for o, ln, t in SLIM43], "slimbus43 table exact (offset/len/form/text)"
    low = sd.lower()
    byte_a = low.count(b"slimbus"); byte_u = low.count(b"slimbus".decode().encode("utf-16le"))
    inrun = sum(t.lower().count("slimbus") for _, _, _, t in sl)
    assert (byte_a, byte_u, inrun) == (43, 0, 43), "byte-CI occ A43/U0 == in-run occ x43 exact (each run 1 occ)"
    for s, e, enc, t in sl[:30]:
        print(f"  SLIM @{hex(s)} {enc} len={e-s} {t!r}")
    print(f"  SLIM table first30 of x43 logged (full43 asserted exact above); byte-CI A={byte_a} U={byte_u} in-run-occ={inrun}")
    # Task 2: distinct + classes + position
    print("TASK2 distinct slimbus texts (CS) + classes (overlapping occ) + position (startswith-CI vs other):")
    distinct = list(dict.fromkeys(t for _, _, _, t in sl))
    assert len(distinct) == 43 and len(set(distinct)) == 43, "distinct x43 all-singleton exact"
    print(f"  DIST x{len(distinct)} first20 offset-order (<=20 listed): {distinct[:20]}")
    c_audio = sum(1 for r in sl if "audio" in r[3].lower())
    c_slave = sum(1 for r in sl if "slave" in r[3].lower())
    c_cher = sum(1 for r in sl if "cherokee" in r[3].lower())
    c_pct = sum(1 for r in sl if "%" in r[3])
    assert (c_audio, c_slave, c_cher, c_pct) == (6, 10, 14, 6), "classes Audio6/slave10/cherokee14/pct6 exact"
    starts = sum(1 for r in sl if r[3].lower().startswith("slimbus"))
    assert (starts, len(sl) - starts) == (16, 27), "position startswith16/other27 exact"
    print(f"  CLASS Audio-CI x{c_audio} slave-CI x{c_slave} cherokee-CI x{c_cher} pct-CS x{c_pct} (overlaps ok)")
    print(f"  POS startswith-slimbus-CI x{starts} mid/other x{len(sl)-starts}")
    # Task 3: Audio pair
    print("TASK3 SlimBusAudio runs (exact-case 'SlimBusAudio' + CI): ALL texts verbatim (expect Start/Stop pair — drift headline if differ):")
    aud_cs = [(s, e, t) for s, e, _, t in runs if "SlimBusAudio" in t]
    aud_ci = [(s, e, t) for s, e, _, t in runs if "slimbusaudio" in t.lower()]
    assert aud_cs == aud_ci and len(aud_cs) == 6, "SlimBusAudio exact==CI x6 exact"
    assert [(s, t) for s, _, t in aud_cs] == [(o, t) for o, _, t in SLIM43 if "SlimBusAudio" in t], "Audio6 texts exact vs SLIM43"
    for s, e, t in aud_cs:
        print(f"  AUD @{hex(s)} len={e-s} {t!r}")
    print("  AUD headline: 'pair' = 6 runs (Start ++/plain/-- x3 + Stop ++/plain/-- x3), not bare pair")
    byte_cs = sd.count(b"SlimBusAudio"); byte_ci = low.count(b"slimbusaudio")
    assert (byte_cs, byte_ci) == (6, 6), "SlimBusAudio byte occ CS6/CI6 exact"
    print(f"  AUD byte occ exact-case={byte_cs} CI={byte_ci}")
    # Task 4: geography
    print(f"TASK4 geography: slimbus run starts inside cherokee bounds [{hex(GEO_LO)},{hex(GEO_HI)}] vs outside:")
    inside = [s for s, _, _, _ in sl if GEO_LO <= s <= GEO_HI]
    outside = [s for s, _, _, _ in sl if not (GEO_LO <= s <= GEO_HI)]
    assert len(inside) == 37 and len(outside) == 6, "geography inside37/outside6 exact"
    assert outside == [0x52BE8, 0x52FC8, 0x52FF8, 0x53008, 0x53018, 0x53030], "outside offsets (Enable/DisableSlimbus tail) exact"
    print(f"  GEO inside x{len(inside)} outside x{len(outside)} outside-head {[hex(x) for x in outside[:3]]} (slimbus_slave_connect + Enable/DisableSlimbus tail)")
    # Task 5: fuzz
    print("TASK5 FUZZ rng=random.Random(0xB24) mutated sys-slice copies x12 (6 trunc + 6 flip in slimbus run bytes) -> extractor, bounded:")
    buf = sd[SL_LO:SL_HI]
    base_c = len(slim_runs(buf))
    assert base_c == 43, f"slice baseline slimbus A-run count x43 verbatim {base_c}"
    rng = random.Random(0xB24); cases = []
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
        c = len(slim_runs(cp.read_bytes())); el = time.monotonic() - ts
        assert el < 2.0 and 0 <= c <= 48, f"fuzz {nm} bounded slim={c}<=48"
        print(f"  FUZZ {nm} len={len(data)} slimbus-runs->{c} (base43) ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline reproduces task1 slimbus A-run count x43 verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}; distinct43, Audio6, geo inside37/outside6")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: slimbus A-run expectation 43->44\n")
            check_live(flip_first=True)  # must FAIL at Task1 count assert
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
