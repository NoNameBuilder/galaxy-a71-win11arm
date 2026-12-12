#!/usr/bin/env python3
"""WIFI8TZ1 harness: live QcSkExt7150.exe TZ_PIL_INIT window re-extract (stdlib only)."""
import collections, hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI8TZ1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi8tz1"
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
def hits(ss, tok):
    return [x for x in ss if tok.lower() in x[2].lower()]
def window(ss, center, half):
    return [(hex(o), e, s) for o, e, s in ss if center - half <= o <= center + half]
def fmt_counts(w):
    c = collections.Counter()
    for _, _, s in w:
        c.update(re.findall(r"%lld|%llx|%lx|%x|%X|%d|%s|%u", s))
    return dict(c)

W1 = [
 (hex(0x11b40), "A", "PROFILE:: HYP_MEM_PROTECT_ASSIGN : Took %lld usec"),
 (hex(0x11b80), "A", "ERROR: Processing SMC Id 0x%llx failed in process_hyp_mem_protect_assign."),
 (hex(0x11bd0), "A", "INFO: HYP_MEM_PROTECT_ASSIGN (0x%llx) successfully completed in SKExt."),
 (hex(0x11c18), "A", "INFO: Received SMC TZ_PIL_INIT_ID."),
 (hex(0x11c40), "A", "INFO: SMC Id TZ_PIL_INIT_ID(0x%llx) successfully completed in SKExt."),
 (hex(0x11c90), "A", "ERROR: SMC Id TZ_PIL_INIT_ID(0x%llx) failed with error code 0x%x."),
 (hex(0x11cd8), "A", "INFO: Received SMC TZ_PIL_AUTH_RESET_ID."),
 (hex(0x11d10), "A", "INFO: SMC Id TZ_PIL_AUTH_RESET_ID(0x%llx) successfully completed in SKExt."),
]
W2 = [
 (hex(0x12430), "A", "RemoveFromSHMBridgeMap"),
 (hex(0x12450), "A", "%s: ERROR: Remove API called before adding any SS->SHMBridge map entries."),
 (hex(0x124a0), "A", "%s: INFO: Deleting Node 0x%llx proc 0x%x"),
 (hex(0x124d0), "A", "%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx)."),
 (hex(0x12510), "A", "Received SMC TZ_PIL_INIT_ID for proc 0x%llx."),
 (hex(0x12540), "A", "call_pil_init_image_api_ns"),
 (hex(0x12560), "A", "%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown."),
 (hex(0x125c8), "A", "%s: ERROR: faliure creating SHMBridge (retval:0x%x)."),
 (hex(0x12600), "A", "%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x)."),
]
W3 = [
 (hex(0x11748), "A", "QcSkExt8180.exe"),
 (hex(0x11758), "A", "DoSecureMode"),
 (hex(0x11768), "A", "%s: INFO: STARTING ETW LOGGING FOR QCSK EXTENSION: %s"),
 (hex(0x117a0), "A", "%s: ERROR: First SMC to SKExtension is not memory donate SMC from SCM driver."),
 (hex(0x117f0), "A", "1.0.2160.0000"),
 (hex(0x11800), "A", "INFO: TRUSTLET %s LAUNCHED WITH VERSION %s."),
]

