#!/usr/bin/env python3
"""CNTFRQ1 harness (stdlib only, read-only on out/ and trees).
Live re-extracts 4 imgs (orig/FD2/FD16/FD17) per SECTE1/FD2BIN1 method,
asserts pinned img/FD/SEC-FFS/TE sha+size, TE hdr, strings census
(ArmArchTimerLib.c / TimerFreq != 0 counts+offsets, ascii>=8 unique),
<Q 19200000 literal counts in SEC FFS, patch tokens, live Moorea
PlatformHelper.S stub, Moorea+a71Pkg scoped zeros (incl CNTVCR),
feed ArmGenericTimerSetTimerFreq defs with 0 callers, audit tokens.
--seed flips TimerFreq byte in tmp copy of FD17 TE -> FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED."""
import argparse, hashlib, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-cntfrq1"
AUDIT = ROOT / "CNTFRQ1-AUDIT.md"
PATCH = ROOT / "patches/el3-cnt-enable.patch"
MOOREA_PH = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S")
MOOREA = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg")
A71PKG = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
FEED_ARM = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/ArmPkg")
UEFI = Path("/home/signalss/a71/uefi")
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
# tag, img, img_size, img_sha, fd_sha, ffs_size, ffs_sha, te_len, te_sha, nsec, entry, uniq8, arm_cnt, tf_cnt, q19200
BUILDS = [
 ("orig", "out/Mu-hakios-orig.img", 1488896, "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188",
  "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721", 360376,
  "dabeb0ef1e09482cc06460ca2db4e451a59783de0805c0d004cc85c697d5e710", 360104,
  "1338b760ce238630626eeec5a069950c8a3d776842cdf18ceb3d648425124b42", 79, 0x57000, 272, 0, 0, 0),
 ("FD2", "out/Mu-a71-boot-bisect.img", 1517568, "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
  "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", 495544,
  "eeea3a8d9c28bc1e1091e8218d3708857aa13ee6e33a3cc5dd9a5d67c7d38be1", 495272,
  "451d762c609ccec8b4b2564012723c7025723c7ce4d047331d349f5853eea5f7", 111, 0x78000, 276, 1, 1, 0),
 ("FD16", "out/Mu-a71-boot16-fd16.img", 1564672, "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a",
  "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d", 499640,
  "98669ea541a9ee644e05407558e54feae36ad868200dd3af8890885be5e15187", 499368,
  "c0dc86a06c7a1f7ef214c9a4c3371c3e378832a56c079fc74a59b80d8e4535e5", 111, 0x79000, 287, 1, 1, 1),
 ("FD17", "out/Mu-hakios-fd17.img", 1564672, "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56",
  "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c", 499640,
  "1d6c5e030c4dbd234527bbbf14e7035d33f568fbe5b20158500c13fc0f54d131", 499368,
  "bf6aa25d11d7b3d4d1d7eccd71335492db31719ec1d153339c728ae8ec6bc33c", 111, 0x79000, 287, 1, 1, 1),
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
    ks, = struct.unpack_from("<I", img, 8)
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d


def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    return fvlen, (a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0]) if ext else a8(base + hlen))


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
        secs, q = [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            secs.append((st, q + 4, blob[q + 4:q + ss]))
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(), type=blob[p + 0x12],
                         size=size, secs=secs, raw=blob[p:p + size]))
        p = a8(p + size)
    return rows


