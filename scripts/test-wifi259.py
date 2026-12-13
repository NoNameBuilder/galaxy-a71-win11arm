#!/usr/bin/env python3
"""WIFI259 harness: SECA7150 emission hunt, host-side (stdlib only).

Baseline rc0 re-proves the WIFI259 census live: BL zip tar members
(streamed via zipfile/tarfile, in-memory) needle counts x0 over
64636208 B / 21 members; AP outer entry names + recorded inner tar
names sec/07150 hits x0; qcwlan7150.sys string census (needle counts
x0, ci-subsys x6 SS-interface strings, property/registry mechanism
tokens). Baseline also reproduces the census on scratch samples
(tmp/phase-wifi-259/): synthetic zip/tar members with planted
needles at known offsets + a chunk-boundary stream case.
Internal fuzz: 12 scratch mutations must be rejected, <=2s/case.
--seed N mutates a scratch sample and must FAIL rc1.
No INF edit, no extraction to disk outside tmp/phase-wifi-259/.
"""
import io, pathlib, random, re, shutil, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifi-259"
SPEC = ROOT / "docs/audits/wifi/WIFI259-SPEC.md"
MIRROR = ROOT / "acpi/WIFI259-AUDIT.md"
VERDICT = "WIFI259-SECA7150-HUNT-NOT-EVIDENCED-0HIT"
DL = pathlib.Path.home() / "Downloads"
BL_ZIP = DL / "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
BL_INNER = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
AP_ZIP = DL / "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_INNER = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5"
SYS = ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.sys"
SYS_SHA = "d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16"
SYS_SIZE = 2604808
BL_ENTRIES = [  # (name, size) x21, re-verified live below
 ("abl.elf.lz4", 1194380), ("xbl.elf.lz4", 2752506), ("xbl_config.elf.lz4", 23169),
 ("tz.mbn.lz4", 829007), ("hyp.mbn.lz4", 235374), ("devcfg.mbn.lz4", 20979),
 ("aop.mbn.lz4", 107425), ("bksecapp.mbn.lz4", 52034), ("cmnlib.mbn.lz4", 300079),
 ("cmnlib64.mbn.lz4", 352759), ("keymaster64.mbn.lz4", 143483), ("qupv3fw.elf.lz4", 21261),
 ("sec.elf.lz4", 3539), ("apdp.mbn.lz4", 3262), ("msadp.mbn.lz4", 3262),
 ("storsec.mbn.lz4", 9518), ("vaultkeeper.mbn.lz4", 875695), ("NON-HLOS.bin.lz4", 41544433),
 ("dspso.bin.lz4", 16088910), ("uefi_sec.mbn.lz4", 71794), ("vbmeta.img.lz4", 3339),
]
BL_TOTAL = 64636208
AP_INNER_RECORDED = ["boot.img.lz4", "recovery.img.lz4", "dtbo.img.lz4", "userdata.img.lz4",
 "persist.img.lz4", "misc.bin.lz4", "vbmeta.img.lz4", "vbmeta_samsung.img.lz4",
 "metadata.img.lz4", "super.img.lz4", "meta-data", "meta-data/fota.zip"]
NEEDLES = [b"SECA7150", b"07150", "SECA7150".encode("utf-16le"),
           "07150".encode("utf-16le"), b"SEC07150", "SEC07150".encode("utf-16le")]
ZERO = ((0,) * 6, (-1,) * 6)
SUBSYS6 = [(0x193FD0, "WlanOpenSubsysInterface"),
 (0x194070, "fail to Send request to the subsys status 0x%x"),
 (0x194128, "fail to Send request to the subsys status for vermgr 0x%x"),
 (0x194198, "%s: get vermgr memory address from Subsys 0x%p, size %d"),
 (0x194208, "WlanCloseSubsysInterface"),
 (0x1CDB98, "requesting subsys 0x%x")]
