#!/usr/bin/env python3
"""FD17BIN1 harness (stdlib only, read-only on out/).

Live re-extract + re-hash embedded FDs in out/Mu-hakios-fd17.img (FD17,
hakios-tree build) and out/Mu-a71-boot16-fd16.img (FD16, feed build);
outer FV (2 FFS) + inner FV (LZMA) FFS walk per PiFirmwareVolume.h /
PiFirmwareFile.h (see FD2BIN1-AUDIT.md method, quoted in
FD17BIN1-AUDIT.md); asserts pinned img/FD/inner/SEC-TE shas, 97/97 inner
modules (0 only-in either side, 97 common / 45 changed / 52 identical),
SEC 499368B TE both, DxeCore 216112B both, DisplayDxe PE identical +
DEPEX 126->162B (+2 GUIDs), SetupBrowser size delta, 44 PE-changed
modules normalized-strings-equal (build-path only; 33 .text-identical,
11 .text address-shift), AcpiTables 9 payloads identical, descriptor
table 89 rec identical, T01-T07 absent, inner strings census, raw-FD
4KiB census. Seed (--seed): flip DSDT sig byte in a tmp copy of FD17
inner FV, payload sha must mismatch -> rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd17bin1"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
FD16_IMG = ROOT / "out/Mu-a71-boot16-fd16.img"
AUDIT = ROOT / "FD17BIN1-AUDIT.md"
FD17_IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD16_IMG_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
IMG_SIZE = 1564672
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
FD16_FD_SHA = "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d"
FD_SIZE = 3145728
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
FD17_INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
FD16_INNER_SHA = "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270"
FD17_TE_SHA = "bf6aa25d11d7b3d4d1d7eccd71335492db31719ec1d153339c728ae8ec6bc33c"
FD16_TE_SHA = "c0dc86a06c7a1f7ef214c9a4c3371c3e378832a56c079fc74a59b80d8e4535e5"
TBL_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
DISPLAY_GUID = "4138022F-06C7-4F79-9C94-7E33B511A4E7"
ACPI_TABLES_GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
DEPEX_ADDED = {"A966CC4F-EE6C-424D-A762-8ED3B5A4A501",
               "47861DFF-556F-4269-9B28-062EC3ECB30D"}
TEXT_DIFF_NAMES = {"PcdDxe", "VariableRuntimeDxe", "DevicePathDxe",
                   "HiiDatabase", "Fat", "BdsDxe", "UiApp", "SmbiosDxe",
                   "SetupBrowser", "BootManagerMenuApp", "MsBootPolicy"}
PAYLOADS = [
    (b"SSDT", 61, "b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079"),
    (b"DSDT", 16327, "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc"),
    (b"APIC", 724, "93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036"),
    (b"DBG2", 348, "91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b"),
    (b"FACP", 276, "e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062"),
    (b"FACS", 64, "8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda"),
    (b"GTDT", 156, "723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a"),
    (b"IORT", 1921, "23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc"),
    (b"PPTT", 414, "b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba"),
]
fails = []
blocked = False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def a8(x):
    return (x + 7) & ~7


def embedded(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d


def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)


def walk(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end:
            break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            pl = blob[q + 4:q + ss]
            secs.append((st, q + 4, pl))
            if st == 0x15:
                name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(),
                         type=blob[p + 0x12], size=size, name=name, secs=secs,
                         raw=blob[p:p + size]))
        p = a8(p + size)
    return rows


def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le)
    sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])


def depex_guids(b):
    out, i = [], 0
    while i < len(b):
        op = b[i]
        if op == 0x08:
            break
        if op == 0x02 and i + 17 <= len(b):
            out.append(str(uuid.UUID(bytes_le=b[i + 1:i + 17])).upper())
            i += 17
            continue
        i += 1
    return out


def desc_table(fd):
    i = fd.find(b"SEC DEBUG/LOG\x00")
    if i < 0:
        return -1, b""
    out, off = [], i
    while off + 72 <= len(fd):
        raw = fd[off:off + 72]
        name = raw[:32].split(b"\x00")[0].decode(errors="replace")
        addr, ln = struct.unpack_from("<QQ", raw, 32)
        if not name or ln == 0:
            break
        out.append(raw)
        off += 72
    return i, b"".join(out)


def strs(b):
    return set(m.group().decode() for m in re.finditer(rb"[ -~]{8,}", b))


def u16strs(b):
    return set(m.group().decode("utf-16-le", "replace")
               for m in re.finditer(rb"(?:[ -~]\x00){4,}", b))


DATE_RE = re.compile(r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d+ \d{4}")
TIME_RE = re.compile(r"\d\d:\d\d:\d\d")
UDATE_RE = re.compile(r"\d\d/\d\d/\d{4}")


def norm(s):
    s = s.replace("/home/signalss/galaxy-a71-win11arm/tmp/phase-fd17hakios1", "ROOT")
    s = s.replace("/home/signalss/galaxy-a71-win11arm/tmp/phase-fd16build", "ROOT")
    s = s.replace("/home/signalss/a71", "ROOT")
    s = DATE_RE.sub("DATE", s)
    s = TIME_RE.sub("TIME", s)
    s = UDATE_RE.sub("DATE", s)
    return s


def norm_set(vals):
    out = set()
    for x in vals:
        n = norm(x)
        if "LLD PDB" in n or n.startswith("RSDS"):
            continue
        out.add(n)
    return out


def payloads_of(inner_rows):
    r = next((x for x in inner_rows if x["guid"] == ACPI_TABLES_GUID), None)
    if not r:
        return []
    return [(d[:4], d) for s, o, d in r["secs"] if s == 0x19]


def pe_text(pe):
    peoff, = struct.unpack_from("<I", pe, 0x3C)
    nsec, = struct.unpack_from("<H", pe, peoff + 6)
    optsz, = struct.unpack_from("<H", pe, peoff + 20)
    base = peoff + 24 + optsz
    for i in range(nsec):
        e = base + i * 40
        nm = pe[e:e + 8].rstrip(b"\x00").decode(errors="replace")
        if nm == ".text":
            vs, va, rs, rp = struct.unpack_from("<IIII", pe, e + 8)
            return pe[rp:rp + rs]
    return b""


def side(tag, img_path, img_sha, fd_sha, inner_sha, te_sha, fvimg_size):
    img = img_path.read_bytes()
    check(f"{tag} img size+sha pinned", len(img) == IMG_SIZE and sha(img) == img_sha,
          f"{len(img)} {sha(img)[:12]}")
    plain, fd, dec = embedded(img)
    check(f"{tag} BootShim sha pinned", sha(plain[:464]) == SHIM_SHA)
    check(f"{tag} gzip EOF + unused 388050", dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} FD sha+size pinned", len(fd) == FD_SIZE and sha(fd) == fd_sha, sha(fd)[:12])
    inn = inner_of(fd)
    check(f"{tag} inner FV len+sha pinned", len(inn) == 9232392 and sha(inn) == inner_sha,
          f"{len(inn)} {sha(inn)[:12]}")
    orows = walk(fd, 0)
    check(f"{tag} outer FFS count=2 SEC+FV_IMAGE sizes 499640/{fvimg_size}",
          len(orows) == 2 and orows[0]["guid"] == SEC_GUID and orows[0]["type"] == 0x03
          and orows[0]["size"] == 499640 and orows[1]["type"] == 0x0B
          and orows[1]["size"] == fvimg_size,
          str([(r["guid"][:8], hex(r["type"]), r["size"]) for r in orows]))
    te = next(d for s, o, d in orows[0]["secs"] if s == 0x12)
    check(f"{tag} SEC TE sha+len 499368 pinned", sha(te) == te_sha and len(te) == 499368,
          f"len={len(te)}")
    ver = next(d for s, o, d in orows[0]["secs"] if s == 0x18)
    check(f"{tag} SEC VERSION_INFO sec len 240", len(ver) == 240)
    irows = walk(inn, 8)
    check(f"{tag} inner FFS count=97", len(irows) == 97, str(len(irows)))
    check(f"{tag} inner types {{2:8,5:1,7:82,9:6}} no PEI/PEIM",
          Counter(r["type"] for r in irows) == Counter({0x02: 8, 0x05: 1, 0x07: 82, 0x09: 6}),
          str({hex(k): v for k, v in Counter(r["type"] for r in irows).items()}))
    arr, tbl = desc_table(fd)
    check(f"{tag} desc table 89 rec sha pinned off 0xC070",
          sha(tbl) == TBL_SHA and len(tbl) == 89 * 72 and arr == 0xC070,
          f"off={arr:#x}" if arr >= 0 else "off=-1")
    return dict(fd=fd, inn=inn, orows=orows, irows=irows, te=te, tbl=tbl, ver=ver)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (FD17_IMG, FD16_IMG):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    a = side("fd17", FD17_IMG, FD17_IMG_SHA, FD17_FD_SHA,
             FD17_INNER_SHA, FD17_TE_SHA, 1137460)
    b = side("fd16", FD16_IMG, FD16_IMG_SHA, FD16_FD_SHA,
             FD16_INNER_SHA, FD16_TE_SHA, 1137365)
    check("SEC VERSION_INFO sec identical both", a["ver"] == b["ver"])
    check("SEC TE normalized strings equal (path/date/time only)",
          norm_set(strs(a["te"])) == norm_set(strs(b["te"])))
    check("SEC desc tables identical", a["tbl"] == b["tbl"] and len(a["tbl"]) == 89 * 72)
    am = {r["guid"]: r for r in a["irows"]}
    bm = {r["guid"]: r for r in b["irows"]}
    check("GUID sets identical 97/97, no only-in either side",
          set(am) == set(bm) and len(am) == 97 and len(bm) == 97)
    check("inner GUID+name order identical",
          [r["guid"] for r in a["irows"]] == [r["guid"] for r in b["irows"]]
          and [r["name"] for r in a["irows"]] == [r["name"] for r in b["irows"]])
    common = set(am) & set(bm)
    changed = [g for g in common if am[g]["raw"] != bm[g]["raw"]]
    ident = [g for g in common if am[g]["raw"] == bm[g]["raw"]]
    check("common=97 changed=45 identical=52", len(common) == 97 and len(changed) == 45
          and len(ident) == 52, f"common={len(common)} changed={len(changed)} identical={len(ident)}")
    sizediff = {am[g]["name"]: (am[g]["size"], bm[g]["size"])
                for g in changed if am[g]["size"] != bm[g]["size"]}
    check("size-differ modules exactly DisplayDxe+SetupBrowser",
          sizediff == {"DisplayDxe": (323770, 323806), "SetupBrowser": (162950, 162438)},
          str(sizediff))
    dc_a, dc_b = am[DXECORE_GUID], bm[DXECORE_GUID]
    check("DxeCore type 0x05 sizes 216112->216112 PE 216064 both",
          dc_a["type"] == 0x05 and dc_a["size"] == 216112 and dc_b["size"] == 216112
          and dc_a["raw"] != dc_b["raw"])
    getpe = lambda r: next(d for s, o, d in r["secs"] if s == 0x10)
    check("DxeCore .text identical, PE len 216064 both",
          pe_text(getpe(dc_a)) == pe_text(getpe(dc_b))
          and len(getpe(dc_a)) == 216064 and len(getpe(dc_b)) == 216064)
    dd_a, dd_b = am[DISPLAY_GUID], bm[DISPLAY_GUID]
    pe_a, pe_b = getpe(dd_a), getpe(dd_b)
    dep_a = next(d for s, o, d in dd_a["secs"] if s == 0x13)
    dep_b = next(d for s, o, d in dd_b["secs"] if s == 0x13)
    check("DisplayDxe PE identical 323584B, DEPEX 126->162 (+2 GUIDs)",
          pe_a == pe_b and len(pe_a) == 323584 and len(dep_a) == 126 and len(dep_b) == 162
          and set(depex_guids(dep_b)) - set(depex_guids(dep_a)) == DEPEX_ADDED
          and not (set(depex_guids(dep_a)) - set(depex_guids(dep_b))),
          f"pe_same={pe_a == pe_b} dep {len(dep_a)}->{len(dep_b)}")
    # 44 PE-changed (excl DisplayDxe): normalized strings equal, .text split
    pe_changed = [g for g in changed if g != DISPLAY_GUID]
    check("PE-changed excl DisplayDxe =44", len(pe_changed) == 44)
    text_diff, norm_bad = set(), []
    for g in pe_changed:
        pa, pb = getpe(am[g]), getpe(bm[g])
        if pe_text(pa) != pe_text(pb):
            text_diff.add(am[g]["name"])
        if norm_set(strs(pa)) != norm_set(strs(pb)):
            norm_bad.append(am[g]["name"] + ":ascii8")
        if norm_set(u16strs(pa)) != norm_set(u16strs(pb)):
            norm_bad.append(am[g]["name"] + ":utf16")
    check("44 PE modules normalized ascii8+utf16 strings equal (build-path only)",
          not norm_bad, str(norm_bad))
    check(".text differs exactly 11 SafeString-shift modules, 33 identical",
          text_diff == TEXT_DIFF_NAMES and len(pe_changed) - len(text_diff) == 33,
          f"text_diff={sorted(text_diff)}")
    ident_names = {am[g]["name"] for g in ident}
    check("AcpiTables+XhciDxe+XhciPciEmulation byte-identical",
          {"AcpiTables", "XhciDxe", "XhciPciEmulation"} <= ident_names)
    for tag, s in (("fd17", a), ("fd16", b)):
        pls = payloads_of(s["irows"])
        ok = len(pls) == len(PAYLOADS) and all(
            sig == ps and len(d) == ln and sha(d) == p2
            for (sig, d), (ps, ln, p2) in zip(pls, PAYLOADS))
        check(f"{tag} AcpiTables 9 RAW payloads sig/size/sha pinned", ok,
              str([(x.decode(errors="replace"), len(d)) for x, d in pls]))
    trace = [b"T01 SEC heap-found", b"T02 SEC DxeCore-load start",
             b"T03 SEC DxeCore-load end", b"T04 DxeCore entry",
             b"T05 GCD init start", b"T06 GCD add-loop end",
             b"T07 pre-MemoryBaseAddress"]
    check("T01-T07 absent raw+inner both FDs",
          all(fd.count(t) == 0 and inn.count(t) == 0
              for fd, inn in ((a["fd"], a["inn"]), (b["fd"], b["inn"])) for t in trace))
    check("DXE Heap\\x00 inner count 43/43",
          a["inn"].count(b"DXE Heap\x00") == 43 and b["inn"].count(b"DXE Heap\x00") == 43)
    sa, sb = strs(a["inn"]), strs(b["inn"])
    check("inner strings census 10896/10903 only57/64 common10839",
          len(sa) == 10896 and len(sb) == 10903 and len(sa - sb) == 57
          and len(sb - sa) == 64 and len(sa & sb) == 10839,
          f"{len(sa)}/{len(sb)} only {len(sa - sb)}/{len(sb - sa)} common {len(sa & sb)}")
    nb = 768
    db = sum(1 for i in range(nb) if a["fd"][i * 4096:(i + 1) * 4096] != b["fd"][i * 4096:(i + 1) * 4096])
    dby = sum(x != y for x, y in zip(a["fd"], b["fd"]))
    check("raw FD 4KiB census 768 blocks 287 diff 481 same 1133716 bytes",
          db == 287 and dby == 1133716, f"diffblocks={db} diffbytes={dby}")
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("FD17BIN-DELTA-NAMED", FD17_FD_SHA, FD16_FD_SHA, "97", "45", "52",
               "287", "1133716", "UNKNOWN=0", "323770", "323806", "162950",
               "162438", "216112", "499368")))
    else:
        print("SKIP  audit tokens (FD17BIN1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(a["inn"])
        rows_a = walk(bytes(tampered), 8)
        r = next(x for x in rows_a if x["guid"] == ACPI_TABLES_GUID)
        dsdt_off = None
        for s, oo, d in r["secs"]:
            if s == 0x19 and d[:4] == b"DSDT":
                dsdt_off = oo
        tampered[dsdt_off] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at inner off {dsdt_off:#x} in {seed_path}")
        trows = walk(seed_path.read_bytes(), 8)
        tpls = payloads_of(trows)
        dsdt = tpls[1][1]
        bad = sha(dsdt) != PAYLOADS[1][2]
        check("DSDT payload sha pinned (seed copy)", not bad, sha(dsdt)[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        img2 = FD17_IMG.read_bytes()
        check("production fd17 img untouched by seed", sha(img2) == FD17_IMG_SHA)
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
