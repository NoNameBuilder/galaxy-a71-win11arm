#!/usr/bin/env python3
"""EXITBS1 harness (stdlib only, read-only on out/ and source trees).

Live re-extracts orig/FD2 BdsDxe PEs (FD2BIN1 method, walk logic reused
from scripts/test-scm1.py / test-scmdxe1.py / test-bootorder1.py);
asserts SCM-phrase anchor offsets, FD2 window PE 0x567a4..0x56da4
(0x569a4-512 .. +1024) printable runs + token census, orig same-offset
window (runs/token zeros, region shifted) and orig analogous
SFS-anchored window (FD2-only interior strings). --seed flips the 'S'
of SCM in a tmp copy of FD2 inner FV (tmp/phase-exitbs1/seed-inner.bin,
removed by harness) -> pinned inner sha FAIL rc1, production untouched.
Exit 0/1/2.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-exitbs1"
AUDIT = ROOT / "EXITBS1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
BDS_GUID = "6D33944A-EC75-4855-A54D-809C75241F6C"
PHRASE = b"Failed to Locate SCM Protocol"
ANCHOR = 0x569A4
W0, W1 = ANCHOR - 512, ANCHOR + 1024  # 0x567a4..0x56da4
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


def u16_runs(buf, minlen=4):
    return re.findall(rb"(?:[\x20-\x7e]\x00){%d,}" % minlen, buf)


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
    return dict(inn=inn, pe=pe)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for _, rel, *_ in BUILDS:
        if not (ROOT / rel).exists():
            block(f"missing {rel}")
    pbm = LIVE / "Silicon/Qualcomm/QcomPkg/Library/PlatformBootManagerLib/PlatformBootManager.c"
    if not pbm.exists():
        block(f"missing {pbm}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    data = {t: side(t) for t, *_ in BUILDS}
    pe2, peo = data["fd2"]["pe"], data["orig"]["pe"]
    win2 = pe2[W0:W1]
    runs2 = asc_runs(win2, W0)

    # --- anchors (MATCH SCM1/SCMDXE1 or headline drift)
    check("fd2 SCM phrase x1 @0x569a4, SCM token @0x569b5 (MATCH SCM1)",
          offs(pe2, PHRASE) == [0x569A4] and offs(pe2, b"SCM") == [0x569B5],
          f"phrase={[hex(x) for x in offs(pe2, PHRASE)]}")
    check("orig SCM phrase/SCM x0 whole PE (MATCH SCM1)",
          peo.count(PHRASE) == 0 and peo.count(b"SCM") == 0)
    check("fd2 SFS run @0x56940 GOP @0x56970 SCM @0x569a0 FV2 @0x569d0 CallEBS @0x56a00 (MATCH SCM1)",
          pe2.find(b"%a: Failed to get SFS Protocol! Status = %r") == 0x56940
          and pe2.find(b"%a: Failed to Locate GOP Protocol! Status = %r") == 0x56970
          and pe2.find(b"%a: Failed to Locate SCM Protocol! Status = %r") == 0x569A0
          and pe2.find(b"%a: Failed to Locate FV2 Protocol! Status = %r") == 0x569D0
          and pe2.find(b"%a: Failed to Call Exit Boot Services Callback! Status = %r") == 0x56A00)

    # --- Task 1/2: FD2 window runs + token census (actuals)
    check(f"fd2 window [{W0:#x}:{W1:#x}) ascii>=4 runs=29 utf16runs=0",
          len(runs2) == 29 and len(u16_runs(win2)) == 0 and all(len(t) >= 4 for _, t in runs2),
          f"runs={len(runs2)}")
    check("fd2 window edge runs truncated (first @W0 'o Create a New FV...', last @0x56d88 '...setup t')",
          runs2[0] == (W0, "o Create a New FV Boot Option! Status = %r")
          and runs2[-1] == (0x56D88, "[%a %a:%d] we aren't setup t"),
          f"first={runs2[0]!r} last={runs2[-1]!r}")
    check("fd2 window tokens ExitBootServices=0 Callback=1@0x56a26 Handler=0 Scm=0 SCM=1@0x569b5",
          win2.count(b"ExitBootServices") == 0 and offs(win2, b"Callback") == [0x56A26 - W0]
          and win2.count(b"Handler") == 0 and win2.count(b"Scm") == 0
          and offs(win2, b"SCM") == [0x569B5 - W0]
          and offs(win2, b"Exit Boot Services") == [0x56A13 - W0],
          f"Callback={[hex(W0+x) for x in offs(win2, b'Callback')]}")
    check("fd2 window protocol fragments GOP=2@0x56985,0x56b2d SFS=1@0x56952 FV2=1@0x569e5",
          offs(win2, b"GOP") == [0x56985 - W0, 0x56B2D - W0]
          and offs(win2, b"SFS") == [0x56952 - W0] and offs(win2, b"FV2") == [0x569E5 - W0])
    check("fd2 wholePE ExitBootServices=2@0x54d88,0x566cd Callback=10 Handler=0 Scm=0 SCM=1 ScmExitBootServicesHandler=0",
          offs(pe2, b"ExitBootServices") == [0x54D88, 0x566CD] and pe2.count(b"Callback") == 10
          and pe2.count(b"Handler") == 0 and pe2.count(b"Scm") == 0 and pe2.count(b"SCM") == 1
          and pe2.count(b"ScmExitBootServicesHandler") == 0
          and offs(pe2, b"ExitBootServicesCallback") == [0x54D88]
          and offs(pe2, b"RegisterEBSCallback") == [0x54DD0],
          f"EBS={[hex(x) for x in offs(pe2, b'ExitBootServices')]} Callback={pe2.count(b'Callback')}")
    check("fd2 wholePE utf16 ExitBootServices/Callback/Handler/Scm x0",
          all(pe2.count(s.encode("utf-16-le")) == 0
              for s in ("ExitBootServices", "Callback", "Handler", "Scm")))

    # --- Task 3a: orig same-offset window (shift proof)
    wino = peo[W0:W1]
    runso = asc_runs(wino, W0)
    check("orig same-offset window runs=39 (different region, shift 0xae0)",
          len(runso) == 39 and len(u16_runs(wino)) == 0, f"runs={len(runso)}")
    check("orig same-offset tokens ExitBootServices/Callback/Handler/Scm/SCM/GOP/SFS/FV2 all 0 in window",
          all(wino.count(t) == 0 for t in (b"ExitBootServices", b"Callback", b"Handler", b"Scm",
                                            b"SCM", b"Exit Boot Services", b"GOP", b"SFS", b"FV2")))
    check("orig same-offset window contains HakiShim run @0x567c0 (orig-only region marker)",
          peo.find(b"DeviceBootManager: HakiShim %g not found in any FV") == 0x567C0)

    # --- Task 3b: orig analogous window anchored at its SFS phrase @0x55e64
    check("orig SFS phrase @0x55e64 GOP-phrase @0x55e94 FV2-phrase @0x55ec4 (shift 0xae0, SCM slot +0x30)",
          offs(peo, b"Failed to get SFS Protocol") == [0x55E64]
          and offs(peo, b"Failed to Locate GOP Protocol") == [0x55E94, 0x55FCC]
          and offs(peo, b"Failed to Locate FV2 Protocol") == [0x55EC4])
    A0, A1 = 0x55E64 - 512, 0x55E64 + 1024
    wina = peo[A0:A1]
    runsa = asc_runs(wina, A0)
    check(f"orig analogous window [{A0:#x}:{A1:#x}) runs=30",
          len(runsa) == 30, f"runs={len(runsa)}")
    check("orig analogous tokens ExitBootServices=0 Callback=1@0x55c65(edge) Handler=0 Scm=0 SCM=0 ExitBootServices(spaced)=0",
          wina.count(b"ExitBootServices") == 0 and offs(wina, b"Callback") == [0x55C65 - A0]
          and wina.count(b"Handler") == 0 and wina.count(b"Scm") == 0 and wina.count(b"SCM") == 0
          and wina.count(b"Exit Boot Services") == 0,
          f"Callback={[hex(A0+x) for x in offs(wina, b'Callback')]} first={runsa[0]!r}")
    check("orig analogous protocol GOP=2@0x55ea5,0x55fdd SFS=1@0x55e72 FV2=1@0x55ed5",
          offs(wina, b"GOP") == [0x55EA5 - A0, 0x55FDD - A0]
          and offs(wina, b"SFS") == [0x55E72 - A0] and offs(wina, b"FV2") == [0x55ED5 - A0])
    check("orig wholePE ExitBootServices=0 Callback=7 Handler=0 Scm=0 SCM=0 GOP=5 SFS=1 FV2=1",
          peo.count(b"ExitBootServices") == 0 and peo.count(b"Callback") == 7
          and peo.count(b"Handler") == 0 and peo.count(b"Scm") == 0 and peo.count(b"SCM") == 0
          and peo.count(b"GOP") == 5 and peo.count(b"SFS") == 1 and peo.count(b"FV2") == 1)
    fd2_only = {t for _, t in runs2} - {t for _, t in runsa}
    fd2_edge = {"o Create a New FV Boot Option! Status = %r", "[%a %a:%d] we aren't setup t"}
    check("FD2-only interior strings vs orig-analogous = SCM-locate + Call-EBS-Callback + Modify-RFS (edge pair excluded)",
          fd2_only - fd2_edge == {
              "%a: Failed to Locate SCM Protocol! Status = %r",
              "%a: Failed to Call Exit Boot Services Callback! Status = %r",
              "%a: Failed to Modify RFS Protection! Status = %r"},
          f"only={sorted(fd2_only)}")

    # --- source context (PlatformBootManager.c exact lines, SCMDXE1 pins)
    pls = lines_of(pbm)
    check("PBM:76 ExitBootServicesCallback (exact line)", line_is(pls, 76, "ExitBootServicesCallback ("))
    check("PBM:84 LocateProtocol SCM (exact line)",
          line_is(pls, 84, "gBS->LocateProtocol (&gQcomScmProtocolGuid, NULL, (VOID *)&ScmProtocol);"))
    check("PBM:86-87 SCM locate failure DEBUG+return (exact lines)",
          line_is(pls, 86, '"%a: Failed to Locate SCM Protocol! Status = %r\\n", __FUNCTION__, Status')
          and pls[86].strip() == "return;")
    check("PBM:90-91 // Call Exit Boot Services Callback + ScmExitBootServicesHandler call (exact lines)",
          line_is(pls, 90, "// Call Exit Boot Services Callback")
          and line_is(pls, 91, "Status = ScmProtocol->ScmExitBootServicesHandler(ScmProtocol);"))
    check("PBM:93-94 handler-call failure DEBUG+return (exact lines)",
          line_is(pls, 93, '"%a: Failed to Call Exit Boot Services Callback! Status = %r\\n", __FUNCTION__, Status')
          and pls[93].strip() == "return;")
    check("PBM:103 RegisterEBSCallback + :109 CreateEventEx gEfiEventExitBootServicesGuid + :111 Create-ExitBootServices-Event debug",
          line_is(pls, 103, "RegisterEBSCallback ()")
          and line_is(pls, 109, "&gEfiEventExitBootServicesGuid")
          and line_is(pls, 111, '"%a: Failed to Create ExitBootServices Event! Status = %r\\n", __FUNCTION__, Status'))
    check("PBM:119-125 DeviceBootManagerBdsEntry -> RegisterEBSCallback (exact lines)",
          line_is(pls, 119, "DeviceBootManagerBdsEntry (")
          and line_is(pls, 122, "ProtectRfsSharedArea ();")
          and line_is(pls, 125, "RegisterEBSCallback ();"))

    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("EXITBS-CALLBACKS-NAMED", "0x569a4", "0x56940", "0x56970", "0x569a0",
               "0x569d0", "0x56a00", "0x567a4", "0x56da4", "0x55e64", "0x55c64",
               "ExitBootServicesCallback", "ScmExitBootServicesHandler", "RegisterEBSCallback")))
    else:
        print("SKIP  audit tokens (EXITBS1-AUDIT.md not written yet)")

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
