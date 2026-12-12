#!/usr/bin/env python3
"""XHCI1 harness (stdlib only, read-only on out/, nice -n 10, <=30s).
Reuses FD2BIN1/FD17BIN1 inner-FV walk (LZMA FORMAT_ALONE, UI 0x15 name)
and APRIORI1 GUID-list parse (RAW 0x19, 16B bytes_le chunks).
Live re-inventory of XhciPciEmulation (BEB12BEE...) + XhciDxe (B7F50E91...)
in orig/FD2/FD16/FD17: presence, inner idx, FFS size/sha, PE size/sha,
APRIORI idx53-54, ASCII token census in XhciDxe PE (FD16 vs FD17 equal),
audit tokens. --seed: flip B7F50E91 token in tmp audit copy -> FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-xhci1"
AUDIT = ROOT / "XHCI1-AUDIT.md"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
APRIORI_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
EMU_GUID = "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"
DXE_GUID = "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
# tag, img, img_size, img_sha, fd_sha, inner_len, inner_sha, nmod, apriori_n
SIDES = [
    ("orig", "out/Mu-hakios-orig.img", 1488896,
     "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188",
     "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
     6664200, "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6", 92, 71),
    ("fd2", "out/Mu-a71-boot-bisect.img", 1517568,
     "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
     "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f",
     8896520, "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c", 94, 71),
    ("fd16", "out/Mu-a71-boot16-fd16.img", 1564672,
     "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a",
     "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d",
     9232392, "a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270", 97, 73),
    ("fd17", "out/Mu-hakios-fd17.img", 1564672,
     "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56",
     "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
     9232392, "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 97, 73),
]
# guid -> (name, ffs_size, ffs_sha, pe_len, pe_sha, peoff)
EXPECT = {
    EMU_GUID: ("XhciPciEmulation", 41266,
               "4a1902155ae0c667be307da679f19ff086ffb86b00c2b71bcbee7bf8599fd45c",
               40960, "2b6b7290b9ddadd6c8c7e62a4e238ec445e37d992d31ca3a6f8743aaf8918ba6"),
    DXE_GUID: ("XhciDxe", 98352,
               "af3d11165a86f247c5576d72c7a8da63590e58bee428c3ea17e31a4291dd6ccb",
               98304, "63cc92a03b6274ea7f0afa21b5eb7c16d7d252fa4cf15fff8c59b613c95b2b95"),
}
fails = []
blocked = False

def sha(b): return hashlib.sha256(b).hexdigest()
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok
def block(label, detail=""):
    global blocked; blocked = True; print(f"BLOCKED  {label}  {detail}")
def a8(x): return (x + 7) & ~7

def embedded(img):
    ks, = struct.unpack_from("<I", img, 8)
    d = zlib.decompressobj(31); plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d

def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext: return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)

def walk(blob, base):  # FD17BIN1/test-fd17bin1.py walk, verbatim logic
    fvlen, start = fv_start(blob, base); rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end: break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pl = blob[q + 4:q + ss]; secs.append((st, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(), type=blob[p + 0x12],
                         size=size, name=name, secs=secs, raw=blob[p:p + size]))
        p = a8(p + size)
    return rows

def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little"); doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])

def census(pe):
    strs = [m.group().decode() for m in re.finditer(rb"[ -~]{4,}", pe)]
    filt = [s for s in strs if any(t in s.lower() for t in ("dwc3", "xhci", "usb"))]
    return dict(dwc3=pe.count(b"dwc3"), DWC3=pe.count(b"DWC3"),
                usb_lo=pe.lower().count(b"usb"), USB=pe.count(b"USB"),
                xhci_lo=pe.lower().count(b"xhci"), Xhci=pe.count(b"Xhci"),
                XHCI=pe.count(b"XHCI"), filt=filt)

def parse_side(spec):
    tag, rel, isz, isha, fsha, ilen, isha2, nmod, apn = spec
    p = ROOT / rel
    if not p.exists(): block(tag + " img", f"missing {p}"); return None
    img = p.read_bytes(); before = sha(img)
    check(f"{tag} img size+sha pinned", len(img) == isz and before == isha, f"{len(img)} {before[:12]}")
    plain, fd, dec = embedded(img)
    check(f"{tag} shim sha + gzip EOF unused388050", sha(plain[:464]) == SHIM_SHA and dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fsha, sha(fd)[:12])
    inn = inner_of(fd)
    check(f"{tag} inner len+sha pinned modules={nmod}", len(inn) == ilen and sha(inn) == isha2 and len(walk(inn, 8)) == nmod, f"{len(inn)} {sha(inn)[:12]}")
    rows = walk(inn, 8)
    ap = next((r for r in rows if r["guid"] == APRIORI_GUID), None)
    gl = []
    if ap:
        raw = ap["secs"][0][1]
        gl = [str(uuid.UUID(bytes_le=raw[i:i+16])).upper() for i in range(0, len(raw) - 15, 16)]
    check(f"{tag} APRIORI count={apn}", len(gl) == apn, f"n={len(gl)}")
    namemap = {r["guid"]: r["name"] for r in rows}
    check(f"{tag} GUID->UI-name names exact pair absent-or-present",
          all(namemap.get(g) in (None, EXPECT[g][0]) for g in EXPECT)
          and not [r for r in rows if r["name"] in ("XhciDxe", "XhciPciEmulation") and r["guid"] not in EXPECT])
    check(f"{tag} img read-only hash stable", sha(p.read_bytes()) == before)
    return dict(tag=tag, rows=rows, gl=gl, namemap=namemap)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT; seed = None
    if args.seed:
        if not AUDIT.exists(): block("audit missing for seed"); print("RESULT BLOCKED"); return 2
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-AUDIT.md"
        seed.write_bytes(AUDIT.read_bytes().replace(DXE_GUID.encode(), b"C" + DXE_GUID.encode()[1:]))
        audit_path = seed; print(f"SEED flipped XhciDxe GUID token in {seed}")
    sides = {}
    for spec in SIDES:
        s = parse_side(spec)
        if s: sides[spec[0]] = s
    if blocked: print("RESULT BLOCKED"); return 2
    pes = {}
    for tag in ("orig", "fd2", "fd16", "fd17"):
        s = sides[tag]; present = tag in ("fd16", "fd17")
        for g, (nm, fsz, fsha, plen, psha) in EXPECT.items():
            hits = [r for r in s["rows"] if r["guid"] == g]
            idxs = [i for i, r in enumerate(s["rows"]) if r["guid"] == g]
            if present:
                pe = next((pl for st, pl in hits[0]["secs"] if st == 0x10), b"") if hits else b""
                exp_idx = 63 if g == EMU_GUID else 64
                peoff, = struct.unpack_from("<I", pe, 0x3C) if len(pe) > 0x40 else (0,)
                ok = (len(hits) == 1 and idxs[0] == exp_idx and hits[0]["name"] == nm
                      and hits[0]["type"] == 0x07 and hits[0]["size"] == fsz and sha(hits[0]["raw"]) == fsha
                      and len(pe) == plen and sha(pe) == psha and peoff == 0xE58)
                check(f"{tag} {nm} PRESENT idx{exp_idx} FFS{fsz} PE{plen} sha pinned type0x07 peoff0xe58", ok,
                      f"idx={idxs} ffs={hits[0]['size'] if hits else '-'} pe={len(pe)}")
                pes[(tag, g)] = pe
                apidx = s["gl"].index(g) if g in s["gl"] else -1
                exp_ap = 53 if g == EMU_GUID else 54
                check(f"{tag} {nm} APRIORI idx{exp_ap}", apidx == exp_ap, f"apidx={apidx}")
            else:
                check(f"{tag} {nm} ABSENT guid+name+APRIORI", not hits and nm not in s["namemap"].values() and g not in s["gl"],
                      f"guidhits={len(hits)}")
    # FD16 vs FD17 byte-identical pair (FFS + PE)
    for g, (nm, fsz, fsha, plen, psha) in EXPECT.items():
        r16 = next(r for r in sides["fd16"]["rows"] if r["guid"] == g)
        r17 = next(r for r in sides["fd17"]["rows"] if r["guid"] == g)
        check(f"fd16==fd17 {nm} FFS+PE byte-identical", r16["raw"] == r17["raw"] and pes[("fd16", g)] == pes[("fd17", g)],
              f"ffs_sha={sha(r17['raw'])[:12]} pe_sha={sha(pes[('fd17', g)])[:12]} off16={r16['off']} off17={r17['off']}")
    # token census XhciDxe PE FD17 vs FD16 (identical bytes -> identical census)
    c17, c16 = census(pes[("fd17", DXE_GUID)]), census(pes[("fd16", DXE_GUID)])
    ce17 = census(pes[("fd17", EMU_GUID)])
    check("fd17 XhciDxe PE census dwc3=0 DWC3=0 usb_lo=19 USB=8 xhci_lo=21 Xhci=17 XHCI=1",
          (c17["dwc3"], c17["DWC3"], c17["usb_lo"], c17["USB"], c17["xhci_lo"], c17["Xhci"], c17["XHCI"]) == (0, 0, 19, 8, 21, 17, 1),
          str({k: c17[k] for k in ("dwc3", "DWC3", "usb_lo", "USB", "xhci_lo", "Xhci", "XHCI")}))
    check("fd16 XhciDxe PE census == fd17", c16 == c17, f"filt16={len(c16['filt'])} filt17={len(c17['filt'])}")
    check("fd17 XhciPciEmulation PE census dwc3=0 usb_lo=3 xhci_lo=10 (host-mode string there, not XhciDxe)",
          (ce17["dwc3"], ce17["DWC3"], ce17["usb_lo"], ce17["xhci_lo"]) == (0, 0, 3, 10)
          and any("configure USB in host mode" in x for x in ce17["filt"]) and not any("dwc3" in x.lower() for x in c17["filt"]),
          f"emu_filt={len(ce17['filt'])} dxe_filt={len(c17['filt'])}")
    print("DXE quoted<=15:", c17["filt"][:15])
    if AUDIT.exists():
        t = audit_path.read_text(errors="ignore")
        for tok in ("XHCI-PAIR-NAMED", EMU_GUID, DXE_GUID, "98352", "41266", "98304", "40960",
                    "af3d11165a86f247c5576d72c7a8da63590e58bee428c3ea17e31a4291dd6ccb",
                    "63cc92a03b6274ea7f0afa21b5eb7c16d7d252fa4cf15fff8c59b613c95b2b95",
                    "4a1902155ae0c667be307da679f19ff086ffb86b00c2b71bcbee7bf8599fd45c",
                    "2b6b7290b9ddadd6c8c7e62a4e238ec445e37d992d31ca3a6f8743aaf8918ba6",
                    "dwc3=0", "a71pkg-dwc3-host", "R20", "UNKNOWN=0"):
            check(f"audit token {tok[:44]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")
    if args.seed and seed is not None:
        seed.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("seed production audit untouched", DXE_GUID.encode() in AUDIT.read_bytes())
        check("seed tmp copy removed", not seed.exists())
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
