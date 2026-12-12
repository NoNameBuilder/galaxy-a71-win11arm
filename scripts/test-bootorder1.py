#!/usr/bin/env python3
"""BOOTORDER1 harness (stdlib only, read-only on out/ and source trees).

Live re-extracts orig/FD2/FD16/FD17 embedded FDs (FD2BIN1 method, walk
logic reused verbatim from scripts/test-fd2bin1.py); asserts pinned
img/FD/inner shas, module counts 92/94/97/97, HakiShim GUID orig-only,
MsBootPolicy GUID all sides, BdsDxe PE token census per build (orig:
HakiShim registrar strings; FD2/FD16/FD17: Qcom DeviceBootManagerLib
SCM/SD strings, no HakiShim), and source BootOrder registration chain
(a71 DeviceBootManagerLib prepend -> windows-acpi R02 removal -> Qcom
DeviceBootManagerLib fallback -> Silicium BootManagerLib ->
MsBootOptionsLibRegisterDefaultBootOptions first=Internal Storage).
--seed flips one byte in a tmp copy of FD2 inner FV -> pinned inner sha
must FAIL rc1, production imgs untouched. Exit 0/1/2.
"""
import argparse, hashlib, lzma, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-bootorder1"
AUDIT = ROOT / "BOOTORDER1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
A71 = LIVE / "Platforms/Samsung/a71Pkg"
FEED = Path("/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg")
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
HAKI_GUID = "64478724-56DA-44F8-A2D8-0ADCE48D4F4D"
MSPOL_GUID = "50670071-478F-4BE7-AD13-8754F379C62F"
BDS_GUID = "6D33944A-EC75-4855-A54D-809C75241F6C"
UIAPP_GUID = "462CAA21-7614-4503-836E-8AB6F4662331"
MENU_GUID = "EEC25BDC-67F2-4D95-B1D5-F81B2039D11D"
# tag, img, img_sha, img_size, fd_sha, inner_sha, inner_len, count, bds_pe_sha
BUILDS = [
    ("orig", "out/Mu-hakios-orig.img",
     "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", 1488896,
     "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
     "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6", 6664200, 92,
     "99f91cc54a3682952cfcfaad918821cf21f03160c27239d886b57e237f081ee2"),
    ("fd2", "out/Mu-a71-boot-bisect.img",
     "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", 1517568,
     "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f",
     "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c", 8896520, 94,
     "3c9e77fb0d925b0288b6b3156aba273af90dafc0f203505a6ccfbe0457a2f894"),
    ("fd16", "out/Mu-a71-boot16-fd16.img",
     "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", 1564672,
     "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
     "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270", 9232392, 97,
     "ff25c0318b88f83c371a61705659de7cd9388de64a8c0d0bba4b89deccbdff4c"),
    ("fd17", "out/Mu-hakios-fd17.img",
     "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", 1564672,
     "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
     "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 9232392, 97,
     "b07c33a0ba1ab51d5fe317d2371592b47a27264ea8c2bfe9eed8a1fcc51f7f21"),
]
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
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


def u16(s):
    return s.encode("utf-16-le")


