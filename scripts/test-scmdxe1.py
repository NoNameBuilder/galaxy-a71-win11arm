#!/usr/bin/env python3
"""SCMDXE1 harness (stdlib only, read-only on out/ and source trees).

Live re-extracts orig/FD2/FD16/FD17 (FD2BIN1 method, walk logic reused
from scripts/test-scm1.py / test-bootorder1.py / test-fd2bin1.py);
asserts ScmDxe census per FD (GUID 2D7A83E3-E343-4FFB-9109-631F2EE11694,
type 0x07, FFS 49222 / PE 49152, pinned PE+FFS shas, sections, tokens),
SCM protocol GUID 77ED108D-8524-4B8B-9D2E-34987AECB9C1 bytes_le x1
@PE 0xa040 in ScmDxe all FDs, BdsDxe GUID bytes_le 0/1/1/1 pinned
(FD2 0x5d070, FD16/FD17 0x5d980; MATCH SCM1), EFIScm.h:372 + dec:66
live line pins, PlatformBootManager.c:86 +-10 context exact-index.
--seed flips first GUID byte in a tmp copy of FD2 inner FV at the
ScmDxe hit (tmp/phase-scmdxe1/seed-inner.bin, removed by harness) ->
pinned inner sha + ScmDxe GUID count FAIL rc1, production untouched.
Exit 0/1/2.
"""
import argparse, hashlib, lzma, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-scmdxe1"
AUDIT = ROOT / "SCMDXE1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
BDS_GUID = "6D33944A-EC75-4855-A54D-809C75241F6C"
SCMDXE_GUID = "2D7A83E3-E343-4FFB-9109-631F2EE11694"
SCM_GUID = uuid.UUID("77ED108D-8524-4B8B-9D2E-34987AECB9C1")
SCMDXE_FFS_SHA = "4c49248a3e1e55b8b4ec3b5f023e9303d541b24e1466027fbaa1d8e9454d6639"
SCMDXE_PE_SHA = "0888b0f9b3876e4e78baaf92adb9dcca7dd7a369583ef58511af85ab1498d84f"
# tag,img,img_sha,img_size,fd_sha,inner_sha,inner_len,count,bds_pe_sha,
# bds_pe_len,scmg_off(-1),phrase_off(-1),scm_off(-1),scmdxe_off
BUILDS = [
    ("orig", "out/Mu-hakios-orig.img",
     "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", 1488896,
     "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
     "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6", 6664200, 92,
     "99f91cc54a3682952cfcfaad918821cf21f03160c27239d886b57e237f081ee2", 415744,
     -1, -1, -1, 376160),
    ("fd2", "out/Mu-a71-boot-bisect.img",
     "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", 1517568,
     "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f",
     "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c", 8896520, 94,
     "3c9e77fb0d925b0288b6b3156aba273af90dafc0f203505a6ccfbe0457a2f894", 435200,
     0x5D070, 0x569A4, 0x569B5, 568672),
    ("fd16", "out/Mu-a71-boot16-fd16.img",
     "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", 1564672,
     "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
     "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270", 9232392, 97,
     "ff25c0318b88f83c371a61705659de7cd9388de64a8c0d0bba4b89deccbdff4c", 437760,
     0x5D980, 0x56DFC, 0x56E0D, 575360),
    ("fd17", "out/Mu-hakios-fd17.img",
     "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", 1564672,
     "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
     "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 9232392, 97,
     "b07c33a0ba1ab51d5fe317d2371592b47a27264ea8c2bfe9eed8a1fcc51f7f21", 437760,
     0x5D980, 0x56DFC, 0x56E0D, 575360),
]
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
PHRASE = b"Failed to Locate SCM Protocol"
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


def offs(buf, pat):
    r, i = [], 0
    while True:
        j = buf.find(pat, i)
        if j < 0:
            break
        r.append(j)
        i = j + 1
    return r


