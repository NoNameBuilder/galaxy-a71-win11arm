#!/usr/bin/env python3
"""FD18BIN1 harness (stdlib only, read-only on out/).

Live re-extract + re-hash embedded FDs in out/Mu-hakios-fd18.img (FD18,
D1-D5+gpu-v2 on FD17 base) and out/Mu-hakios-fd17.img (FD17); FV/FFS walk
per FD17BIN1-AUDIT.md method (FV_IMAGE LZMA FORMAT_ALONE, inner base 8,
UI name from 0x15 sections; PE .text parse; normalized strings ascii>=8
+ UTF-16>=4 with scratch-root/date/time replacement, RSDS dropped).
Asserts pinned img/FD/inner/SEC-TE shas, 97/97 inner modules (97 common /
45 changed / 52 identical / 0 only-in), all 44 changed PE modules
.text-identical with .data diff exactly 11 B (43 modules: D3-name suffixes
+ QTIMER len in their descriptor copy) or 0 B (ReportStatusCodeRouter-
RuntimeDxe), normalized strings equal after D3-name mapping, AcpiTables
only DSDT payload differs (gpu-v2), DisplayDxe byte-identical (PE+DEPEX
126 B, 7 GUIDs), SEC TE 499368 B both with .text vsize +84 shift,
descriptor table 89 rec with exactly 6 idx diffs, T01-T07 absent,
inner-strings + raw-4KiB censuses. Seed (--seed): flip DSDT sig byte in
a tmp copy of FD18 inner FV, payload sha must mismatch -> rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd18bin1"
FD18_IMG = ROOT / "out/Mu-hakios-fd18.img"
FD17_IMG = ROOT / "out/Mu-hakios-fd17.img"
AUDIT = ROOT / "FD18BIN1-AUDIT.md"
FD18_IMG_SHA = "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41"
FD17_IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
IMG_SIZE = 1564672
FD18_FD_SHA = "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4"
FD17_FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
FD_SIZE = 3145728
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
FD18_INNER_SHA = "accec0de1f46785cc652fda531397f90b9529f945c6e6eec382e5482eabeaf1b"
FD17_INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
INNER_LEN = 9232392
FD18_TE_SHA = "7fbe195745b85b70a818b3e4c232785b54e2bcd194cbcd21cb58fb54da983153"
FD17_TE_SHA = "bf6aa25d11d7b3d4d1d7eccd71335492db31719ec1d153339c728ae8ec6bc33c"
DESC18_SHA = "b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460"
DESC17_SHA = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
DISPLAY_RAW_SHA = "337189074d181b2f0b635e7cbc629126efe48d5c77466f1e6b1dcd1ce119e286"
DISPLAY_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
DISPLAY_GUID = "4138022F-06C7-4F79-9C94-7E33B511A4E7"
ACPI_TABLES_GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
PE_CHANGED = {
    "A71KeysDxe", "AcpiPlatform", "AcpiTableDxe", "ArmCpuDxe", "ArmGicDxe",
    "ArmTimerDxe", "BdsDxe", "BootGraphicsResourceTableDxe",
    "BootManagerMenuApp", "CapsuleRuntimeDxe", "ConPlatformDxe",
    "ConSplitterDxe", "DevicePathDxe", "DiskIoDxe", "DxeCore",
    "EmbeddedMonotonicCounter", "EnglishDxe", "Fat", "GraphicsConsoleDxe",
    "HiiDatabase", "MassStorage", "MetronomeDxe", "MsBootPolicy",
    "PartitionDxe", "PcdDxe", "PrintDxe", "RamManagerDxe", "RealTimeClock",
    "ReportStatusCodeRouterRuntimeDxe", "ResetSystemRuntimeDxe", "RuntimeDxe",
    "SecurityStubDxe", "SetupBrowser", "SimpleTextInOutSerial",
    "SmBiosTableDxe", "SmbiosDxe", "StatusCodeHandlerRuntimeDxe", "UFPLoader",
    "UiApp", "UsbBusDxe", "UsbKbDxe", "UsbMassStorageDxe",
    "VariableRuntimeDxe", "WatchdogTimer",
}
NO_DESC_COPY = "ReportStatusCodeRouterRuntimeDxe"
PAYLOADS_COMMON = [
    (b"SSDT", 61, "b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079"),
    (b"APIC", 724, "93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036"),
    (b"DBG2", 348, "91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b"),
    (b"FACP", 276, "e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062"),
    (b"FACS", 64, "8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda"),
    (b"GTDT", 156, "723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a"),
    (b"IORT", 1921, "23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc"),
    (b"PPTT", 414, "b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba"),
]
DSDT18 = (16422, "b1ba38cf1b79e382d66f05332980021aacc940928a0a8deda329f93cc82e19b7")
DSDT17 = (16327, "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc")
D3_NAMES = {"DRAM Above Kernel 2", "DRAM Above Kernel 3", "DRAM Above Kernel 4",
            "DRAM Above Kernel 5", "DRAM Above Payload 2"}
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
    return plain, plain[464:], d, ks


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
        if b[i] == 0x08:
            break
        if b[i] == 0x02 and i + 17 <= len(b):
            out.append(str(uuid.UUID(bytes_le=b[i + 1:i + 17])).upper())
            i += 17
            continue
        i += 1
    return out


def desc_recs(fd):
    i = fd.find(b"SEC DEBUG/LOG\x00")
    out, off = [], i
    while off + 72 <= len(fd):
        raw = fd[off:off + 72]
        name = raw[:32].split(b"\x00")[0].decode(errors="replace")
        addr, ln = struct.unpack_from("<QQ", raw, 32)
        if not name or ln == 0:
            break
        out.append(raw)
        off += 72
    return i, out


def strs(b):
    return set(m.group().decode() for m in re.finditer(rb"[ -~]{8,}", b))


def u16strs(b):
    return set(m.group().decode("utf-16-le", "replace")
               for m in re.finditer(rb"(?:[ -~]\x00){4,}", b))


DATE_RE = re.compile(r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d+ \d{4}")
TIME_RE = re.compile(r"\d\d:\d\d:\d\d")
UDATE_RE = re.compile(r"\d\d/\d\d/\d{4}")
ROOTS = ["/home/signalss/galaxy-a71-win11arm/tmp/phase-fd18build1",
         "/home/signalss/galaxy-a71-win11arm/tmp/phase-fd17hakios1",
         "/home/signalss/galaxy-a71-win11arm/tmp/phase-fd16build",
         "/home/signalss/a71"]
D3MAP = {"DRAM Above Kernel 2": "DRAM Above Kernel",
         "DRAM Above Kernel 3": "DRAM Above Kernel",
         "DRAM Above Kernel 4": "DRAM Above Kernel",
         "DRAM Above Kernel 5": "DRAM Above Kernel",
         "DRAM Above Payload 2": "DRAM Above Payload"}


def norm(s, d3=True):
    for r in ROOTS:
        s = s.replace(r, "ROOT")
    s = DATE_RE.sub("DATE", s)
    s = TIME_RE.sub("TIME", s)
    s = UDATE_RE.sub("DATE", s)
    if d3:
        s = D3MAP.get(s, s)
    return s


def norm_set(vals, d3=True):
    out = set()
    for x in vals:
        n = norm(x, d3)
        if "LLD PDB" in n or n.startswith("RSDS"):
            continue
        out.add(n)
    return out


def pe_secs(pe):
    peoff, = struct.unpack_from("<I", pe, 0x3C)
    nsec, = struct.unpack_from("<H", pe, peoff + 6)
    optsz, = struct.unpack_from("<H", pe, peoff + 20)
    base = peoff + 24 + optsz
    out = {}
    for i in range(nsec):
        e = base + i * 40
        nm = pe[e:e + 8].rstrip(b"\x00").decode(errors="replace")
        vs, va, rs, rp = struct.unpack_from("<IIII", pe, e + 8)
        out[nm] = pe[rp:rp + rs]
    return out


def getpe(r):
    return next((d for s, o, d in r["secs"] if s == 0x10), None)


def payloads_of(inner_rows):
    r = next((x for x in inner_rows if x["guid"] == ACPI_TABLES_GUID), None)
    if not r:
        return []
    return [(d[:4], d) for s, o, d in r["secs"] if s == 0x19]


def side(tag, img_path, img_sha, fd_sha, inner_sha, te_sha, fvimg_size, tbl_sha, kern):
    img = img_path.read_bytes()
    check(f"{tag} img size+sha pinned", len(img) == IMG_SIZE and sha(img) == img_sha,
          f"{len(img)} {sha(img)[:12]}")
    plain, fd, dec, ks = embedded(img)
    check(f"{tag} kernel size pinned", ks == kern, str(ks))
    check(f"{tag} BootShim sha pinned", sha(plain[:464]) == SHIM_SHA)
    check(f"{tag} gzip EOF + unused 388050", dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} FD sha+size pinned", len(fd) == FD_SIZE and sha(fd) == fd_sha, sha(fd)[:12])
    inn = inner_of(fd)
    check(f"{tag} inner FV len+sha pinned", len(inn) == INNER_LEN and sha(inn) == inner_sha,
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
    arr, recs = desc_recs(fd)
    tbl = b"".join(recs)
    check(f"{tag} desc table 89 rec sha pinned off 0xC070",
          sha(tbl) == tbl_sha and len(recs) == 89 and arr == 0xC070,
          f"off={arr:#x}" if arr >= 0 else "off=-1")
    return dict(fd=fd, inn=inn, orows=orows, irows=irows, te=te, recs=recs, ver=ver)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (FD18_IMG, FD17_IMG):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    a = side("fd18", FD18_IMG, FD18_IMG_SHA, FD18_FD_SHA, FD18_INNER_SHA,
             FD18_TE_SHA, 1137564, DESC18_SHA, 1559353)
    b = side("fd17", FD17_IMG, FD17_IMG_SHA, FD17_FD_SHA, FD17_INNER_SHA,
             FD17_TE_SHA, 1137460, DESC17_SHA, 1559184)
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
    check("common=97 changed=45 identical=52 only=0/0",
          len(common) == 97 and len(changed) == 45 and len(ident) == 52,
          f"common={len(common)} changed={len(changed)} identical={len(ident)}")
    changed_names = {am[g]["name"] for g in changed}
    check("changed names = 44 PE + AcpiTables",
          changed_names == PE_CHANGED | {"AcpiTables"} and len(PE_CHANGED) == 44,
          f"extra={sorted(changed_names - PE_CHANGED - {'AcpiTables'})} "
          f"missing={sorted(PE_CHANGED - changed_names)}")
    sizediff = {am[g]["name"]: (am[g]["size"], bm[g]["size"])
                for g in changed if am[g]["size"] != bm[g]["size"]}
    check("size-differ modules exactly AcpiTables 20482->20386",
          sizediff == {"AcpiTables": (20482, 20386)}, str(sizediff))
    # DisplayDxe row
    dd_a, dd_b = am[DISPLAY_GUID], bm[DISPLAY_GUID]
    pe_a, pe_b = getpe(dd_a), getpe(dd_b)
    dep_a = next(d for s, o, d in dd_a["secs"] if s == 0x13)
    dep_b = next(d for s, o, d in dd_b["secs"] if s == 0x13)
    check("DisplayDxe byte-identical size 323770 PE 323584 DEPEX 126/126 7 GUIDs",
          dd_a["raw"] == dd_b["raw"] and sha(dd_a["raw"]) == DISPLAY_RAW_SHA
          and dd_a["size"] == 323770 and pe_a == pe_b and len(pe_a) == 323584
          and sha(pe_a) == DISPLAY_PE_SHA and len(depex_guids(dep_a)) == 7
          and depex_guids(dep_a) == depex_guids(dep_b) and len(dep_a) == len(dep_b) == 126,
          f"raw={sha(dd_a['raw'])[:12]} dep {len(dep_a)}->{len(dep_b)}")
    # 44 PE changed: .text identical, .data 11 or 0, norm equal (D3-mapped)
    text_bad, data_bad, norm_bad, norm_plain_bad = [], [], [], []
    for g in changed:
        if am[g]["name"] == "AcpiTables":
            continue
        pa, pb = getpe(am[g]), getpe(bm[g])
        sa, sb = pe_secs(pa), pe_secs(pb)
        if sa.get(".text") != sb.get(".text"):
            text_bad.append(am[g]["name"])
        dd_ = sum(x != y for x, y in zip(sa.get(".data", b""), sb.get(".data", b"")))
        want = 0 if am[g]["name"] == NO_DESC_COPY else 11
        if dd_ != want:
            data_bad.append(f"{am[g]['name']}:{dd_}")
        if norm_set(strs(pa)) != norm_set(strs(pb)) or norm_set(u16strs(pa)) != norm_set(u16strs(pb)):
            norm_bad.append(am[g]["name"])
        if am[g]["name"] == NO_DESC_COPY:
            if norm_set(strs(pa), d3=False) != norm_set(strs(pb), d3=False) \
               or norm_set(u16strs(pa), d3=False) != norm_set(u16strs(pb), d3=False):
                norm_plain_bad.append(am[g]["name"])
    check("44 PE modules .text identical (0 PE-.text-different inner)",
          not text_bad, str(text_bad))
    check("44 PE .data diff =11 (43 desc-copy) / 0 (ReportStatusCodeRouterRuntimeDxe)",
          not data_bad, str(data_bad))
    check("44 PE normalized ascii8+utf16 equal after D3-name mapping (build-path+D3 data)",
          not norm_bad, str(norm_bad))
    check("ReportStatusCodeRouterRuntimeDxe normalized equal w/o D3 mapping (pure build-path)",
          not norm_plain_bad, str(norm_plain_bad))
    dc_a, dc_b = am[DXECORE_GUID], bm[DXECORE_GUID]
    check("DxeCore type 0x05 sizes 216112 both PE 216064 .text identical .data 11",
          dc_a["name"] == "DxeCore" and dc_a["size"] == dc_b["size"] == 216112
          and pe_secs(getpe(dc_a))[".text"] == pe_secs(getpe(dc_b))[".text"]
          and sum(x != y for x, y in zip(pe_secs(getpe(dc_a))[".data"],
                                        pe_secs(getpe(dc_b))[".data"])) == 11)
    # AcpiTables payloads
    for tag, s, dsdt in (("fd18", a, DSDT18), ("fd17", b, DSDT17)):
        pls = payloads_of(s["irows"])
        by = {sig: d for sig, d in pls}
        ok = len(pls) == 9 and len(by[b"DSDT"]) == dsdt[0] and sha(by[b"DSDT"]) == dsdt[1] \
            and all(sig in by and len(by[sig]) == ln and sha(by[sig]) == p2
                    for sig, ln, p2 in PAYLOADS_COMMON)
        check(f"{tag} AcpiTables 9 payloads: DSDT pinned other-8 pinned", ok,
              str([(x.decode(errors="replace"), len(d)) for x, d in pls]))
    # SEC TE
    check("SEC VERSION_INFO sec identical both", a["ver"] == b["ver"])
    check("SEC TE len 499368 both, .text vsize 0x7bfc(fd18) vs 0x7ba8(fd17) +84",
          len(a["te"]) == len(b["te"]) == 499368
          and struct.unpack_from("<I", a["te"], 48)[0] == 0x7BFC
          and struct.unpack_from("<I", b["te"], 48)[0] == 0x7BA8,
          f"{struct.unpack_from('<I', a['te'], 48)[0]:#x}/{struct.unpack_from('<I', b['te'], 48)[0]:#x}")
    check("SEC TE +84 shift: fd18[0x3054:+32]==fd17[0x3000:], fd18[0x9054:+32]==fd17[0x9000:], realign 0xa000",
          a["te"][0x3054:0x3074] == b["te"][0x3000:0x3020]
          and a["te"][0x9054:0x9074] == b["te"][0x9000:0x9020]
          and a["te"][0xa000:0xa020] == b["te"][0xa000:0xa020])
    dby_te = sum(x != y for x, y in zip(a["te"], b["te"]))
    check("SEC TE diffbytes=29109, normalized strings equal after D3 mapping",
          dby_te == 29109 and norm_set(strs(a["te"])) == norm_set(strs(b["te"]))
          and norm_set(u16strs(a["te"])) == norm_set(u16strs(b["te"])),
          f"diff={dby_te}")
    check("SEC TE normalized delta w/o D3 map = exactly 5 D3 names fd18-only",
          norm_set(strs(a["te"]), d3=False) - norm_set(strs(b["te"]), d3=False) == D3_NAMES
          and not (norm_set(strs(b["te"]), d3=False) - norm_set(strs(a["te"]), d3=False)))
    # descriptor by-index diff
    diff_idx = []
    for idx, (ra, rb) in enumerate(zip(a["recs"], b["recs"])):
        if ra != rb:
            na = ra[:32].split(b"\x00")[0].decode(errors="replace")
            nb_ = rb[:32].split(b"\x00")[0].decode(errors="replace")
            aa, la = struct.unpack_from("<QQ", ra, 32)
            ab, lb = struct.unpack_from("<QQ", rb, 32)
            diff_idx.append((idx, na, nb_, aa, la, ab, lb))
    want_idx = {5, 8, 10, 12, 16, 84}
    ok_idx = {d[0] for d in diff_idx} == want_idx and all(
        (d[3] == d[5] and d[4] == d[6]) if d[0] != 84 else
        (d[1] == d[2] == "QTIMER" and d[3] == d[5] == 0x17C00000
         and d[4] == 0x100000 and d[6] == 0x110000)
        for d in diff_idx)
    check("desc 89 rec: exactly idx 5,8,10,12,16 D3-name-only + idx84 QTIMER len 0x100000 vs 0x110000",
          len(a["recs"]) == len(b["recs"]) == 89 and ok_idx,
          str([(d[0], d[1], d[2]) for d in diff_idx]))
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
    check("inner strings census 10899/10896 only63/60 common10836",
          len(sa) == 10899 and len(sb) == 10896 and len(sa - sb) == 63
          and len(sb - sa) == 60 and len(sa & sb) == 10836,
          f"{len(sa)}/{len(sb)} only {len(sa - sb)}/{len(sb - sa)} common {len(sa & sb)}")
    db = sum(1 for i in range(768) if a["fd"][i * 4096:(i + 1) * 4096] != b["fd"][i * 4096:(i + 1) * 4096])
    dby = sum(x != y for x, y in zip(a["fd"], b["fd"]))
    check("raw FD 4KiB census 768 blocks 280 diff 488 same 1101611 bytes",
          db == 280 and dby == 1101611, f"diffblocks={db} diffbytes={dby}")
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("FD18BIN-DELTA-NAMED", FD18_IMG_SHA, FD17_IMG_SHA, FD18_FD_SHA,
               FD17_FD_SHA, "UNKNOWN=0", "20482", "20386", "29109", "323770",
               "337189074d181b2f", "accec0de", "280", "1101611")))
    else:
        print("SKIP  audit tokens (FD18BIN1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(a["inn"])
        rows = walk(bytes(tampered), 8)
        r = next(x for x in rows if x["guid"] == ACPI_TABLES_GUID)
        dsdt_off = None
        for s_, oo, d in r["secs"]:
            if s_ == 0x19 and d[:4] == b"DSDT":
                dsdt_off = oo
        tampered[dsdt_off] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at inner off {dsdt_off:#x} in {seed_path}")
        trows = walk(seed_path.read_bytes(), 8)
        tpls = payloads_of(trows)
        dsdt = tpls[1][1]  # DSDT payload (sig byte flipped, match by position)
        bad = sha(dsdt) != DSDT18[1]
        check("DSDT payload sha pinned (seed copy)", not bad, sha(dsdt)[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        img2 = FD18_IMG.read_bytes()
        check("production fd18 img untouched by seed", sha(img2) == FD18_IMG_SHA)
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