SYS_RAW_ZERO = ["SECA7150", "SEC07150", "07150", "7150", "SUBSYS", "SUBSYS_",
 "VEN_QCOM", "DEV_142B", "fuse", "Fuse", "FUSE", "ZwOpenKey", "ZwQueryValueKey",
 "ZwEnumerateKey", "RtlQueryRegistryValues", "IoOpenDeviceRegistryKey",
 "WdfDeviceQueryProperty", "HardwareID", "CompatibleID", "DeviceDesc",
 "\\Registry", "CurrentControlSet", "HKEY", "socinfo", "BoardId"]
SYS_RAW_PRESENT = {"IoGetDeviceProperty": (1, 0x2736CE), "NdisMGetDeviceProperty": (1, 0x272FE6),
 "MpReadRegistryConfiguration": (1, 0x198BB0), "NdisOpenConfiguration": (2, None),
 "NdisReadConfiguration": (1, None), "NdisCloseConfiguration": (1, None)}
SPEC_TOKENS = [VERDICT, SYS_SHA, "64636208", "116517169", "50958440", "5853721210",
 "7367731322", "2604808", "NON-HLOS.bin.lz4:41544433", "super.img.lz4",
 "scripts/test-stockzip1.py", "04224d18", "x20446", "x613", "0x193fd0",
 "WlanOpenSubsysInterface", "0x1cdb98", "requesting subsys 0x%x", "0x2736ce",
 "IoGetDeviceProperty", "NdisMGetDeviceProperty", "MpReadRegistryConfiguration",
 "NOT-EVIDENCED", "WIFI258-STAGE258-DEM12-FUZZ12-0VIOL"]

def count_in_bytes(data):
    return (tuple(data.count(n) for n in NEEDLES), tuple(data.find(n) for n in NEEDLES))

def stream_count(fobj, chunk=8 * 1024 * 1024):
    maxlen = max(len(n) for n in NEEDLES)
    counts, first, tail, prev = [0] * 6, [-1] * 6, b"", 0
    buf_start = 0
    while True:
        data = fobj.read(chunk)
        if not data:
            break
        buf = tail + data
        for i, nd in enumerate(NEEDLES):
            pos = 0
            while True:
                j = buf.find(nd, pos)
                if j < 0:
                    break
                gs = buf_start + j
                if gs + len(nd) > prev:
                    counts[i] += 1
                    if first[i] < 0:
                        first[i] = gs
                pos = j + len(nd)
        tail = buf[-(maxlen - 1):]
        prev += len(data)
        buf_start = prev - len(tail)
    return (tuple(counts), tuple(first))

def scan_zip_tar(path, chunk=8 * 1024 * 1024):
    """Return (outer [(name,size,compress)], tar members [(name,size,counts,offsets)])."""
    with zipfile.ZipFile(path) as z:
        outer = [(i.filename, i.file_size, i.compress_size) for i in z.infolist()]
        inner = [n for n, _, _ in outer if n.endswith(".tar") or n.endswith(".tar.md5")][0]
        members = []
        with z.open(inner) as raw:
            with tarfile.open(fileobj=io.BufferedReader(raw, buffer_size=8 * 1024 * 1024), mode="r|") as tf:
                for m in tf:
                    ex = tf.extractfile(m)
                    got = stream_count(ex, chunk) if ex is not None else ZERO
                    members.append((m.name, m.size, got[0], got[1]))
    return outer, members

def expected_members(entries):
    return [(n, s, ZERO[0], ZERO[1]) for n, s in entries]

def validate_members(got, want_entries_or_members, live=True):
    want = expected_members(want_entries_or_members) if live else want_entries_or_members
    assert got == want, f"member census mismatch:\n got={got}\n want={want}"

def ap_name_hits(names):
    return (sum("sec" in n.lower() for n in names), sum("07150" in n.lower() for n in names),
            sum("seca7150" in n.lower() for n in names))

def validate_ap_names(names, want):
    assert list(names) == want, f"AP names mismatch {names} != {want}"
    assert ap_name_hits(names) == (0, 0, 0), f"AP sec/07150 name hits {ap_name_hits(names)}"

