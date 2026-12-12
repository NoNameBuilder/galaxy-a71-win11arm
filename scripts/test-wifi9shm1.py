#!/usr/bin/env python3
"""WIFI9SHM1 harness: live QcSkExt7150.exe SHMBridge/pil-image census (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI9SHM1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi9shm1"
EXE = ("vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe", 151800,
       "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def strings(data):
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
        out.append((m.start(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data):
        out.append((m.start(), "U", m.group().decode("utf-16le")))
    return sorted(out)
def hits(ss, tok, enc=None):
    return [x for x in ss if (enc is None or x[1] == enc) and tok.lower() in x[2].lower()]
def exact(ss, tok, enc=None):
    return [x for x in ss if (enc is None or x[1] == enc) and tok in x[2]]
def window(ss, center, half=128):
    return [(hex(o), e, s) for o, e, s in ss if center - half <= o <= center + half]

W1 = [
 (hex(0x117f0), "A", "1.0.2160.0000"),
 (hex(0x11800), "A", "INFO: TRUSTLET %s LAUNCHED WITH VERSION %s."),
 (hex(0x11830), "A", "%s: ERROR: Received duplicate SHMBridge SMC from TrEE."),
 (hex(0x11868), "A", "%s: ERROR: Validating AddressRanges Failed."),
 (hex(0x118a0), "A", "%s: ERROR: Failure mapping HWIO regions to SKExtension(error code:0x%x)."),
]
W2 = [
 (hex(0x118f0), "A", "%s: ERROR: Failure processing assign rules in ACPI(error code:0x%x)."),
 (hex(0x11938), "A", "INFO: Resuming from hibernate."),
 (hex(0x11958), "A", "%s: ERROR: Failure destroying trustlet SHMBridge on resume"),
 (hex(0x119a0), "A", "%s: ERROR: The donated memory region in resume path does not match with the original donation (cur-base:0x%llx cur-size:0x%llx orig-base:0x%llx orig-size:0x%llx."),
]
W3 = [
 (hex(0x11a48), "A", "ERROR: Failure releasing donated memory to HLOS(err:0x%llx)."),
 (hex(0x11a88), "A", "%s: ERROR: Failure creating SHMBridge(err:0x%x)."),
 (hex(0x11ac0), "A", "INFO: SMC Id TZ_TREE_SKEXT_INFO_ID(0x%llx) successfully completed in SKExt."),
]
W4 = [
 (hex(0x124d0), "A", "%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx)."),
 (hex(0x12510), "A", "Received SMC TZ_PIL_INIT_ID for proc 0x%llx."),
 (hex(0x12540), "A", "call_pil_init_image_api_ns"),
 (hex(0x12560), "A", "%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown."),
]

SHMBRIDGE_ALL = ["0x11830","0x11958","0x11a88","0x122e6","0x12300","0x123d8","0x123f0",
 "0x12430","0x12450","0x124d0","0x12560","0x125c8","0x12600","0x12690","0x126c8","0x127f8",
 "0x12890","0x128e0","0x12ae8","0x12c00","0x12c50","0x12ca0","0x13e60","0x167f0","0x16840",
 "0x168a0","0x168f8","0x16a60","0x16b88","0x16c08","0x16c20","0x16c70","0x16d60","0x16dd0",
 "0x16e10","0x16e30","0x17660","0x176c0","0x17710","0x17760","0x178d0","0x17af0","0x17b40"]

def check_live():
    rel, size, want = EXE
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "exe hash/size"
    ss = strings(p.read_bytes())
    assert len(ss) == 1294, "string count 1294"
    assert sum(e == "A" for _, e, _ in ss) == 1250 and sum(e == "U" for _, e, _ in ss) == 44, "A/U split"
    # per-token per-encoding CI counts (actuals, task 1)
    for tok, na, nu in [("SHMBridge", 43, 0), ("shm", 45, 0), ("SHM", 45, 0),
                        ("call_pil", 5, 0), ("pil_init", 10, 0), ("image_api", 3, 0),
                        ("pil_image", 0, 0), ("pil_init_image", 4, 0),
                        ("peripheral", 0, 0), ("subsystem", 7, 0)]:
        assert len(hits(ss, tok, "A")) == na, f"{tok} A count {na}"
        assert len(hits(ss, tok, "U")) == nu, f"{tok} U count {nu}"
    # exact-case clarifications
    assert len(exact(ss, "SHMBridge")) == 42 and len(exact(ss, "SHMBridge", "U")) == 0, "SHMBridge exact x42 A"
    assert len(exact(ss, "shm")) == 0, "shm exact lowercase x0"
    assert len(exact(ss, "SHM")) == 44 and len(exact(ss, "SHM", "U")) == 0, "SHM exact x44 A"
    assert len(exact(ss, "Shm")) == 1 and [hex(o) for o, _, _ in exact(ss, "Shm")] == ["0x16b88"], "Shm x1 @0x16b88"
    assert len(exact(ss, "pil_init")) == 4, "pil_init exact lowercase x4"
    assert len(exact(ss, "subsystem")) == 6, "subsystem exact lowercase x6"
    # offset relocation (actuals)
    assert [hex(o) for o, _, _ in hits(ss, "SHMBridge")] == SHMBRIDGE_ALL, "SHMBridge CI offsets x43"
    assert [hex(o) for o, _, _ in hits(ss, "SHMBridge")][:3] == ["0x11830", "0x11958", "0x11a88"], "first3 SHMBridge"
    assert [hex(o) for o, _, _ in hits(ss, "call_pil")] == ["0x12540", "0x12738", "0x12988", "0x12b58", "0x12d48"], "call_pil offsets"
    assert [hex(o) for o, _, _ in hits(ss, "pil_init")] == ["0x11c18", "0x11c40", "0x11c90", "0x12510", "0x12540", "0x12560", "0x12650", "0x12708", "0x18198", "0x18250"], "pil_init offsets"
    assert [hex(o) for o, _, _ in hits(ss, "image_api")] == ["0x12540", "0x12650", "0x18198"], "image_api offsets"
    assert [hex(o) for o, _, _ in hits(ss, "pil_init_image")] == ["0x12540", "0x12650", "0x18198", "0x18250"], "pil_init_image offsets (first @0x12540)"
    assert [hex(o) for o, _, _ in hits(ss, "subsystem")] == ["0x12840", "0x128e0", "0x12bb0", "0x12c00", "0x12ca0", "0x14108", "0x18170"], "subsystem offsets"
    # spaced SHM strings (shm CI extras beyond SHMBridge)
    def has(off, s):
        assert (off, "A", s) in ss, f"missing string @{off:#x}"
    has(0x16ba0, "%s: ERROR: Invalid input arguments to create SHM bridge (uSize:0x%x Addr:0x%llx puHandle:0x%llx).")
    has(0x16d28, "%s: ERROR:Failure creating SHM Bridge for SKExtension")
    has(0x16b88, "CreateShmBridge")
    # exact +-128 windows; 16 runs total (<=30), file order
    assert window(ss, 0x11830) == W1, "W1 +-128 @0x11830"
    assert window(ss, 0x11958) == W2, "W2 +-128 @0x11958"
    assert window(ss, 0x11a88) == W3, "W3 +-128 @0x11a88"
    assert window(ss, 0x12540) == W4, "W4 +-128 @0x12540 pil_init_image"
    assert len(W1) + len(W2) + len(W3) + len(W4) == 16, "window runs total 16 <=30"
    # outside-W4 tail (gap evidence: exist, start past 0x125c0)
    has(0x125c8, "%s: ERROR: faliure creating SHMBridge (retval:0x%x).")
    has(0x12600, "%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x).")
    has(0x12650, "%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x).")
    assert 0x125c8 > 0x12540 + 128, "create-failure starts outside W4"
    # image-path tokens (task 3): extensions x0 per encoding
    for tok in [".mbn", ".img", ".elf"]:
        assert len(hits(ss, tok, "A")) == 0 and len(hits(ss, tok, "U")) == 0, f"{tok} x0 A/U"
    # proc-name lowercase variants (task 3): CI + exact lowercase x0
    for tok in ["mpss", "wcnss", "adsp", "modem"]:
        assert len(hits(ss, tok, "A")) == 0 and len(hits(ss, tok, "U")) == 0, f"{tok} CI x0 A/U"
        assert len(exact(ss, tok)) == 0, f"{tok} exact lowercase x0"
    print("live OK: strings=1294 (1250A+44U); SHMBridge CI Ax43/Ux0 first3@0x11830/0x11958/0x11a88; shm/SHM CI Ax45; call_pilx5 pil_initx10 image_apix3 pil_imagex0 pil_init_imagex4@0x12540 peripheralx0 subsystemx7; windows 5+4+3+4=16; .mbn/.img/.elf x0; mpss/wcnss/adsp/modem x0")

TOKENS = ["WIFI9SHM-SEQUENCE-NAMED",
 "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81",
 "%s: ERROR: Received duplicate SHMBridge SMC from TrEE.",
 "%s: ERROR: Failure destroying trustlet SHMBridge on resume",
 "%s: ERROR: Failure creating SHMBridge(err:0x%x).",
 "Received SMC TZ_PIL_INIT_ID for proc 0x%llx.",
 "call_pil_init_image_api_ns",
 "%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown.",
 "%s: ERROR: faliure creating SHMBridge (retval:0x%x).",
 "pil_init_image_api_ns"]

def check_audit(path):
    t = path.read_text(errors="replace")
    for tok in TOKENS:
        assert tok in t, f"audit token missing: {tok!r}"

def main():
    seed = "--seed" in sys.argv
    try:
        check_live()
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            copy = TMP / "WIFI9SHM1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "call_pil_init_image_api_ns", "call_pil_init_image_api_nz"))
            check_audit(copy)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        check_audit(AUDIT)
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
