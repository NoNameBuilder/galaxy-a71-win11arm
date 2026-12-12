#!/usr/bin/env python3
"""SCM1 harness (stdlib only, read-only on out/ and source trees).

Live re-extracts orig/FD2/FD16/FD17 BdsDxe PEs (FD2BIN1 method, walk
logic reused from scripts/test-bootorder1.py / test-fd2bin1.py); asserts
SCM census (ascii/utf16 SCM, Scm, full phrase) + SCM-hit offsets, FD2
+-128B window runs, MsBootPolicy literal/GUID + Internal Storage
neighbors, ScmDxe producer row all builds, Qcom PlatformBootManagerLib
source definition (Secure Channel Messaging, EFIScm.h:372) and scoped
\bSCM\b counts (Qcom lib vs BootManagerLib/MsBootOptionsLib/BdsDxe src).
--seed flips the SCM phrase byte in a tmp copy of FD2 inner FV ->
pinned inner sha / phrase count must FAIL rc1, production untouched.
Exit 0/1/2.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-scm1"
AUDIT = ROOT / "SCM1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
BDS_GUID = "6D33944A-EC75-4855-A54D-809C75241F6C"
SCMDXE_GUID = "2D7A83E3-E343-4FFB-9109-631F2EE11694"
MSPOL_GUID = uuid.UUID("50670071-478F-4BE7-AD13-8754F379C62F")
SCM_GUID = uuid.UUID("77ED108D-8524-4B8B-9D2E-34987AECB9C1")
PHRASE = b"Failed to Locate SCM Protocol"
# tag, img, img_sha, img_size, fd_sha, inner_sha, inner_len, count, bds_pe_sha,
# phrase_off(-1), scm_off(-1), mspol_guid_off, scm_guid_off(-1), scmdxe_off, internal_off
BUILDS = [
    ("orig", "out/Mu-hakios-orig.img",
     "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", 1488896,
     "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
     "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6", 6664200, 92,
     "99f91cc54a3682952cfcfaad918821cf21f03160c27239d886b57e237f081ee2",
     -1, -1, 0x5C420, -1, 376160, 0x578E8),
    ("fd2", "out/Mu-a71-boot-bisect.img",
     "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", 1517568,
     "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f",
     "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c", 8896520, 94,
     "3c9e77fb0d925b0288b6b3156aba273af90dafc0f203505a6ccfbe0457a2f894",
     0x569A4, 0x569B5, 0x5D040, 0x5D070, 568672, 0x583E8),
    ("fd16", "out/Mu-a71-boot16-fd16.img",
     "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", 1564672,
     "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
     "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270", 9232392, 97,
     "ff25c0318b88f83c371a61705659de7cd9388de64a8c0d0bba4b89deccbdff4c",
     0x56DFC, 0x56E0D, 0x5D950, 0x5D980, 575360, 0x58860),
    ("fd17", "out/Mu-hakios-fd17.img",
     "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", 1564672,
     "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
     "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 9232392, 97,
     "b07c33a0ba1ab51d5fe317d2371592b47a27264ea8c2bfe9eed8a1fcc51f7f21",
     0x56DFC, 0x56E0D, 0x5D950, 0x5D980, 575360, 0x58860),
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


def offs(buf, pat):
    r, i = [], 0
    while True:
        j = buf.find(pat, i)
        if j < 0:
            break
        r.append(j)
        i = j + 1
    return r


def side(t):
    b = next(x for x in BUILDS if x[0] == t)
    (_, rel, img_sha, img_size, fd_sha, inner_sha, inner_len, count, pe_sha,
     phr_off, scm_off, msp_off, scmg_off, scmdxe_off, int_off) = b
    img = (ROOT / rel).read_bytes()
    check(f"{t} img size+sha pinned", len(img) == img_size and sha(img) == img_sha,
          f"{len(img)} {sha(img)[:12]}")
    plain, fd, dec = embedded(img)
    check(f"{t} BootShim sha + gzip EOF + unused 388050",
          sha(plain[:464]) == SHIM_SHA and dec.eof and len(dec.unused_data) == 388050)
    check(f"{t} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fd_sha, sha(fd)[:12])
    inn = inner_of(fd)
    check(f"{t} inner len+sha pinned", len(inn) == inner_len and sha(inn) == inner_sha,
          f"{len(inn)} {sha(inn)[:12]}")
    rows = walk(inn, 8)
    check(f"{t} inner FFS count={count}", len(rows) == count, str(len(rows)))
    by_guid = {r["guid"]: r for r in rows}
    bds = by_guid.get(BDS_GUID)
    check(f"{t} BdsDxe present type 0x07", bds is not None and bds["name"] == "BdsDxe" and bds["type"] == 0x07)
    pe = b"".join(d for s, o, d in bds["secs"] if s in (0x10, 0x12)) if bds else b""
    check(f"{t} BdsDxe PE sha pinned", sha(pe) == pe_sha, f"len={len(pe)}")
    # --- SCM census: bare ascii/utf16 SCM, mixed-case Scm, full phrase
    exp_scm = 0 if t == "orig" else 1
    check(f"{t} BdsPE ascii SCMx{exp_scm} utf16 SCMx0 ascii/utf16 Scmx0",
          pe.count(b"SCM") == exp_scm and pe.count(u16("SCM")) == 0
          and pe.count(b"Scm") == 0 and pe.count(u16("Scm")) == 0,
          f"SCM={pe.count(b'SCM')}")
    check(f"{t} BdsPE phrase x{exp_scm} at pinned off",
          offs(pe, PHRASE) == ([] if phr_off < 0 else [phr_off])
          and (scm_off < 0 or offs(pe, b"SCM") == [scm_off]),
          f"phrase={offs(pe, PHRASE)}")
    check(f"{t} BdsPE HakiShim ascii {'x2' if t=='orig' else 'x0'} (contrast)",
          pe.count(b"HakiShim") == (2 if t == "orig" else 0), str(pe.count(b"HakiShim")))
    # --- MsBootPolicy: no literal string; GUID bytes + Internal Storage utf16
    check(f"{t} BdsPE MsBootPolicy literal x0 ascii+utf16",
          pe.count(b"MsBootPolicy") == 0 and pe.count(u16("MsBootPolicy")) == 0)
    check(f"{t} BdsPE MsBootPolicy GUID bytes_le x1 at {msp_off:#x}",
          offs(pe, MSPOL_GUID.bytes_le) == [msp_off], f"{offs(pe, MSPOL_GUID.bytes_le)}")
    check(f"{t} BdsPE ScmProtocol GUID bytes_le x{exp_scm}",
          offs(pe, SCM_GUID.bytes_le) == ([] if scmg_off < 0 else [scmg_off]),
          f"{offs(pe, SCM_GUID.bytes_le)}")
    check(f"{t} BdsPE utf16 Internal Storage x1 at {int_off:#x}",
          offs(pe, u16("Internal Storage")) == [int_off])
    # --- Qcom consumer function-name fragments (FD2+ only)
    frags = (b"ExitBootServicesCallback", b"DeviceBootManagerAfterConsole",
             b"RegisterEBSCallback", b"ProtectRfsSharedArea")
    check(f"{t} BdsPE Qcom fragments {'x1ea' if t!='orig' else 'x0ea'}",
          all(pe.count(f) == exp_scm for f in frags),
          ",".join(f"{f.decode()}={pe.count(f)}" for f in frags))
    # --- producer module ScmDxe present all builds (unchanged prebuilt)
    sd = by_guid.get(SCMDXE_GUID)
    check(f"{t} ScmDxe UI row type0x07 size49222 off{scmdxe_off}",
          sd is not None and sd["name"] == "ScmDxe" and sd["type"] == 0x07
          and sd["size"] == 49222 and sd["off"] == scmdxe_off,
          f"{sd['off'] if sd else None}")
    return dict(inn=inn, rows=rows, pe=pe)


EXTS = {".c", ".h", ".inf", ".dec", ".dsc", ".fdf", ".inc"}


def scm_counts(base):
    sub = word = 0
    for p in base.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        if "Build" in p.parts or ".git" in p.parts:
            continue
        for l in p.read_text(errors="replace").splitlines():
            if "SCM" in l:
                sub += 1
            if re.search(r"\bSCM\b", l):
                word += 1
    return sub, word


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for _, rel, *_ in BUILDS:
        if not (ROOT / rel).exists():
            block(f"missing {rel}")
    pbm = LIVE / "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c"
    efis = LIVE / "Silicon/Qualcomm/QcomPkg/Include/Protocol/EFIScm.h"
    for p in (pbm, efis):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    data = {t: side(t) for t, *_ in BUILDS}

    # --- FD2 +-128B window around SCM hit (PE off 0x569b5): quoted runs
    pe2 = data["fd2"]["pe"]
    win = pe2[0x569B5 - 128:0x569B5 + 128]
    for tok, exp_off in (("%a: Failed to get SFS Protocol! Status = %r", 0x56940),
                         ("%a: Failed to Locate GOP Protocol! Status = %r", 0x56970),
                         ("%a: Failed to Locate SCM Protocol! Status = %r", 0x569A0),
                         ("%a: Failed to Locate FV2 Protocol! Status = %r", 0x569D0)):
        check(f"fd2 SCM window run @{exp_off:#x} {tok[:40]}",
              win.find(tok.encode()) == exp_off - (0x569B5 - 128) and pe2.find(tok.encode()) == exp_off)
    # MsBootPolicy neighbors: Internal Storage window sits in utf16 string table
    check("fd2 Internal Storage window neighbours UsbMassStorage/USB Storage",
          pe2[0x583E8 - 128:0x583E8 + 128].find(u16("UsbMassStorage")) == 0x583C8 - (0x583E8 - 128)
          and pe2.find(u16("USB Storage")) == 0x58410)

    # --- source definition sites (SCM expansion + consumer + producer iface)
    check("EFIScm.h:372 expansion Secure Channel Messaging (SCM)",
          has_line(efis, "Qualcomm Technologies Inc Secure Channel Messaging (SCM) Protocol interface."))
    ls = lines_of(efis)
    check("EFIScm.h:377-384 QCOM_SCM_PROTOCOL struct + ScmExitBootServicesHandler field",
          has_line(efis, "struct _QCOM_SCM_PROTOCOL {")
          and has_line(efis, "QCOM_SCM_EXIT_BOOT_SERVICES ScmExitBootServicesHandler;"))
    dec = LIVE / "Silicon/Qualcomm/QcomPkg/QcomPkg.dec"
    check("QcomPkg.dec:66 gQcomScmProtocolGuid 77ED108D-8524-4B8B-9D2E-34987AECB9C1",
          has_line(dec, "gQcomScmProtocolGuid") and has_line(dec, "0x77ED108D, 0x8524, 0x4B8B"))
    check("PlatformBootManager.c:5 include EFIScm.h; :81 ScmProtocol decl; :84 LocateProtocol",
          has_line(pbm, "#include <Protocol/EFIScm.h>")
          and has_line(pbm, "QCOM_SCM_PROTOCOL *ScmProtocol;")
          and has_line(pbm, "gBS->LocateProtocol (&gQcomScmProtocolGuid, NULL, (VOID *)&ScmProtocol);"))
    check("PlatformBootManager.c:86 Failed-to-Locate debug == PE phrase (with ! Status = %r)",
          has_line(pbm, '"%a: Failed to Locate SCM Protocol! Status = %r\\n", __FUNCTION__, Status'))
    check("PlatformBootManager.c:76 ExitBootServicesCallback fn; :91 ScmExitBootServicesHandler call",
          has_line(pbm, "ExitBootServicesCallback (")
          and has_line(pbm, "Status = ScmProtocol->ScmExitBootServicesHandler(ScmProtocol);"))
    check("PlatformBootManager.c:109 EBS event reg; :119-125 DeviceBootManagerBdsEntry registers it",
          has_line(pbm, "&gEfiEventExitBootServicesGuid")
          and has_line(pbm, "DeviceBootManagerBdsEntry (")
          and has_line(pbm, "RegisterEBSCallback ();"))
    check("PlatformBootManager.c:18-22 BeforeConsole no-op return NULL (SCM not in boot-order path)",
          has_line(pbm, "DeviceBootManagerBeforeConsole (") and has_line(pbm, "return NULL;"))
    rfs = LIVE / "Silicon/Qualcomm/QcomPkg/Library/RfsProtectionLib/RfsProtection.c"
    check("RfsProtection.c secondary SCM consumer (same LocateProtocol + debug literal :118-120)",
          has_line(rfs, "gBS->LocateProtocol (&gQcomScmProtocolGuid, NULL, (VOID *)&mScmProtocol);")
          and has_line(rfs, '"%a: Failed to Locate SCM Protocol! Status = %r\\n", __FUNCTION__, Status'))

    # --- scoped \bSCM\b counts (source trees named in task)
    scopes = [
        ("QcomPlatformBootManagerLib", LIVE / "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib", 3, 2),
        ("SiliciumBootManagerLib", LIVE / "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib", 0, 0),
        ("MsBootOptionsLib", LIVE / "Silicon/Silicium/SiliciumPkg/Library/MsBootOptionsLib", 0, 0),
        ("BdsDxeSrc", LIVE / "Mu_Basecore/MdeModulePkg/Universal/BdsDxe", 0, 0),
    ]
    for name, base, exp_sub, exp_word in scopes:
        sub, word = scm_counts(base)
        check(f"scope {name} SCM-substring={exp_sub} SCM-word={exp_word}", (sub, word) == (exp_sub, exp_word),
              f"got {sub}/{word}")

    # --- MsBootPolicy registration chain lines (BOOTORDER1 read-first pins)
    bm = LIVE / "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c"
    msb = LIVE / "Silicon/Silicium/SiliciumPkg/Library/MsBootOptionsLib/MsBootOptionsLib.c"
    check("BootManager.c:48 MsBootOptionsLibRegisterDefaultBootOptions()",
          has_line(bm, "MsBootOptionsLibRegisterDefaultBootOptions ();"))
    mls = lines_of(msb)
    i246 = next((i for i, l in enumerate(mls) if 'L"Internal Storage"' in l), -1)
    check("MsBootOptionsLib.c:246 Internal Storage first via gMsBootPolicyFileGuid SSD (UINTN)-1",
          i246 == 245 and "gMsBootPolicyFileGuid" in mls[i246] and '"SSD"' in mls[i246],
          f"line={i246+1}")
    check("a71.dsc:143 DeviceBootManagerLib override (orig HakiShim registrar)",
          has_line(LIVE / "Platforms/Samsung/a71Pkg/a71.dsc",
                   "DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf"))

    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("SCM1-IDENTITY-NAMED", "Secure Channel Messaging", "77ED108D-8524-4B8B",
               "ExitBootServicesCallback", "ScmDxe", "0x569b5", "0x569a4")))
    else:
        print("SKIP  audit tokens (SCM1-AUDIT.md not written yet)")

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(data["fd2"]["inn"])
        j = bytes(tampered).find(PHRASE)
        check("seed precondition: phrase present in tmp copy source", j > 0, hex(j))
        tampered[j + 17] ^= 0xFF  # 'S' of SCM inside phrase
        seed_path.write_bytes(bytes(tampered))
        raw = seed_path.read_bytes()
        check("FD2 inner sha pinned (seed copy)", sha(raw) == BUILDS[1][5], sha(raw)[:12])
        check("seed copy SCM phrase count 0 (tampered)", raw.count(PHRASE) == 0, str(raw.count(PHRASE)))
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
