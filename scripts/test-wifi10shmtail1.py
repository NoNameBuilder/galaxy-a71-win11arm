#!/usr/bin/env python3
"""WIFI10SHMTAIL1 harness: live QcSkExt7150.exe SHMBridge create/add tail (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI10SHMTAIL1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi10shmtail1"
EXE = ("vendor/drivers/Drivers/SOC/HexagonLoader/QcSkExt7150.exe", 151800,
       "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81")
MAPNODE, PIL = 0x124d0, 0x12540
LO, HI = MAPNODE - 256, PIL + 1024          # 0x123d0 .. 0x12940
W4LO, W4HI = PIL - 128, PIL + 128           # 0x124c0 .. 0x125c0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def strings(data):
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
        out.append((m.start(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data):
        out.append((m.start(), "U", m.group().decode("utf-16le")))
    return sorted(out)
def exact(ss, tok): return [x for x in ss if tok in x[2]]
def win(ss, lo, hi): return [(hex(o), e, s) for o, e, s in ss if lo <= o <= hi]

EXTENDED = [
 (hex(0x123d8), "A", "GetSHMBridgeID"),
 (hex(0x123f0), "A", "%s: WARN: Cannot find SHMBridges for given proc_type (0x%llx)."),
 (hex(0x12430), "A", "RemoveFromSHMBridgeMap"),
 (hex(0x12450), "A", "%s: ERROR: Remove API called before adding any SS->SHMBridge map entries."),
 (hex(0x124a0), "A", "%s: INFO: Deleting Node 0x%llx proc 0x%x"),
 (hex(0x124d0), "A", "%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx)."),
 (hex(0x12510), "A", "Received SMC TZ_PIL_INIT_ID for proc 0x%llx."),
 (hex(0x12540), "A", "call_pil_init_image_api_ns"),
 (hex(0x12560), "A", "%s: ERROR: A valid SHMBridge already exists for proc 0x%llx, PIL_INIT_ID call made before teardown."),
 (hex(0x125c8), "A", "%s: ERROR: faliure creating SHMBridge (retval:0x%x)."),
 (hex(0x12600), "A", "%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x)."),
 (hex(0x12650), "A", "%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x)."),
 (hex(0x12690), "A", "%s: ERROR: faliure deleting SHMBridge (retval:0x%x)."),
 (hex(0x126c8), "A", "%s: ERROR: failure deleting SHMBridge from map (retval:0x%x)."),
 (hex(0x12708), "A", "Finished SMC TZ_PIL_INIT_ID for proc 0x%llx."),
 (hex(0x12738), "A", "call_pil_auth_reset_api_ns"),
 (hex(0x12760), "A", "%s: INFO: Received SMC TZ_PIL_AUTH_RESET_ID for proc_type 0x%llx."),
 (hex(0x127b0), "A", "%s: ERROR: Failure retrieving bridge node to get mem area info."),
 (hex(0x127f8), "A", "%s: INFO: SHMBridge created sucessfully for proc:0x%llx"),
 (hex(0x12840), "A", "%s: ERROR: Failure bringing subsystem (0x%llx) out of reset (err code:0x%x)."),
 (hex(0x12890), "A", "%s: ERROR: faliure deleting SHMBridge from ret_valmap (retval:0x%x)."),
 (hex(0x128e0), "A", "%s: ERROR: Cannot find SHMBridge info for the subsystem(internal error) proc:0x%llx."),
 (hex(0x12940), "A", "%s: INFO: Finished SMC TZ_PIL_AUTH_RESET_ID for proc_type 0x%llx."),
]
W4 = EXTENDED[5:9]
TAIL_FMT = {  # offset -> format tokens, strictly after PIL anchor (15 runs)
 0x12560: ["%s", "%llx"], 0x125c8: ["%s", "%x"], 0x12600: ["%s", "%x"],
 0x12650: ["%s", "%x"], 0x12690: ["%s", "%x"], 0x126c8: ["%s", "%x"],
 0x12708: ["%llx"], 0x12738: [], 0x12760: ["%s", "%llx"], 0x127b0: ["%s"],
 0x127f8: ["%s", "%llx"], 0x12840: ["%s", "%llx", "%x"], 0x12890: ["%s", "%x"],
 0x128e0: ["%s", "%llx"], 0x12940: ["%s", "%llx"],
}

def check_live():
    rel, size, want = EXE
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "exe hash/size"
    ss = strings(p.read_bytes())
    assert len(ss) == 1294, "string count 1294"
    # task 1: anchor relocation vs WIFI9SHM1 headline (MATCH)
    assert [hex(o) for o, _, _ in exact(ss, "Failure finding SHMBridge map node")] == ["0x124d0"], "map-node @0x124d0 MATCH"
    assert (MAPNODE, "A", "%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx).") in ss, "map-node run verbatim"
    assert [hex(o) for o, _, _ in exact(ss, "call_pil_init_image_api_ns")] == ["0x12540"], "pil-init exact x1 @0x12540 MATCH"
    # extended window: exact 23 runs, W4 boundary inside it
    ext = win(ss, LO, HI)
    assert ext == EXTENDED and len(ext) == 23 <= 60, "extended window 23 runs [0x123d0,0x12940]"
    assert win(ss, W4LO, W4HI) == W4, "W4 subset [0x124c0,0x125c0] = 4 runs"
    assert ext[9][0] == "0x125c8" and W4HI < 0x125c8, "tail starts just outside W4 (0x125c8 > 0x125c0)"
    assert ext[-1][0] == "0x12940" and (0x12988, "A", "call_pil_mem_area_api_ns") in ss, "window ends at AUTH_RESET finished; next handler @0x12988"
    assert (0x12380, "A", "%s: INFO: Added bridge map for proc_type:0x%llx base:0x%llx size:0x%llx handle:0x%llx.") in ss and 0x12380 < LO, "Added bridge map @0x12380 just before window (0x50 head cut)"
    # task 2: tail sequence, per-run formats, keyword census (CI, strictly after PIL)
    tail = [(o, s) for o, _, s in ext if int(o, 16) > PIL]
    assert len(tail) == 15, "15 tail runs after pil anchor"
    for hx, s in tail:
        assert re.findall(r"%llx|%x|%s|%d", s) == TAIL_FMT[int(hx, 16)], f"tail formats @{hx}"
        assert "%d" not in s, f"%d x0 in tail @{hx}"
    def tailhits(tok): return [hx for hx, s in tail if tok.lower() in s.lower()]
    assert tailhits("exists") == ["0x12560"], "tail exists x1"
    assert tailhits("creating") == ["0x125c8"], "tail creating x1"
    assert tailhits("adding") == ["0x12600"], "tail adding x1"
    assert tailhits("created") == ["0x127f8"], "tail created x1 (AUTH_RESET block)"
    assert tailhits("create") == ["0x127f8"], "tail exact-substring create x1 = created only"
    assert tailhits("deleting") == ["0x12690", "0x126c8", "0x12890"], "tail deleting x3"
    assert tailhits("destroy") == [] and tailhits("resume") == [], "tail destroy/resume x0"
    assert tailhits("ERROR") == ["0x12560", "0x125c8", "0x12600", "0x12650", "0x12690",
                                 "0x126c8", "0x127b0", "0x12840", "0x12890", "0x128e0"], "tail ERROR x10 offsets"
    # task 3: map/node/registry + format totals in extended window only
    wide = [(o, s) for o, _, s in ext]
    def whits(tok): return [hx for hx, s in wide if tok.lower() in s.lower()]
    assert whits("SHMBridge") == ["0x123d8", "0x123f0", "0x12430", "0x12450", "0x124d0", "0x12560",
                                  "0x125c8", "0x12600", "0x12690", "0x126c8", "0x127f8", "0x12890", "0x128e0"], "window SHMBridge x13 runs"
    assert whits("map") == ["0x12430", "0x12450", "0x124d0", "0x12600", "0x126c8", "0x12890"], "window map x6"
    assert whits("node") == ["0x124a0", "0x124d0", "0x127b0"], "window node x3"
    assert whits("registry") == [], "window registry x0"
    assert sum(s.count("%s") for _, s in wide) == 17, "window %s x17 occ"
    assert sum(s.count("%llx") for _, s in wide) == 11, "window %llx x11 occ"
    assert sum(len(re.findall(r"%x", s)) for _, s in wide) == 8, "window standalone %x x8 occ"
    assert sum(s.count("%d") for _, s in wide) == 0, "window %d x0"
    # proc/image carried by %s: x0 (every %s is the leading '%s: ' prefix)
    assert all(s.startswith("%s") for _, s in wide if "%s" in s), "all %s runs start with %s prefix"
    assert len(whits("proc")) == 10, "window proc runs x10"
    for _, s in wide:
        ls = s.lower()
        if "proc" in ls: assert "%s" not in ls[ls.index("proc"):], "no %s after proc token (proc value=%llx/%x)"
        if "image" in ls: assert "%s" not in ls[ls.index("image"):], "no %s after image token (image=literal name)"
    for tok in [".mbn", ".img", ".elf"]:
        assert not any(tok in s.lower() for _, s in wide), f"{tok} x0 in window"
    print("live OK: anchors MATCH map-node@0x124d0 pil@0x12540; extended [0x123d0,0x12940]=23 runs; W4 4 runs inside, tail from 0x125c8; tail 15 runs exists/creating/adding/created/deleting x1/x1/x1/x1/x3 destroy/resume x0 ERRORx10; window SHMBridge13 map6 node3 registry0; fmt %s17 %llx11 %x8 %d0; proc/image-as-%s x0")

TOKENS = ["WIFI10SHMTAIL-SEQUENCE-COMPLETE",
 "6a0a2d71d19da0a5d9c8ce76b97ec792bc2980bc18ff5945e31b6a54a24d1b81",
 "%s: ERROR: Failure finding SHMBridge map node(proc:0x%llx).",
 "call_pil_init_image_api_ns",
 "%s: ERROR: faliure creating SHMBridge (retval:0x%x).",
 "%s: ERROR: faliure adding SHMBridge info into map.(retval:0x%x).",
 "%s: ERROR: Failure calling pil_init_image_api_ns(retval:0x%x).",
 "%s: INFO: SHMBridge created sucessfully for proc:0x%llx",
 "Finished SMC TZ_PIL_INIT_ID for proc 0x%llx.",
 "registry"]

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
            copy = TMP / "WIFI10SHMTAIL1-AUDIT-seed.md"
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