def scoped_files(base, exts):
    return [h for h in base.rglob("*") if h.is_file() and h.suffix in exts]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in [ROOT / b[1] for b in BUILDS] + [AUDIT, PATCH, MOOREA_PH]:
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    q19200 = struct.pack("<Q", 19200000)
    tes = {}
    for (tag, rel, isz, isha, fdsha, ffssz, ffssha, telen, tesha, nsec, entry, uniq8, armc, tfc, qc) in BUILDS:
        img = (ROOT / rel).read_bytes()
        check(f"{tag} img size+sha pinned", len(img) == isz and sha(img) == isha, f"{len(img)} {sha(img)[:12]}")
        plain, fd, dec = embedded(img)
        check(f"{tag} shim+gzipEOF+FD pinned", sha(plain[:464]) == SHIM_SHA and dec.eof
              and len(dec.unused_data) == 388050 and len(fd) == 3145728 and sha(fd) == fdsha)
        rows = walk(fd, 0)
        ok_sec = len(rows) == 2 and rows[0]["guid"] == SEC_GUID and rows[0]["type"] == 0x03 and rows[0]["off"] == 0x48
        check(f"{tag} outer SEC first FFS @0x48", ok_sec)
        sec = rows[0]
        check(f"{tag} SEC FFS size+sha+sections pinned", sec["size"] == ffssz and sha(sec["raw"]) == ffssha
              and [(s, len(d)) for s, o, d in sec["secs"]] == [(0x18, 240), (0x12, telen)],
              f"off={sec['off']:#x} size={sec['size']}")
        te = next(d for s, o, d in sec["secs"] if s == 0x12)
        tes[tag] = te
        check(f"{tag} SEC TE size+sha pinned", len(te) == telen and sha(te) == tesha)
        sig, mach, ns, sub, stripped, ent, basecode, imgbase = struct.unpack_from("<HHBBHIIQ", te, 0)
        check(f"{tag} TE hdr VZ/AA64/nsec/entry", (sig, mach, ns, ent) == (0x5A56, 0xAA64, nsec, entry),
              f"nsec={ns} entry={ent:#x}")
        strs = set(m.group().decode() for m in re.finditer(rb"[ -~]{8,}", te))
        timer_strs = sorted(s for s in strs if "Timer" in s)
        exp_timer = [] if armc == 0 else ["ArmArchTimerLib.c", "TimerFreq != 0"]
        check(f"{tag} ascii>=8 unique pinned + Timer strings", len(strs) == uniq8 and timer_strs == exp_timer,
              f"uniq={len(strs)} timer={timer_strs}")
        aoff = te.find(b"ArmArchTimerLib.c")
        toff = te.find(b"TimerFreq != 0")
        check(f"{tag} ArmArchTimerLib.c count pinned", te.count(b"ArmArchTimerLib.c") == armc
              and (armc == 0 or aoff == 0xA920), f"off={aoff:#x}" if aoff >= 0 else "absent")
        check(f"{tag} TimerFreq != 0 count pinned", te.count(b"TimerFreq != 0") == tfc
              and (tfc == 0 or toff == 0xAAE8), f"off={toff:#x}" if toff >= 0 else "absent")
        fdoff = fd.find(q19200)
        check(f"{tag} SEC <Q19200000> count pinned", sec["raw"].count(q19200) == qc
              and fd.count(q19200) == qc and (qc == 0 or fdoff == 0x73030),
              f"fd_off={fdoff:#x}" if fdoff >= 0 else "absent")
        check(f"{tag} TE register-name strings absent", te.count(b"cntfrq_el0") == 0 and te.count(b"cnthctl_el2") == 0)
    # patch mechanism tokens
    ptxt = PATCH.read_text(errors="replace")
    check("patch cntfrq x2 cnthctl x2 19200000 x1", ptxt.count("cntfrq_el0") == 2
          and ptxt.count("cnthctl_el2") == 2 and ptxt.count("19200000") == 1)
    check("patch msr cntfrq set-if-zero + msr cnthctl + CurrentEL",
          ptxt.count("msr   cntfrq_el0, x0") == 1 and ptxt.count("msr   cnthctl_el2, x1") == 1
          and ptxt.count("mrs   x0, CurrentEL") == 1 and "cbnz  x0, 2f" in ptxt and "cntvcr" not in ptxt.lower())
    # live Moorea stub (orig/FD2 baseline source)
    ph = MOOREA_PH.read_text(errors="replace")
    check("live Moorea PlatformHelper.S stub only", ph.count("// Nothing to do Here.") == 1
          and ph.count("cntfrq_el0") == 0 and ph.count("cnthctl_el2") == 0
          and ph.count("19200000") == 0 and ph.count("msr") == 0
          and ph.count("PlatformAssemblyInitialize") == 1)
    # scoped Moorea+a71Pkg zeros incl CNTVCR distinction
    for name, base, expfiles in (("MooreaPkg", MOOREA, 5), ("a71Pkg", A71PKG, 13)):
        files = scoped_files(base, (".S", ".c", ".h", ".inc", ".dsc"))
        tot = {t: 0 for t in ("cntfrq_el0", "cnthctl_el2", "cntvcr", "CNTVCR", "19200000",
                              "ArmWriteCntFrq", "ArmGenericTimerSetTimerFreq")}
        pasm = 0
        for h in files:
            t = h.read_text(errors="replace")
            for k in tot:
                tot[k] += t.count(k)
            pasm += t.count("PlatformAssemblyInitialize")
        check(f"{name} scoped files+zeros (cntfrq/cnthctl/cntvcr/19200000/setter)",
              len(files) == expfiles and all(v == 0 for v in tot.values()),
              f"files={len(files)} pasm={pasm} tot={tot}")
    # dead write primitive: feed 3 defs/decl, uefi Silicon/Platforms 0 files
    feed_hits = [(str(h), h.read_text(errors="replace").count("ArmGenericTimerSetTimerFreq"))
                 for h in scoped_files(FEED_ARM, (".c", ".h", ".S", ".inf"))
                 if "ArmGenericTimerSetTimerFreq" in h.read_text(errors="replace")]
    check("feed ArmPkg SetTimerFreq = 3 files x1 (header/Phy/Virt defs)",
          len(feed_hits) == 3 and all(c == 1 for _, c in feed_hits), str(feed_hits))
    phy = (FEED_ARM / "Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c").read_text(errors="replace")
    check("feed Phy ArmWriteCntFrq x1 + ArmReadCntFrq return", phy.count("ArmWriteCntFrq (FreqInHz);") == 1
          and phy.count("return ArmReadCntFrq ();") == 1)
    for name, base in (("uefi Silicon", UEFI / "Silicon"), ("uefi Platforms", UEFI / "Platforms")):
        hits = [h for h in scoped_files(base, (".c", ".h", ".S", ".inf"))
                if "ArmGenericTimerSetTimerFreq" in h.read_text(errors="replace")]
        check(f"{name} SetTimerFreq callers 0 files", len(hits) == 0, str(hits[:3]))
    arm_lib = FEED_ARM / "Library/ArmArchTimerLib/ArmArchTimerLib.c"
    alt = arm_lib.read_text(errors="replace")
    check("feed ArmArchTimerLib ASSERT TimerFreq x1 + mrs chain tokens",
          alt.count("ASSERT (TimerFreq != 0);") == 1 and alt.count("GetPlatformTimerFreq (") == 3
          and alt.count("TimerFreq = ArmGenericTimerGetTimerFreq ();") == 1)
    # prior-audit tokens
    def audit_toks(fn, toks):
        t = (ROOT / fn).read_text(errors="replace") if (ROOT / fn).exists() else ""
        check(f"{fn} tokens", all(x in t for x in toks))
    audit_toks("TIMERASSERT1-AUDIT.md", ("TIMERASSERT-RISK", "absent from FD2 stack", "19200000"))
    audit_toks("FD16BUILD-AUDIT.md", ("el3-cnt-enable", "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"))
    audit_toks("FD17HAKIOS1-AUDIT.md", ("el3-cnt-enable", "APPLIES", "cnthctl_el2"))
    audit_toks("SECTE1-AUDIT.md", ("ArmArchTimerLib.c", "TimerFreq != 0", "0xA920", "0xAAE8"))
    audit_toks("FD17BIN1-AUDIT.md", ("499640", "ArmArchTimerLib.c"))
    audit_toks("CNTFRQ1-AUDIT.md", ("CNTFRQ-TABLE-NAMED", "orig patch=NO assert=NO", "FD2 patch=NO assert=YES",
                                    "FD16 patch=YES assert=YES", "FD17 patch=YES assert=YES",
                                    "0xa920", "0xaae8", "0x73030",
                                    "c0dc86a06c7a1f7ef214c9a4c3371c3e378832a56c079fc74a59b80d8e4535e5",
                                    "bf6aa25d11d7b3d4d1d7eccd71335492db31719ec1d153339c728ae8ec6bc33c"))
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-te.bin"
        tampered = bytearray(tes["FD17"])
        off = tampered.find(b"TimerFreq")
        tampered[off] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at TE off {off:#x} in {seed_path}")
        check("FD17 SEC TE sha pinned (seed copy)", sha(seed_path.read_bytes()) ==
              "bf6aa25d11d7b3d4d1d7eccd71335492db31719ec1d153339c728ae8ec6bc33c", sha(seed_path.read_bytes())[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production FD17 img untouched by seed",
              sha((ROOT / "out/Mu-hakios-fd17.img").read_bytes()) ==
              "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56")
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