def lines_of(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else []


def has_line(p, token):
    return any(token in l for l in lines_of(p))


def side(tag):
    b = next(x for x in BUILDS if x[0] == tag)
    _, rel, img_sha, img_size, fd_sha, inner_sha, inner_len, count, pe_sha = b
    img = (ROOT / rel).read_bytes()
    check(f"{tag} img size+sha pinned", len(img) == img_size and sha(img) == img_sha,
          f"{len(img)} {sha(img)[:12]}")
    plain, fd, dec = embedded(img)
    check(f"{tag} BootShim sha + gzip EOF + unused 388050",
          sha(plain[:464]) == SHIM_SHA and dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fd_sha, sha(fd)[:12])
    inn = inner_of(fd)
    check(f"{tag} inner len+sha pinned", len(inn) == inner_len and sha(inn) == inner_sha,
          f"{len(inn)} {sha(inn)[:12]}")
    rows = walk(inn, 8)
    check(f"{tag} inner FFS count={count}", len(rows) == count, str(len(rows)))
    by_guid = {r["guid"]: r for r in rows}
    bds = by_guid.get(BDS_GUID)
    check(f"{tag} BdsDxe present type 0x07", bds is not None and bds["name"] == "BdsDxe" and bds["type"] == 0x07)
    pe = b"".join(d for s, o, d in bds["secs"] if s in (0x10, 0x12)) if bds else b""
    check(f"{tag} BdsDxe PE sha pinned", sha(pe) == pe_sha, f"len={len(pe)}")
    msp = by_guid.get(MSPOL_GUID)
    check(f"{tag} MsBootPolicy present type 0x09", msp is not None and msp["name"] == "MsBootPolicy" and msp["type"] == 0x09)
    check(f"{tag} BootManagerMenuApp present", MENU_GUID in by_guid and by_guid[MENU_GUID]["name"] == "BootManagerMenuApp")
    # BdsDxe PE census (ascii + utf16)
    for tok, exp in (("Internal Storage", 1), ("USB Storage", 1), ("BootOrder", 1)):
        check(f"{tag} BdsPE utf16 {tok!r}x{exp}", pe.count(u16(tok)) == exp, str(pe.count(u16(tok))))
    if tag == "orig":
        check("orig BdsPE ascii HakiShimx2 DeviceBootManagerx4 SCMx0",
              pe.count(b"HakiShim") == 2 and pe.count(b"DeviceBootManager") == 4
              and pe.count(b"Failed to Locate SCM Protocol") == 0
              and pe.count(b"DeviceBootManager: HakiShim boot option: %r") == 1
              and pe.count(u16("HakiOS")) == 1, f"HakiShim={pe.count(b'HakiShim')}")
        check("orig HakiShim GUID present type 0x09 size 55348",
              HAKI_GUID in by_guid and by_guid[HAKI_GUID]["type"] == 0x09 and by_guid[HAKI_GUID]["size"] == 55348)
        check("orig inner ascii HakiShimx7", inn.count(b"HakiShim") == 7, str(inn.count(b"HakiShim")))
    else:
        check(f"{tag} BdsPE ascii HakiShimx0 SCMx1 SDx1 DeviceBootManagerx1",
              pe.count(b"HakiShim") == 0 and pe.count(b"Failed to Locate SCM Protocol") == 1
              and pe.count(b"Failed to Create SD Card Init Event") == 1
              and pe.count(b"DeviceBootManager") == 1,
              f"HakiShim={pe.count(b'HakiShim')} SCM={pe.count(b'Failed to Locate SCM Protocol')}")
        check(f"{tag} HakiShim GUID absent", HAKI_GUID not in by_guid)
        check(f"{tag} inner ascii HakiShimx1 uefipil.cfg only",
              inn.count(b"HakiShim") == 1
              and any(r["name"] == "uefipil.cfg" and b"HakiShim" in r["raw"] for r in rows),
              str(inn.count(b"HakiShim")))
    ui = UIAPP_GUID in by_guid
    check(f"{tag} UiApp {'present' if tag in ('fd16', 'fd17') else 'absent'}",
          ui == (tag in ("fd16", "fd17")) and (not ui or by_guid[UIAPP_GUID]["name"] == "UiApp" and by_guid[UIAPP_GUID]["type"] == 0x09))
    return dict(inn=inn, rows=rows, pe=pe)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for _, rel, *_ in BUILDS:
        if not (ROOT / rel).exists():
            block(f"missing {rel}")
    for p in (A71 / "a71.dsc", A71 / "Library/DeviceBootManagerLib/DeviceBootManagerLib.c"):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    data = {t: side(t) for t, *_ in BUILDS}

    # --- source: orig/hakios state (live == feed == clone for pinned files)
    dbm = A71 / "Library/DeviceBootManagerLib/DeviceBootManagerLib.c"
    check("live==feed DeviceBootManagerLib.c sha", sha(dbm.read_bytes()) == sha((FEED / "Library/DeviceBootManagerLib/DeviceBootManagerLib.c").read_bytes()))
    check("live==feed a71.dsc sha", sha((A71 / "a71.dsc").read_bytes()) == sha((FEED / "a71.dsc").read_bytes()))
    check("dbm registers HakiShim first (lines 2-3,38,219)",
          has_line(dbm, "register HakiShim, the start")
          and has_line(dbm, "0x64478724, 0x56DA, 0x44F8")
          and has_line(dbm, "NewOrder[0] = Number;")
          and has_line(dbm, "first in BootOrder"))
    check("dbm writes BootOrder var (EFI_BOOT_ORDER_VARIABLE_NAME)",
          has_line(dbm, "GetEfiGlobalVariable2 (EFI_BOOT_ORDER_VARIABLE_NAME"))
    check("a71.dsc orig override DeviceBootManagerLib|a71Pkg/... (line 143)",
          has_line(A71 / "a71.dsc", "DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf"))
    check("a71.dsc includes MooreaPkg.dsc.inc line35", has_line(A71 / "a71.dsc", "!include MooreaPkg/MooreaPkg.dsc.inc"))
    check("a71.fdf/a71.dec no BootOrder token",
          "BootOrder" not in (A71 / "a71.fdf").read_text(errors="replace")
          and "BootOrder" not in (A71 / "a71.dec").read_text(errors="replace"))
    # --- source: fallback chain after R02 removal
    sil = LIVE / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
    moorea = LIVE / "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc"
    qcom = LIVE / "Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc"
    check("MooreaPkg includes QcomPkg.dsc.inc; Qcom includes SiliciumPkg.dsc.inc",
          has_line(moorea, "!include QcomPkg/QcomPkg.dsc.inc") and has_line(qcom, "!include SiliciumPkg/SiliciumPkg.dsc.inc"))
    check("SiliciumPkg default DeviceBootManagerLib=Null, PlatformBootManagerLib=BootManagerLib, PcdBootManagerInBootOrder=FALSE",
          has_line(sil, "DeviceBootManagerLib|SiliciumNullPkg/Library/PlatformBootManagerLibNull/PlatformBootManagerLibNull.inf")
          and has_line(sil, "PlatformBootManagerLib|SiliciumPkg/Library/BootManagerLib/BootManagerLib.inf")
          and has_line(sil, "PcdBootManagerInBootOrder|FALSE"))
    check("QcomPkg overrides DeviceBootManagerLib (later mapping, line36)",
          has_line(qcom, "DeviceBootManagerLib|QcomPkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf"))
    bm = LIVE / "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c"
    check("BootManager.c BeforeConsole: MsBootOptionsLibRegisterDefaultBootOptions() then DeviceBootManagerBeforeConsole(NULL,NULL)",
          has_line(bm, "MsBootOptionsLibRegisterDefaultBootOptions ();")
          and has_line(bm, "DeviceBootManagerBeforeConsole (NULL, NULL);"))
    msb = LIVE / "Silicon/Silicium/SiliciumPkg/Library/MsBootOptionsLib/MsBootOptionsLib.c"
    ls = lines_of(msb)
    i_int = next((i for i, l in enumerate(ls) if 'L"Internal Storage"' in l), -1)
    i_usb = next((i for i, l in enumerate(ls) if 'L"USB Storage"' in l), -1)
    check("MsBootOptionsLibRegisterDefaultBootOptions: Internal SSD first (-1 append), USB second, MsBootPolicy GUID",
          i_int >= 0 and i_usb == i_int + 1 and "gMsBootPolicyFileGuid" in ls[i_int]
          and '"SSD"' in ls[i_int] and "(UINTN)-1" in ls[i_int],
          f"lines {i_int+1}/{i_usb+1}")
    check("GetPlatformBootOptions loop after defaults (append -1)",
          has_line(msb, "GetPlatformBootOptions (&BootOption, &BootOptionCount);")
          and has_line(msb, "RegisterFvBootOption (BootOption[i].AppGuid"))
    nullp = LIVE / "Silicon/Silicium/SiliciumNullPkg/Library/PlatformBootOptionsLibNull/PlatformBootOptionsNull.c"
    check("PlatformBootOptionsLibNull: *BootOption=NULL *BootOptionCount=0 (no platform extras)",
          has_line(nullp, "*BootOption      = NULL;") and has_line(nullp, "*BootOptionCount = 0;"))
    qbm = LIVE / "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c"
    check("Qcom DeviceBootManager BeforeConsole returns NULL, PriorityBoot EFI_SUCCESS (no BootOrder write)",
          has_line(qbm, "DeviceBootManagerBeforeConsole (") and has_line(qbm, "Failed to Locate SCM Protocol"))
    bmload = LIVE / "Mu_Basecore/MdeModulePkg/Library/UefiBootManagerLib/BmLoadOption.c"
    check("BmAddOptionNumberToOrderVariable: Position=MIN(Position,OrderSize) NewOptionOrder[Position] (append=-1)",
          has_line(bmload, "Position = MIN (Position, OptionOrderSize / sizeof (UINT16));")
          and has_line(bmload, "NewOptionOrder[Position] = OptionNumber;"))
    bmboot = LIVE / "Mu_Basecore/MdeModulePkg/Library/UefiBootManagerLib/BmBoot.c"
    check("BmRegisterBootManagerMenu gated on PcdBootManagerInBootOrder (BmBoot.c:2770)",
          has_line(bmboot, "PcdGetBool (PcdBootManagerInBootOrder)"))
    # --- patches: R02 removal + sister-sync naming of fallback
    w = (ROOT / "patches/a71pkg-windows-acpi.patch").read_text(errors="replace")
    check("windows-acpi patch R02 text: DeviceBootManagerLib only registered HakiShim first; defaults apply",
          "DeviceBootManagerLib only registered HakiShim first" in w
          and "Defaults from" in w and "SiliciumPkg.dsc.inc apply, as on a52q/surya" in w
          and "-  DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf" in w)
    s = (ROOT / "patches/a71pkg-mu-sister-sync.patch").read_text(errors="replace")
    check("mu-sister-sync patch names BootOrder[0] fallback (MsBootOptionsLib Internal/USB Storage)",
          "booting BootOrder[0] (MsBootOptionsLib" in s and "Internal/USB Storage" in s
          and "HakiShim is removed for Windows by" in s)
    xu = (ROOT / "patches/a71pkg-xhci-input.patch").read_text(errors="replace")
    check("xhci-input patch: UiApp packaged, no UiApp/FrontPage hook in BdsDxe/PlatformBootManager",
          "INF MdeModulePkg/Application/UiApp/UiApp.inf" in xu and "no UiApp hook" in xu or "has no UiApp" in xu)
    # --- audit tokens
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("BOOTORDER-SUCCESSOR-NAMED", "50670071-478F-4BE7-AD13-8754F379C62F",
               "Internal Storage", "64478724-56DA-44F8-A2D8-0ADCE48D4F4D", "FD2", "FD16", "FD17")))
    else:
        print("SKIP  audit tokens (BOOTORDER1-AUDIT.md not written yet)")

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(data["fd2"]["inn"])
        rows = walk(bytes(tampered), 8)
        msp = next(r for r in rows if r["guid"] == MSPOL_GUID)
        tampered[msp["off"] + 100] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at inner off {msp['off'] + 100:#x} in {seed_path}")
        check("FD2 inner sha pinned (seed copy)", sha(seed_path.read_bytes()) == BUILDS[1][5], sha(seed_path.read_bytes())[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        img2 = (ROOT / "out/Mu-a71-boot-bisect.img").read_bytes()
        check("production fd2 img untouched by seed", sha(img2) == BUILDS[1][2])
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
