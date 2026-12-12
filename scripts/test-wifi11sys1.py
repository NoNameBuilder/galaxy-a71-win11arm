#!/usr/bin/env python3
"""WIFI11SYS1 harness: qcpil7150.sys SHM-client census (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI11SYS1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi11sys1"
SYS = ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys", 180496,
       "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826")
IMG_LOWER = ["0x1a6f8", "0x1aa20", "0x1aad8", "0x1ab48", "0x1abb0", "0x1ac00",
             "0x1ac70", "0x1ace8", "0x1ad60", "0x1adc8", "0x1ae00", "0x1ae60",
             "0x1aea8", "0x1af00", "0x1af98"]
IMG_CI = ["0x1a6f8", "0x1a8a8", "0x1aa20", "0x1aad8", "0x1ab48", "0x1abb0",
          "0x1ac00", "0x1ac70", "0x1ace8", "0x1ad60", "0x1adc8", "0x1ae00",
          "0x1ae60", "0x1aea8", "0x1af00", "0x1af98"]
FOR_IMAGE = ["0x1ab48", "0x1abb0", "0x1ac00", "0x1ac70", "0x1ace8"]
WIN_A = [  # +-128B around first for-image hit @0x1ab48
 (hex(0x1aad8), "A", "Successfully intiated call to unlock XPU protected memory for image with GUID (partial): %X failed"),
 (hex(0x1ab48), "A", "%s: Error: Tree initialization for ELF file authentication failed with status 0x%X for image %s"),
 (hex(0x1abb0), "A", "%s: Error: Tree ELF image authentication failed with status 0x%X for image %s"),
]
WIN_B = [  # +-128B around WIFI7PIL1 headline hit @0x1ac00
 (hex(0x1abb0), "A", "%s: Error: Tree ELF image authentication failed with status 0x%X for image %s"),
 (hex(0x1ac00), "A", "%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s"),
 (hex(0x1ac70), "A", "%s: Error: Request to define relocatable subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s"),
]
WIN_FMT = {0x1aad8: ["%X"], 0x1ab48: ["%s", "%X", "%s"], 0x1abb0: ["%s", "%X", "%s"],
           0x1ac00: ["%s", "%d", "%X", "%s"], 0x1ac70: ["%s", "%d", "%X", "%s"]}
SHARE_RUN = (0x1ace8, "A", "%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def strings(data):
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
        out.append((m.start(), "A", m.group().decode()))
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data):
        out.append((m.start(), "U", m.group().decode("utf-16le")))
    return sorted(out)
def win(ss, lo, hi): return [(hex(o), e, s) for o, e, s in ss if lo <= o <= hi]

def check_live():
    rel, size, want = SYS
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "sys hash/size MATCH WIFI7PIL1"
    ss = strings(p.read_bytes())
    assert len(ss) == 1392, "string count 1392 (A+U) MATCH WIFI7PIL1"
    A = [(o, s) for o, e, s in ss if e == "A"]
    U = [(o, s) for o, e, s in ss if e == "U"]
    assert len(A) == 1325 and len(U) == 67, "ASCII 1325 + UTF16 67"
    def exact(tok, pool=A): return [hex(o) for o, s in pool if tok in s]
    def ci(tok, pool=A): return [hex(o) for o, s in pool if tok.lower() in s.lower()]
    # task 1: full ASCII census (run/string-hit counts, actuals)
    assert exact("SHM") == [] and exact("shm") == [] and ci("shm") == [], "SHM/shm ASCII x0"
    assert exact("shared") == [] and exact("Shared") == [] and exact("SHARED") == [] and ci("shared") == [], "shared ASCII x0 all cases"
    assert exact("map") == ["0x2661c"] and exact("Map") == ["0x26702", "0x268f2"] and exact("MAP") == [], "map exact lower1/Map2"
    assert ci("map") == ["0x2661c", "0x26702", "0x268f2"], "map CI x3 Mm imports"
    assert exact("pil_init") == [] and exact("PIL_INIT") == [] and ci("pil_init") == [], "pil_init x0"
    assert exact("call_pil") == [] and ci("call_pil") == [], "call_pil x0"
    assert exact("image") == IMG_LOWER and len(IMG_LOWER) == 15, "image exact-lower x15 runs"
    assert exact("Image") == ["0x1a8a8", "0x1adc8"] and exact("IMAGE") == [], "Image x2 IMAGE x0"
    assert ci("image") == IMG_CI and len(IMG_CI) == 16, "image CI x16 runs"
    assert ci("peripheral") == [] and exact("Peripheral") == [] and exact("PERIPHERAL") == [], "peripheral x0"
    assert exact("wcnss") == [] and exact("WCNSS") == ["0x1cfb8"] and ci("wcnss") == ["0x1cfb8"], "wcnss lower0/WCNSS1"
    assert exact("mpss") == [] and exact("MPSS") == [] and ci("mpss") == [], "mpss x0 both cases"
    assert exact("adsp") == [] and exact("ADSP") == ["0x1cfa8"] and ci("adsp") == ["0x1cfa8"], "adsp lower0/ADSP1"
    assert exact("modem") == [] and exact("Modem") == [] and exact("MODEM") == ["0x1cf98"] and ci("modem") == ["0x1cf98"], "modem lower0/MODEM1"
    assert exact(".mbn") == [] and exact(".MBN") == [] and ci(".mbn") == [], ".mbn x0 both cases"
    assert exact("share") == ["0x1ace8"] and ci("share") == ["0x1ace8"], "share (not shared) x1 @0x1ace8"
    # UTF-16LE cross-check: census tokens CI x0; anchors from WIFI7PIL1 intact
    for tok in ["shm", "shared", "map", "pil_init", "call_pil", "image",
                "peripheral", "wcnss", "mpss", "adsp", "modem", ".mbn"]:
        assert ci(tok, U) == [], f"UTF16 CI {tok} x0"
    assert len(ci("pil", [(o, s) for o, _, s in ss])) == 21, "PIL CI A+U x21 MATCH WIFI7PIL1"
    assert len(ci("tz", [(o, s) for o, _, s in ss])) == 5, "TZ CI A+U x5 MATCH WIFI7PIL1"
    assert (0x25f18, "A", "PIL-TZ Interface published") in ss, "PIL-TZ published @0x25f18 x1"
    # task 2: SHM windows none; for-image windows +-128B, formats per run
    assert exact("SHM") == [] and exact("shm") == [], "no SHM/shm hits -> no SHM window"
    assert exact("for image %s") == FOR_IMAGE, "for image %s x5 relocated"
    wa, wb = win(ss, 0x1ab48 - 128, 0x1ab48 + 128), win(ss, 0x1ac00 - 128, 0x1ac00 + 128)
    assert wa == WIN_A and len(wa) == 3, "window A first-hit @0x1ab48 = 3 runs"
    assert wb == WIN_B and len(wb) == 3, "window B headline @0x1ac00 = 3 runs"
    assert len(wa) + len(wb) <= 25, "window entries x6 <=25"
    for hx, _, s in wa + wb:
        assert re.findall(r"%llx|%s|%d|%X|%x", s) == WIN_FMT[int(hx, 16)], f"formats @{hx}"
    assert SHARE_RUN in ss and "for image %s" in SHARE_RUN[2], "share sibling @0x1ace8 outside B, quoted"
    assert 0x1ace8 > 0x1ac00 + 128, "share run 0x68 past window B hi"
    # task 3: bridge-class groups (ASCII CI runs)
    assert ci("exists") == [] and ci("already exists") == [] and ci("already") == [], "bridge exists-group ABSENT x0"
    assert ci("create") == [] and ci("creating") == [] and ci("created") == [], "bridge create-group ABSENT x0"
    assert ci("adding") == [] and ci("added") == [], "bridge adding/added ABSENT x0"
    assert ci("add") == ["0x26652", "0x266ba", "0x26762"], "add-substring x3 = Mm imports only"
    add_runs = [s for _, s in A if "add" in s.lower()]
    assert add_runs == ["MmGetSystemRoutineAddress", "MmAddPhysicalMemory", "MmGetPhysicalAddress"], "add x3 verbatim Mm imports"
    map_runs = [s for _, s in A if "map" in s.lower()]
    assert map_runs == ["MmUnmapIoSpace", "MmMapIoSpaceEx", "MmMapLockedPagesSpecifyCache"], "map x3 verbatim Mm imports"
    assert ci("node") == [] and ci("map node") == [], "bridge map-node/node ABSENT x0"
    assert ci("SHMBridge") == [] and ci("bridge") == [], "SHMBridge/bridge ABSENT x0"
    assert ci("finding") == [] and ci("faliure") == [] and ci("failure") == [] and ci("sucessfully") == [], "bridge failure-phrases ABSENT x0"
    assert ci("successfully") == ["0x1aad8", "0x1ae60"], "generic successfully x2 (non-bridge)"
    assert ci("error") == ["0x1a850", "0x1a8a8", "0x1a8e8", "0x1a920", "0x1ab48",
                           "0x1abb0", "0x1ac00", "0x1ac70", "0x1ace8"], "generic Error x9 (5 for-image)"
    assert ci("Request to share subsystem memory") == ["0x1ace8"], "closest share-request x1 non-SHM"
    print("live OK: sys MATCH 180496 5d760a69...; ASCII SHM0 shm0 shared0 pil_init0 call_pil0 peripheral0 mpss0 .mbn0; mapCI3(Mm) imageCI16 adsp1 modem1 wcnss1 upper-only; for-image x5 windows A/B 3+3 runs; bridge exists/create/adding/node ABSENT, add/map only Mm imports, share x1 non-SHM")

TOKENS = ["WIFI11SYS-NO-SHM-TOKENS",
 "for image %s",
 "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys",
 "PIL-TZ Interface published",
 "%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s",
 "%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s"]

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
            copy = TMP / "WIFI11SYS1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace(
                "for image %s", "for image %z"))
            check_audit(copy)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        assert not TMP.exists(), "scratch absent pre-PASS"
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
