#!/usr/bin/env python3
"""RFS1 harness (stdlib only, read-only on out/ and source trees).

Live re-extracts orig/FD2/FD16/FD17 BdsDxe PEs (FD2BIN1 method, walk
logic reused from scripts/test-exitbs1.py / test-scm1.py); asserts EXITBS1
anchors (FD2 window [0x567a4:0x56da4) 29 runs, Modify-RFS run @0x56808,
SCM-locate @0x569a0, Call-EBS @0x56a00; orig cluster @0x55e60 lacks them),
ascii census RFS/Rfs/Modify/RemoteFile/FileSystem per FD, +-128B window
around FD2 Modify-RFS hit, FD16/FD17 Modify-RFS spot, RfsProtection.c
source lines. --seed flips 'R' of RFS in a tmp copy of FD2 inner FV
(tmp/phase-rfs1/seed-inner.bin, removed by harness) -> pinned inner sha
FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-rfs1"
AUDIT = ROOT / "RFS1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
BDS_GUID = "6D33944A-EC75-4855-A54D-809C75241F6C"
PHRASE = b"Failed to Modify RFS Protection"
# tag, img, img_sha, img_size, fd_sha, inner_sha, inner_len, count, bds_pe_sha, bds_pe_len
BUILDS = [
    ("orig", "out/Mu-hakios-orig.img",
     "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188", 1488896,
     "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
     "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6", 6664200, 92,
     "99f91cc54a3682952cfcfaad918821cf21f03160c27239d886b57e237f081ee2", 415744),
    ("fd2", "out/Mu-a71-boot-bisect.img",
     "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82", 1517568,
     "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f",
     "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c", 8896520, 94,
     "3c9e77fb0d925b0288b6b3156aba273af90dafc0f203505a6ccfbe0457a2f894", 435200),
    ("fd16", "out/Mu-a71-boot16-fd16.img",
     "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a", 1564672,
     "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
     "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270", 9232392, 97,
     "ff25c0318b88f83c371a61705659de7cd9388de64a8c0d0bba4b89deccbdff4c", 437760),
    ("fd17", "out/Mu-hakios-fd17.img",
     "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56", 1564672,
     "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
     "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 9232392, 97,
     "b07c33a0ba1ab51d5fe317d2371592b47a27264ea8c2bfe9eed8a1fcc51f7f21", 437760),
]
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
TOKENS = (b"RFS", b"Rfs", b"Modify", b"RemoteFile", b"FileSystem")
# expected ascii offsets per build (live probe actuals, harness-pinned)
EXP = {
    "orig": {b"RFS": [], b"Rfs": [], b"Modify": [], b"RemoteFile": [],
             b"FileSystem": [0x54407, 0x54430]},
    "fd2": {b"RFS": [0x5681D], b"Rfs": [0x54CE7, 0x553F7], b"Modify": [0x56816],
            b"RemoteFile": [], b"FileSystem": [0x54D5F, 0x54DA8]},
    "fd16": {b"RFS": [0x56C75], b"Rfs": [0x550E7, 0x557F7], b"Modify": [0x56C6E],
             b"RemoteFile": [], b"FileSystem": [0x5515F, 0x551A8]},
    "fd17": {b"RFS": [0x56C75], b"Rfs": [0x550E7, 0x557F7], b"Modify": [0x56C6E],
             b"RemoteFile": [], b"FileSystem": [0x5515F, 0x551A8]},
}
WIN_RUNS = [
    (0x5679D, "ailed to Create a New FV Boot Option! Status = %r"),
    (0x567D0, "%a: Failed to Initialize Boot Load Option! Status = %r"),
    (0x56808, "%a: Failed to Modify RFS Protection! Status = %r"),
    (0x56840, "[KEP] Failed to Unprotect Winload .text Section! Status = %r"),
    (0x56880, "[KEP] Failed to Reprotect Win"),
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


def offs(buf, pat):
    r, i = [], 0
    while True:
        j = buf.find(pat, i)
        if j < 0:
            break
        r.append(j)
        i = j + 1
    return r


def asc_runs(buf, base, minlen=4):
    return [(base + m.start(), m.group().decode("ascii"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, buf)]


def lines_of(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else []


def line_is(ls, n, token):
    return 1 <= n <= len(ls) and token in ls[n - 1]


def side(t):
    b = next(x for x in BUILDS if x[0] == t)
    (_, rel, img_sha, img_size, fd_sha, inner_sha, inner_len, count, pe_sha, pe_len) = b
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
    bds = next((r for r in rows if r["guid"] == BDS_GUID), None)
    check(f"{t} BdsDxe present type 0x07", bds is not None and bds["name"] == "BdsDxe" and bds["type"] == 0x07)
    pe = b"".join(d for s, o, d in bds["secs"] if s in (0x10, 0x12)) if bds else b""
    check(f"{t} BdsDxe PE len+sha pinned", len(pe) == pe_len and sha(pe) == pe_sha, f"len={len(pe)}")
    # --- Task 1: ascii census RFS/Rfs/Modify/RemoteFile/FileSystem (actual offsets)
    for tok in TOKENS:
        exp = EXP[t][tok]
        check(f"{t} ascii {tok.decode()} x{len(exp)} @{[hex(x) for x in exp]}",
              offs(pe, tok) == exp, f"got {[hex(x) for x in offs(pe, tok)]}")
    return dict(inn=inn, pe=pe)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for _, rel, *_ in BUILDS:
        if not (ROOT / rel).exists():
            block(f"missing {rel}")
    pbm = LIVE / "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c"
    rfs = LIVE / "Silicon/Qualcomm/QcomPkg/Library/RfsProtectionLib/RfsProtection.c"
    for p in (pbm, rfs):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    data = {t: side(t) for t, *_ in BUILDS}
    pe2, peo = data["fd2"]["pe"], data["orig"]["pe"]

    # --- EXITBS1 anchors MATCH (headline drift check)
    W0, W1 = 0x567A4, 0x56DA4
    runs2 = asc_runs(pe2[W0:W1], W0)
    check("MATCH EXITBS1 fd2 window [0x567a4:0x56da4) runs=29",
          len(runs2) == 29, f"runs={len(runs2)}")
    check("MATCH EXITBS1 fd2 Modify-RFS run @0x56808 SCM-locate @0x569a0 Call-EBS @0x56a00",
          pe2.find(b"%a: Failed to Modify RFS Protection! Status = %r") == 0x56808
          and pe2.find(b"%a: Failed to Locate SCM Protocol! Status = %r") == 0x569A0
          and pe2.find(b"%a: Failed to Call Exit Boot Services Callback! Status = %r") == 0x56A00)
    check("MATCH EXITBS1 orig cluster SFS run @0x55e60, three FD2-only interior strings x0 whole PE",
          peo.find(b"%a: Failed to get SFS Protocol! Status = %r") == 0x55E60
          and peo.count(b"%a: Failed to Modify RFS Protection! Status = %r") == 0
          and peo.count(b"%a: Failed to Locate SCM Protocol! Status = %r") == 0
          and peo.count(b"%a: Failed to Call Exit Boot Services Callback! Status = %r") == 0)
    check("orig Modify-RFS/RFS-family tokens x0 whole PE (no same-token window)",
          peo.count(b"Modify RFS") == 0 and peo.count(b"RFS") == 0 and peo.count(b"Rfs") == 0
          and peo.count(b"Modify") == 0 and peo.count(b"RemoteFile") == 0)

    # --- Task 2: FD2 +-128B around Modify-RFS RFS token @0x5681d
    c = 0x5681D
    win = pe2[c - 128:c + 128]
    wruns = asc_runs(win, c - 128)
    check(f"fd2 +-128B window [{c-128:#x}:{c+128:#x}) runs=5 exact (first/last edge-truncated)",
          wruns == WIN_RUNS, f"runs={wruns}")
    check("fd2 Rfs runs PrepareRfsProtection @0x54ce0 ProtectRfsSharedArea @0x553f0",
          pe2.find(b"PrepareRfsProtection") == 0x54CE0
          and pe2.find(b"ProtectRfsSharedArea") == 0x553F0)

    # --- Task 3: FD16/FD17 Modify-RFS spot (FD17BIN1 method, SCM1 PE pins)
    for t in ("fd16", "fd17"):
        pe = data[t]["pe"]
        check(f"{t} Modify-RFS phrase x1 @0x56c64 RFS @0x56c75 Modify-RFS run @0x56c60 (present)",
              offs(pe, PHRASE) == [0x56C64] and offs(pe, b"Modify RFS") == [0x56C6E]
              and pe.find(b"%a: Failed to Modify RFS Protection! Status = %r") == 0x56C60,
              f"phrase={[hex(x) for x in offs(pe, PHRASE)]}")

    # --- source context (RfsProtection.c + PBM caller, exact lines)
    rls = lines_of(rfs)
    check("RfsProtection.c:38 ProtectRfsSharedArea() fn (exact line)",
          line_is(rls, 38, "ProtectRfsSharedArea ()"))
    check("RfsProtection.c:91 ScmSipSysCall HYP_MEM_PROTECT_ASSIGN (exact line)",
          line_is(rls, 91, "mScmProtocol->ScmSipSysCall") and line_is(rls, 91, "HYP_MEM_PROTECT_ASSIGN"))
    check("RfsProtection.c:93 Modify-RFS DEBUG == PE phrase (exact line)",
          line_is(rls, 93, '"%a: Failed to Modify RFS Protection! Status = %r\\n", __FUNCTION__, Status'))
    pls = lines_of(pbm)
    check("PBM:119-122 DeviceBootManagerBdsEntry calls ProtectRfsSharedArea() (exact lines)",
          line_is(pls, 119, "DeviceBootManagerBdsEntry (")
          and line_is(pls, 122, "ProtectRfsSharedArea ();"))

    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("RFS1-TOKENS-NAMED", "0x5681d", "0x56808", "0x5679d", "0x5689d",
               "0x56c75", "0x56c64", "RemoteFile", "FileSystem")))
    else:
        print("SKIP  audit tokens (RFS1-AUDIT.md not written yet)")

    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(data["fd2"]["inn"])
        j = bytes(tampered).find(PHRASE)
        check("seed precondition: phrase present in tmp copy source", j > 0, hex(j))
        tampered[j + 17] ^= 0xFF  # 'R' of RFS inside phrase
        seed_path.write_bytes(bytes(tampered))
        raw = seed_path.read_bytes()
        check("FD2 inner sha pinned (seed copy)", sha(raw) == BUILDS[1][5], sha(raw)[:12])
        check("seed copy Modify-RFS phrase count 0 (tampered)", raw.count(PHRASE) == 0, str(raw.count(PHRASE)))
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