def check_live():
    rel, size, want = EXE
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "exe hash/size"
    ss = strings(p.read_bytes())
    assert len(ss) == 1294, "string count 1294"
    # token relocation (actual offsets)
    assert [hex(o) for o, _, _ in hits(ss, "TZ_PIL_INIT_ID(0x%llx)")] == ["0x11c40", "0x11c90"], "TZ_PIL_INIT_ID(0x%llx) x2"
    assert [hex(o) for o, _, _ in hits(ss, "TZ_PIL_INIT_ID")] == ["0x11c18", "0x11c40", "0x11c90", "0x12510", "0x12708"], "TZ_PIL_INIT_ID x5"
    assert [hex(o) for o, _, _ in hits(ss, "for proc 0x%llx")] == ["0x12510", "0x12560", "0x12708", "0x12b78", "0x12d10"], "for proc x5"
    assert [hex(o) for o, _, _ in hits(ss, "SCM")] == ["0x117a0"], "SCM x1"
    for tok, n in [("TZ", 38), ("PIL", 62), ("SUBSYS", 20), ("GPU", 2),
                   ("MPSS", 0), ("WCNSS", 0), ("MDSP", 0), ("ADSP", 0),
                   ("VedPil", 0), ("wlanmdsp", 0), (".mbn", 0)]:
        assert len(hits(ss, tok)) == n, f"exe {tok} count {n}"
    # exact windows (string-start in [center-half, center+half])
    assert window(ss, 0x11c40, 256) == W1, "W1 +-256 window"
    assert window(ss, 0x12510, 256) == W2, "W2 +-256 window"
    assert window(ss, 0x117a0, 128) == W3, "W3 SCM +-128 window"
    # per-window literal proc ids: all zero; format counts exact
    for wname, w, want_fmt in [
        ("W1", W1, {"%lld": 1, "%llx": 5, "%x": 1}),
        ("W2", W2, {"%s": 6, "%llx": 4, "%x": 3}),
        ("W3", W3, {"%s": 5}),
    ]:
        for tok in ["MPSS", "WCNSS", "MDSP", "ADSP", "GPU", "SUBSYS"]:
            assert not [1 for _, _, s in w if tok.lower() in s.lower()], f"{wname} {tok} must be absent"
        assert fmt_counts(w) == want_fmt, f"{wname} format counts {want_fmt}"
    assert len([1 for _, _, s in W1 if "pil" in s.lower()]) == 5 and len([1 for _, _, s in W2 if "pil" in s.lower()]) == 3, "PIL per window (CI)"
    assert len([1 for _, _, s in W1 if "proc" in s.lower()]) == 1, "W1 proc substring = Processing only"
    assert len([1 for _, _, s in W2 if "proc" in s.lower()]) == 4, "W2 proc substring x4"
    # distances / order / disjoint windows
    assert 0x11c40 - 0x117a0 == 0x4a0 and 0x12510 - 0x117a0 == 0xd70 and 0x12510 - 0x11c40 == 0x8d0, "distances"
    assert 0x11b40 - 0x11820 == 0x320 and 0x12410 - 0x11d40 == 0x6d0, "window gaps"
    # outside-window tail strings (gap evidence)
    def has(off, s):
        assert (off, "A", s) in ss, f"missing string @{off:#x}"
    has(0x11d60, "ERROR: SMC Id TZ_PIL_AUTH_RESET_ID(0x%llx) failed with error code 0x%x.")
    has(0x12650, "%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x).")
    has(0x12708, "Finished SMC TZ_PIL_INIT_ID for proc 0x%llx.")
    has(0x11f50, "INFO: Received SMC TZ_PIL_IS_SUBSYS_SUPPORTED_ID.")
    has(0x116e0, "ERROR: Exception occurred in processing SMC (0x%llx) at address (0x%llx) with exception code(0x%x).")
    print("live OK: exe strings=1294 TZ_PIL_INIT_ID(0x%llx)x2@0x11c40/0x11c90 for-procx5 SCMx1@0x117a0; W1=8runs W2=9runs W3=6runs; literal proc ids=0 in all windows; %d=0")

TOKENS = ["WIFI8TZ-INITSEQUENCE-NAMED",
 "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81",
 "INFO: SMC Id TZ_PIL_INIT_ID(0x%llx) successfully completed in SKExt.",
 "Received SMC TZ_PIL_INIT_ID for proc 0x%llx.",
 "call_pil_init_image_api_ns",
 "%s: ERROR: First SMC to SKExtension is not memory donate SMC from SCM driver.",
 "INFO: Received SMC TZ_PIL_IS_SUBSYS_SUPPORTED_ID.",
 "Finished SMC TZ_PIL_INIT_ID for proc 0x%llx."]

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
            copy = TMP / "WIFI8TZ1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "Received SMC TZ_PIL_INIT_ID for proc 0x%llx.", "Received SMC TZ_PIL_INIT_ID for proc 0x%zzz."))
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
