#!/usr/bin/env python3
"""WIFI12SHARE1 harness: qcpil7150.sys share full run + deep window (stdlib only)."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI12SHARE1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-wifi12share1"
SYS = ("vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys", 180496,
       "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826")
FULL_RUN = "%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s"
FULL = (0x1ace8, 0x1ad3a, FULL_RUN)  # start, exclusive end, len 82
WIN_LO, WIN_HI = 0x1ab48 - 256, 0x1ace8 + 512  # 0x1aa48, 0x1aee8
WIN = [  # (start, end_excl, run, class)
 (0x1aa70,0x1aad2,"status: 0x%x, Results[0]: 0x%I64X, Results[1]: 0x%I64X, Results[2]: 0x%I64X, Results[3]: 0x%I64X, ","other"),
 (0x1aad8,0x1ab3a,"Successfully intiated call to unlock XPU protected memory for image with GUID (partial): %X failed","other"),
 (0x1ab48,0x1aba7,"%s: Error: Tree initialization for ELF file authentication failed with status 0x%X for image %s","for-image"),
 (0x1abb0,0x1abfd,"%s: Error: Tree ELF image authentication failed with status 0x%X for image %s","for-image"),
 (0x1ac00,0x1ac67,"%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s","TZ-id"),
 (0x1ac70,0x1ace3,"%s: Error: Request to define relocatable subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s","TZ-id"),
 (0x1ace8,0x1ad3a,FULL_RUN,"for-image"),
 (0x1ad40,0x1ad5c,"Entered SetMemoryProtection.","other"),
 (0x1ad60,0x1adc1,"Warning: Enabling memory protection is not supported for memory region associated with the image.","other"),
 (0x1adc8,0x1adf8,"GetImageInfo returned NULL for image info struct","other"),
 (0x1ae00,0x1ae5e,"Warning: Unable to unlock the memory region associated with the image with GUID (partial): %X.","other"),
 (0x1ae60,0x1aea6,"Successfully unlocked memory region for image with GUID (partial): %X.","other"),
 (0x1aea8,0x1aefa,"Warning: Memory protection has not been enabled for image with GUID (partial): %X.","other"),
]
NAMES = ["MODEM","ADSP","WCNSS","VENUS","SLPI","GFXSUC","CDSP","SPSS"]
NAME_OFFS = [0x1cf98,0x1cfa8,0x1cfb8,0x1cfc8,0x1cfd8,0x1cfe8,0x1d008,0x1d018]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def aruns(data): return [(m.start(), m.end(), m.group().decode()) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)]
def uruns(data): return [(m.start(), m.end(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)]
def classify(t):
    if "TZ processor ID: %d" in t: return "TZ-id"
    if "for image %s" in t: return "for-image"
    if t in NAMES: return "subsystem-name"
    return "other"

def check_live():
    rel, size, want = SYS
    p = ROOT / rel
    assert p.exists() and p.stat().st_size == size and sha(p) == want, "sys hash/size MATCH WIFI11SYS1"
    data = p.read_bytes(); ss = aruns(data); us = uruns(data)
    # task 1: full run containing 0x1ace8
    hit = [r for r in ss if r[0] <= 0x1ace8 < r[1]]
    assert hit == [FULL], "full run @0x1ace8-0x1ad3a exact"
    s, e, t = FULL
    assert e - s == 82 and e - s < 512, "run len 82, 512B cap not hit"
    assert data[s-1] == 0x00 and data[e] == 0x0a, "run terminated 0x00 before / 0x0a after"
    assert data[s:e].decode() == FULL_RUN, "full run verbatim"
    assert s + FULL_RUN.index("for image %s") == 0x1ad2e, "substring for-image @0x1ad2e"
    assert re.findall(r"%llx|%s|%d|%X|%x|%I64X", t) == ["%s","%X","%s"], "share formats %s %X %s, %d x0"
    assert [hex(m.start()) for m in re.finditer(rb"for image %s", data)] == \
        ["0x1ab9b","0x1abf1","0x1ac5b","0x1acd7","0x1ad2e"], "for-image substring x5 offsets"
    assert [hex(o) for o,_,x in ss if "for image %s" in x] == \
        ["0x1ab48","0x1abb0","0x1ac00","0x1ac70","0x1ace8"], "for-image run-starts x5"
    # task 2: deep window exact 13 runs + classes
    win = [(o, en, x, classify(x)) for o, en, x in ss if WIN_LO <= o <= WIN_HI]
    assert win == WIN and len(win) == 13, "deep window [0x1aa48,0x1aee8] = 13 runs exact"
    assert [c for *_, c in win].count("for-image") == 3, "for-image-only x3"
    assert [c for *_, c in win].count("TZ-id") == 2, "TZ-id x2 (%d neighbours)"
    assert [c for *_, c in win].count("subsystem-name") == 0, "subsystem-name literals in-window x0"
    assert [c for *_, c in win].count("other") == 8, "other x8"
    assert sum(1 for _,_,x in ss if WIN_LO <= _ <= WIN_HI and "for image %s" in x) == 5, "for-image inclusive x5"
    assert [r for r in us if WIN_LO <= r[0] <= WIN_HI] == [], "UTF16 runs in window x0"
    prev = [r for r in ss if r[0] == 0x1aa20][0]; nxt = [r for r in ss if r[0] == 0x1af00][0]
    assert prev[2] == "Call to unlock XPU protected memory for image with GUID (partial): %X failed" and prev[0] < WIN_LO, "prev run @0x1aa20 before window"
    assert nxt[2] == "Warning: Unable to locate the image info for image with GUID (partial): %X." and nxt[0] > WIN_HI, "next run @0x1af00 after window"
    # task 3: name-param origin
    assert all(" " in x for _,_,x,_ in win), "no bare-name run in window (all sentences)"
    assert all(n not in x for n in NAMES for _,_,x,_ in win), "no subsystem name substring in window runs"
    assert [(hex(o), x) for o,_,x in ss if x in NAMES] == \
        [(hex(o), n) for o, n in zip(NAME_OFFS, NAMES)], "name table binary-wide @0x1cf98..0x1d018 exact"
    assert 0x1cf98 - 0x1ace8 == 0x22b0, "name table 0x22b0 past share run start, outside window"
    tz = [x for _,_,x,_ in win if "TZ processor ID: %d" in x]
    assert tz == [WIN[4][2], WIN[5][2]], "both proc-id %d neighbours verbatim @0x1ac00/0x1ac70"
    print("live OK: sys MATCH 180496 5d760a69...; full run 0x1ace8-0x1ad3a len82 verbatim; window 13 runs (for-image3/TZ2/name0/other8); names x0 in-window")

TOKENS = ["WIFI12SHARE-FULLRUN-NAMED",
 "5d760a69765b459e544e9744bfc1fb173ba9a72e3eb147b543636a6408b50826",
 "vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.sys",
 FULL_RUN,
 "%s: Error: Request to unlock subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s",
 "%s: Error: Request to define relocatable subsystem memory, TZ processor ID: %d failed with status 0x%X for image %s",
 "0x1ace8-0x1ad3a", "0x1ad2e"]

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
            copy = TMP / "WIFI12SHARE1-AUDIT-seed.md"
            copy.write_text(AUDIT.read_text(errors="replace").replace("for image %s", "for image %z"))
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