def validate_sys(data):
    ascii_strs = [(m.start(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)]
    u16_strs = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
    assert len(ascii_strs) == 20446, f"ascii strings x{len(ascii_strs)} != 20446"
    assert len(u16_strs) == 613, f"u16 strings x{len(u16_strs)} != 613"
    for tok in SYS_RAW_ZERO:
        assert data.count(tok.encode()) == 0, f"sys raw token {tok!r} present"
    for tok, (want_n, want_off) in SYS_RAW_PRESENT.items():
        assert data.count(tok.encode()) == want_n, f"sys raw {tok} x{data.count(tok.encode())} != x{want_n}"
        if want_off is not None:
            assert data.find(tok.encode()) == want_off, f"sys {tok} offset {hex(data.find(tok.encode()))} != {hex(want_off)}"
    ci = lambda lst, t: sum(t.lower() in s.lower() for _, s in lst)
    for tok in ("SECA7150", "SEC07150", "07150", "7150", "SUBSYS_", "fuse", "socinfo", "VEN_QCOM", "DEV_142B"):
        assert ci(ascii_strs, tok) == 0 and ci(u16_strs, tok) == 0, f"sys ci string {tok} present"
    assert ci(ascii_strs, "Registry") == 24, "sys Registry ci strings != x24"
    assert ci(ascii_strs, "registry key") == 1, "sys registry key ci strings != x1"
    got6 = [(o, s) for o, s in ascii_strs if "subsys" in s.lower()]
    assert got6 == SUBSYS6, f"sys ci-subsys x6 mismatch {got6}"
    bad = [(hex(o), hex(o2), s2) for o, _ in SUBSYS6 for o2, s2 in ascii_strs
           if abs(o2 - o) <= 512 and any(t.lower() in s2.lower()
           for t in ("SUBSYS_", "7150", "07150", "SECA7150", "VEN_QCOM", "DEV_142B", "fuse"))]
    assert bad == [], f"proximity bad strings near subsys {bad}"
    assert [hex(m.start()) for m in re.finditer(b"Subsys", data)] == ["0x193fd8", "0x1941bb", "0x194211"], "raw Subsys offsets"
    assert [hex(m.start()) for m in re.finditer(b"subsys", data)] == ["0x19408c", "0x194144", "0x1cdba3"], "raw subsys offsets"

# --- scratch samples (known counts/offsets) ---------------------------------
def scratch_state():
    clean = b"\x00" * 1024 + b"clean-07151-data"
    hit = b"A" * 100 + b"SECA7150" + b"B" * 10 + "SECA7150".encode("utf-16le") + b"C" * 10 + b"SEC07150"
    return {"members": {"clean.bin": clean, "hit.bin": hit},
            "ap": list(AP_INNER_RECORDED), "sys": SYS.read_bytes()}

def scratch_expected():
    hit_c, hit_o = count_in_bytes(scratch_state()["members"]["hit.bin"])
    assert hit_c == (1, 1, 1, 0, 1, 0), f"sample hit counts {hit_c}"
    assert (hit_o[0], hit_o[2], hit_o[1], hit_o[4]) == (100, 118, 147, 144), f"sample hit offsets {hit_o}"
    assert count_in_bytes(scratch_state()["members"]["clean.bin"]) == ZERO, "sample clean must be all-zero"
    return [("clean.bin", 1040, ZERO[0], ZERO[1]), ("hit.bin", 152, hit_c, hit_o)]

def write_sample_zip(state, path):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tf:
        for name, data in state["members"].items():
            info = tarfile.TarInfo(name); info.size = len(data)
            tf.addfile(info, io.BytesIO(data))
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("sample.tar", buf.getvalue())
        z.writestr("_FirmwareInfo_Samfw.com.txt", b"sample")
    return path

def validate_state(members_got, state):
    validate_members(members_got, scratch_expected(), live=False)
    validate_ap_names(state["ap"], AP_INNER_RECORDED)
    validate_sys(state["sys"])

def baseline():
    import hashlib
    data = SYS.read_bytes()
    assert len(data) == SYS_SIZE and hashlib.sha256(data).hexdigest() == SYS_SHA, "sys size/sha pin"
    print("PINS sys 2604808 sha256 MATCH")
    validate_sys(data)
    print("SYS ascii x20446 u16 x613; needles x0; ci-subsys x6 exact at 0x193fd0..0x1cdb98; proximity512 bad x0; IoGetDeviceProperty@0x2736ce NdisMGetDeviceProperty@0x272fe6 MpReadRegistryConfiguration@0x198bb0 MATCH")
    assert BL_ZIP.stat().st_size == 50958440, "BL zip size 50958440"
    outer, members = scan_zip_tar(BL_ZIP)
    assert outer[0][0] == BL_INNER and outer[0][1] == 64655472 and outer[0][2] == 50957702, f"BL outer inner {outer[0]}"
    assert outer[1] == ("_FirmwareInfo_Samfw.com.txt", 719, outer[1][2]) and len(outer) == 2, f"BL outer {outer}"
    validate_members(members, BL_ENTRIES)
    total = sum(s for _, s, _, _ in members)
    assert total == BL_TOTAL == sum(s for _, s in BL_ENTRIES), f"BL searched bytes {total}"
    print(f"BL outer x2 inner 64655472; tar members x21 searched {total} B; per-member needles (SECA7150/07150/u16x2/SEC07150/u16) x0 x21 MATCH")
    assert AP_ZIP.stat().st_size == 5853721210, "AP zip size 5853721210"
    with zipfile.ZipFile(AP_ZIP) as z:
        ap_outer = [(i.filename, i.file_size) for i in z.infolist()]
    assert ap_outer == [(AP_INNER, 7367731322), ("_FirmwareInfo_Samfw.com.txt", 719)], f"AP outer {ap_outer}"
    validate_ap_names([n for n, _ in ap_outer], [AP_INNER, "_FirmwareInfo_Samfw.com.txt"])
    validate_ap_names(AP_INNER_RECORDED, AP_INNER_RECORDED)
    print("AP outer x2 names sec/07150/seca7150 hits x0/x0/x0; recorded inner x12 hits x0/x0/x0 MATCH")
    # scratch samples: planted needles, known offsets, chunk-boundary stream
    TMP.mkdir(parents=True, exist_ok=True)
    st = scratch_state()
    write_sample_zip(st, TMP / "sample.zip")
    _, smembers = scan_zip_tar(TMP / "sample.zip", chunk=64)
    validate_state(smembers, st)
    edge = b"x" * 61 + b"SECA7150" + b"y" * 100
    ec, eo = stream_count(io.BytesIO(edge), chunk=64)
    assert ec[0] == 1 and eo[0] == 61, f"edge stream SECA7150 x{ec[0]} @{eo[0]}"
    print("SCRATCH sample.zip clean x0; hit SECA7150@100 u16@118 07150@147 SEC07150@144 counts (1,1,1,0,1,0); edge chunk64 SECA7150@61 MATCH")
    spec = SPEC.read_text()
    for tok in SPEC_TOKENS:
        assert tok in spec, f"spec token {tok!r} pinned"
    assert MIRROR.read_text() == spec, "acpi/WIFI259-AUDIT.md mirror identical to docs spec"
    print(f"SPEC {SPEC.relative_to(ROOT)} (+acpi/WIFI259-AUDIT.md identical) tokens x{len(SPEC_TOKENS)} pinned MATCH")

def apply_mutation(idx, st):
    """Mutate a scratch state copy; return label."""
    m = st["members"]
    if idx == 0: m["clean.bin"] += b"SECA7150"; return "clean-inject-seca"
    if idx == 1: m["clean.bin"] += "SECA7150".encode("utf-16le"); return "clean-inject-seca-u16"
    if idx == 2: m["hit.bin"] = m["hit.bin"].replace(b"SECA7150", b"SECA7151", 1); return "hit-remove-seca"
    if idx == 3: m["hit.bin"] = m["hit.bin"].replace(b"SEC07150", b"SECA7150", 1); return "hit-sec07150-to-seca"
    if idx == 4: m["hit.bin"] = m["hit.bin"][:50]; return "hit-truncate-50"
    if idx == 5: st["ap"][0] = "sec07150.img.lz4"; return "ap-rename-sec07150"
    if idx == 6: st["ap"][5] = "SECA7150.bin.lz4"; return "ap-rename-seca7150"
    if idx == 7: st["sys"] += b"\x00SUBSYS_SECA7150\x00padding-data"; return "sys-inject-subsys-seca"
    if idx == 8: st["sys"] = st["sys"].replace(b"IoGetDeviceProperty", b"IoGetDevicePropertX", 1); return "sys-break-property"
    if idx == 9: st["sys"] += b"\x00fuse\x00padding-dataxx"; return "sys-inject-fuse"
    if idx == 10:
        st["members"] = {("sec07150.bin" if k == "hit.bin" else k): v for k, v in m.items()}; return "member-rename-sec"
    m["clean.bin"] += b"X"; return "clean-append-byte"

def copy_state(st):
    return {"members": dict(st["members"]), "ap": list(st["ap"]), "sys": st["sys"]}

def validate_written(st):
    TMP.mkdir(parents=True, exist_ok=True)
    write_sample_zip(st, TMP / "sample.zip")
    (TMP / "qcwlan7150.sys").write_bytes(st["sys"])
    _, members = scan_zip_tar(TMP / "sample.zip", chunk=64)
    validate_state(members, {"members": st["members"], "ap": st["ap"], "sys": (TMP / "qcwlan7150.sys").read_bytes()})

def run_fuzz():
    base = scratch_state()
    validate_written(copy_state(base))  # clean scratch accepted
    violations, maxt = [], 0.0
    ts = time.monotonic()
    for i in range(12):
        t0 = time.monotonic()
        st = copy_state(base)
        label = apply_mutation(i, st)
        try:
            validate_written(st)
            violations.append(f"case-{i:02d} {label} ACCEPTED (must reject)")
            print(f"FUZZ case={i:02d} {label} VIOLATION accepted")
        except AssertionError as ex:
            print(f"FUZZ case={i:02d} {label} rejected OK ({str(ex)[:60]})")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {ex}")
        maxt = max(maxt, time.monotonic() - t0)
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE cases=12 mutations_rejected={12 - len(violations)} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert violations == [] and maxt <= 2.0 and wall <= 30.0, f"fuzz violations {violations}"
    return maxt, wall

def seed_mode(n):
    TMP.mkdir(parents=True, exist_ok=True)
    base = scratch_state()
    validate_written(copy_state(base))  # clean scratch passes; failure below is the mutation's
    idx = random.Random(n).randrange(12)
    st = copy_state(base)
    label = apply_mutation(idx, st)
    print(f"SEED n={n} mutation={label} on scratch samples {TMP}")
    validate_written(st)
    print("FAIL unexpected: mutated scratch sample accepted"); return 1

def parse_seed(argv):
    if "--seed" not in argv and not any(a.startswith("--seed=") for a in argv): return None
    for a in argv:
        if a.startswith("--seed="): return int(a.split("=", 1)[1])
    i = argv.index("--seed")
    return int(argv[i + 1]) if i + 1 < len(argv) and argv[i + 1].lstrip("-").isdigit() else 1

def main():
    seed = parse_seed(sys.argv[1:])
    try:
        if seed is not None:
            rc = seed_mode(seed)
            raise AssertionError("seed mutated sample unexpectedly accepted") if rc == 0 else RuntimeError("seed-expect-fail")
        baseline()
        maxt, wall = run_fuzz()
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifi-259)"
        print(f"live OK: {VERDICT}; BL 64636208 B/21 members needles x0, AP names x0, sys ci-subsys x6 SS-only; fuzz12 rejected max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS"); return 0
    except RuntimeError:
        print("FAIL: seed mutation rejected as required (expected rc1)"); return 1
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