def lines_of(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else []


def line_is(ls, n, token):  # 1-based exact-index line contains token
    return 1 <= n <= len(ls) and token in ls[n - 1]


def pe_of(row):
    return b"".join(d for s, o, d in row["secs"] if s in (0x10, 0x12)) if row else b""


def side(t):
    b = next(x for x in BUILDS if x[0] == t)
    (_, rel, img_sha, img_size, fd_sha, inner_sha, inner_len, count, bds_sha,
     bds_len, scmg_off, phr_off, scm_off, sd_off) = b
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
    # --- ScmDxe producer census (Task 1/2)
    sd = by_guid.get(SCMDXE_GUID)
    check(f"{t} ScmDxe PRESENT guid/type0x07/name/size49222/off{sd_off}",
          sd is not None and sd["name"] == "ScmDxe" and sd["type"] == 0x07
          and sd["size"] == 49222 and sd["off"] == sd_off,
          f"{sd['off'] if sd else None}/{sd['name'] if sd else None}")
    sdpe = pe_of(sd) if sd else b""
    check(f"{t} ScmDxe PE len49152 sha pinned + FFSraw sha pinned",
          len(sdpe) == 49152 and sha(sdpe) == SCMDXE_PE_SHA
          and sd is not None and sha(sd["raw"]) == SCMDXE_FFS_SHA,
          f"len={len(sdpe)} {sha(sdpe)[:12] if sdpe else '-'}")
    check(f"{t} ScmDxe secs [(0x13,18),(0x10,49152),(0x15,14)] peoff 0xe58",
          sd is not None and [(s, len(d)) for s, o, d in sd["secs"]] == [(0x13, 18), (0x10, 49152), (0x15, 14)]
          and sdpe[:2] == b"MZ" and struct.unpack_from("<I", sdpe, 0x3C)[0] == 0xE58
          and sdpe[0xE58:0xE58 + 4] == b"PE\x00\x00")
    check(f"{t} ScmDxe PE SCMproto GUID bytes_le x1 @0xa040 (be x0, rawFFS @0xa074)",
          offs(sdpe, SCM_GUID.bytes_le) == [0xA040]
          and sdpe.count(SCM_GUID.bytes) == 0
          and sd is not None and offs(sd["raw"], SCM_GUID.bytes_le) == [0xA074],
          f"{[hex(x) for x in offs(sdpe, SCM_GUID.bytes_le)]}")
    check(f"{t} ScmDxe PE tokens Scm x5 ScmDxe x3 SCM x0",
          sdpe.count(b"Scm") == 5 and sdpe.count(b"ScmDxe") == 3 and sdpe.count(b"SCM") == 0,
          f"Scm={sdpe.count(b'Scm')}")
    # --- BdsDxe consumer GUID/phrase sanity (MATCH SCM1)
    bds = by_guid.get(BDS_GUID)
    pe = pe_of(bds) if bds else b""
    check(f"{t} BdsDxe present type0x07 PElen{bds_len} sha pinned",
          bds is not None and bds["name"] == "BdsDxe" and bds["type"] == 0x07
          and len(pe) == bds_len and sha(pe) == bds_sha, f"len={len(pe)}")
    check(f"{t} BdsPE SCMproto GUID bytes_le {'x0' if scmg_off<0 else 'x1 @'+hex(scmg_off)}",
          offs(pe, SCM_GUID.bytes_le) == ([] if scmg_off < 0 else [scmg_off])
          and pe.count(SCM_GUID.bytes) == 0,
          f"{[hex(x) for x in offs(pe, SCM_GUID.bytes_le)]}")
    check(f"{t} BdsPE SCM phrase {'x0' if phr_off<0 else 'x1 @'+hex(phr_off)}",
          offs(pe, PHRASE) == ([] if phr_off < 0 else [phr_off])
          and (scm_off < 0 or offs(pe, b"SCM") == [scm_off]),
          f"{[hex(x) for x in offs(pe, PHRASE)]}")
    return dict(inn=inn, rows=rows, sd_off=sd_off)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for _, rel, *_ in BUILDS:
        if not (ROOT / rel).exists():
            block(f"missing {rel}")
    efis = LIVE / "Silicon/Qualcomm/QcomPkg/Include/Protocol/EFIScm.h"
    pbm = LIVE / "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c"
    dec_p = LIVE / "Silicon/Qualcomm/QcomPkg/QcomPkg.dec"
    for p in (efis, pbm, dec_p):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    data = {t: side(t) for t, *_ in BUILDS}

    # --- EFIScm.h / dec live exact-index pins (MATCH SCM1)
    els = lines_of(efis)
    check("EFIScm.h:57 extern gQcomScmProtocolGuid (exact line)",
          line_is(els, 57, "extern EFI_GUID gQcomScmProtocolGuid;"))
    check("EFIScm.h:197 Interface for sending a command to the SCM DXE (exact line)",
          line_is(els, 197, "Interface for sending a command to the SCM DXE."))
    check("EFIScm.h:372 Secure Channel Messaging (SCM) (exact line, MATCH SCM1)",
          line_is(els, 372, "Qualcomm Technologies Inc Secure Channel Messaging (SCM) Protocol interface."))
    check("EFIScm.h:377 struct + :384 ScmExitBootServicesHandler field (exact lines)",
          line_is(els, 377, "struct _QCOM_SCM_PROTOCOL {")
          and line_is(els, 384, "QCOM_SCM_EXIT_BOOT_SERVICES ScmExitBootServicesHandler;"))
    dls = lines_of(dec_p)
    check("QcomPkg.dec:66 gQcomScmProtocolGuid 77ED108D-8524-4B8B (exact line)",
          line_is(dls, 66, "gQcomScmProtocolGuid")
          and line_is(dls, 66, "0x77ED108D, 0x8524, 0x4B8B")
          and line_is(dls, 66, "0x9D, 0x2E, 0x34, 0x98, 0x7A, 0xEC, 0xB9, 0xC1"))
    check("SCM GUID bytes_le hex 8d10ed7724858b4b9d2e34987aecb9c1",
          SCM_GUID.bytes_le.hex() == "8d10ed7724858b4b9d2e34987aecb9c1")

    # --- PlatformBootManager.c:86 +-10 exact-index context (Task 3)
    pls = lines_of(pbm)
    check("PBM:76 ExitBootServicesCallback (exact line)",
          line_is(pls, 76, "ExitBootServicesCallback ("))
    check("PBM:81 QCOM_SCM_PROTOCOL *ScmProtocol; (exact line)",
          line_is(pls, 81, "QCOM_SCM_PROTOCOL *ScmProtocol;"))
    check("PBM:83 // Locate SCM Protocol (exact line)",
          line_is(pls, 83, "// Locate SCM Protocol"))
    check("PBM:84 LocateProtocol &gQcomScmProtocolGuid (exact line)",
          line_is(pls, 84, "gBS->LocateProtocol (&gQcomScmProtocolGuid, NULL, (VOID *)&ScmProtocol);"))
    check("PBM:86 Failed to Locate SCM Protocol debug (exact line)",
          line_is(pls, 86, '"%a: Failed to Locate SCM Protocol! Status = %r\\n", __FUNCTION__, Status'))
    check("PBM:87 return; on locate failure (exact line)",
          pls[86].strip() == "return;")
    check("PBM:90 // Call Exit Boot Services Callback (exact line)",
          line_is(pls, 90, "// Call Exit Boot Services Callback"))
    check("PBM:91 ScmExitBootServicesHandler call (exact line)",
          line_is(pls, 91, "Status = ScmProtocol->ScmExitBootServicesHandler(ScmProtocol);"))
    check("PBM:93 Failed to Call Exit Boot Services Callback debug (exact line)",
          line_is(pls, 93, '"%a: Failed to Call Exit Boot Services Callback! Status = %r\\n", __FUNCTION__, Status'))
    check("PBM:109 EBS event reg + :119/:125 DeviceBootManagerBdsEntry/RegisterEBSCallback",
          line_is(pls, 109, "&gEfiEventExitBootServicesGuid")
          and line_is(pls, 119, "DeviceBootManagerBdsEntry (")
          and line_is(pls, 125, "RegisterEBSCallback ();"))

    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("SCMDXE-PRODUCER-NAMED", "2D7A83E3-E343-4FFB-9109-631F2EE11694",
               "77ED108D-8524-4B8B-9D2E-34987AECB9C1", "0888b0f9b3876e4e78baaf92adb9dcca7dd7a369583ef58511af85ab1498d84f",
               "49222", "49152", "0xa040", "0x5d070", "0x5d980", "0x569b5",
               "Secure Channel Messaging", "ExitBootServicesCallback", "ScmExitBootServicesHandler")))
    else:
        print("SKIP  audit tokens (SCMDXE1-AUDIT.md not written yet)")

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        sd_off = data["fd2"]["sd_off"]
        tampered = bytearray(data["fd2"]["inn"])
        pos = sd_off + 0xA074  # ScmDxe FFS-raw offset of SCM GUID bytes_le in FD2 inner
        check("seed precondition: GUID bytes_le at ScmDxe hit in tmp source",
              bytes(tampered[pos:pos + 16]) == SCM_GUID.bytes_le, hex(pos))
        tampered[pos] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        raw = seed_path.read_bytes()
        check("FD2 inner sha pinned (seed copy)", sha(raw) == BUILDS[1][5], sha(raw)[:12])
        srows = walk(raw, 8)
        ssd = next((r for r in srows if r["guid"] == SCMDXE_GUID), None)
        check("seed copy ScmDxe PE SCM GUID bytes_le x1 @0xa040 (tampered)",
              ssd is not None and offs(pe_of(ssd), SCM_GUID.bytes_le) == [0xA040],
              f"{[hex(x) for x in offs(pe_of(ssd), SCM_GUID.bytes_le)] if ssd else None}")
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
