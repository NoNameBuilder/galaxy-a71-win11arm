#!/usr/bin/env python3
"""APRIORI1 harness (stdlib only, read-only on out/, nice -n 10, <=45s).

Live re-parse (FD2BIN1 extraction/module-map method) of embedded FDs in
orig / FD2 / FD17 imgs: pinned img/FD/inner shas, APRIORI file
FC510EE7-FFDC-11D4-BD41-0080C73C8881 size/RAW/FFS shas + GUID counts
71/71/73, GUID->UI-name mapping (0 unmapped), set diffs (orig=FD2,
FD17-only Xhci pair, common=71, moved-count=0), DisplayDxe idx 61/61/63,
DxeCore idx0, early first-10 identical, audit tokens.
--seed: flip B7F50E91 token in tmp copy of APRIORI1-AUDIT.md -> FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, struct, sys, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-apriori1"
AUDIT = ROOT / "APRIORI1-AUDIT.md"
APRIORI_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
DISPLAYDXE_GUID = "4138022F-06C7-4F79-9C94-7E33B511A4E7"
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
XHCI_EMU_GUID = "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"
XHCI_GUID = "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
# tag, img, img_size, img_sha, fd_sha, inner_len, inner_sha, modules, ap_ffs_size, ap_raw_len, ap_count, ap_raw_sha, ap_ffs_sha
SIDES = [
 ("orig", "out/Mu-hakios-orig.img", 1488896,
  "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188",
  "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721",
  6664200, "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6", 92,
  1164, 1136, 71,
  "73d25a1a95f2e775702b59494e2426185bbddb40a23e55f19ce0fb6bea381688",
  "405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28"),
 ("fd2", "out/Mu-a71-boot-bisect.img", 1517568,
  "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
  "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f",
  8896520, "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c", 94,
  1164, 1136, 71,
  "73d25a1a95f2e775702b59494e2426185bbddb40a23e55f19ce0fb6bea381688",
  "405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28"),
 ("fd17", "out/Mu-hakios-fd17.img", 1564672,
  "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56",
  "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c",
  9232392, "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc", 97,
  1196, 1168, 73,
  "0d6c56a5e8715d77bb9d0d1b010212bb969b42afa7a2fbb9be4d81482fde69f0",
  "5774e2d884179800e0d804ae41b32a7f3fd0801eeb4240025765156021c14157"),
]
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

def walk(blob, base):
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

def parse_side(spec):
    tag, rel, isz, isha, fsha, ilen, isha2, nmod, apsz, rawlen, apn, rawsha, ffssha = spec
    p = ROOT / rel
    if not p.exists(): block(tag + " img", f"missing {p}"); return None
    img = p.read_bytes(); before = sha(img)
    check(f"{tag} img size+sha pinned", len(img) == isz and before == isha, f"{len(img)} {before[:12]}")
    plain, fd, dec = embedded(img)
    check(f"{tag} shim sha + gzip EOF unused388050", sha(plain[:464]) == SHIM_SHA and dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fsha, sha(fd)[:12])
    inn = inner_of(fd)
    check(f"{tag} inner len+sha pinned modules={nmod}", len(inn) == ilen and sha(inn) == isha2, f"{len(inn)} {sha(inn)[:12]}")
    rows = walk(inn, 8)
    check(f"{tag} inner FFS count={nmod}", len(rows) == nmod, str(len(rows)))
    ap = [r for r in rows if r["guid"] == APRIORI_GUID]
    check(f"{tag} APRIORI x1 type0x02 idx0 off128 size={apsz}", len(ap) == 1 and ap[0]["type"] == 0x02 and rows[0]["guid"] == APRIORI_GUID and ap[0]["off"] == 128 and ap[0]["size"] == apsz,
          str([(r["size"], r["off"]) for r in ap]))
    raw = b""; gl = []
    if ap:
        check(f"{tag} APRIORI single RAW sec 0x19 len={rawlen}", len(ap[0]["secs"]) == 1 and ap[0]["secs"][0][0] == 0x19 and len(ap[0]["secs"][0][1]) == rawlen,
              str([(hex(s), len(pl)) for s, pl in ap[0]["secs"]]))
        raw = ap[0]["secs"][0][1]
        gl = [str(uuid.UUID(bytes_le=raw[i:i+16])).upper() for i in range(0, len(raw) - 15, 16)]
    check(f"{tag} APRIORI GUID count={apn} raw+ffs sha pinned", len(gl) == apn and sha(raw) == rawsha and ap and sha(ap[0]["raw"]) == ffssha,
          f"n={len(gl)} raw={sha(raw)[:12]} ffs={sha(ap[0]['raw'])[:12] if ap else '-'}")
    check(f"{tag} APRIORI no dup GUIDs", len(gl) == len(set(gl)), f"dup={len(gl)-len(set(gl))}")
    namemap = {r["guid"]: r["name"] for r in rows}
    unmapped = [g for g in gl if not namemap.get(g)]
    check(f"{tag} GUID->name mapped all unmapped=0", not unmapped, f"unmapped={unmapped}")
    check(f"{tag} img read-only hash stable", sha(p.read_bytes()) == before)
    return dict(tag=tag, rows=rows, gl=gl, namemap=namemap, raw=raw)

def moved_count(a_gl, b_gl):
    sa, sb = set(a_gl), set(b_gl)
    ca = [g for g in a_gl if g in sb]; cb = [g for g in b_gl if g in sa]
    return sum(1 for i, g in enumerate(ca) if cb.index(g) != i), ca == cb, len(ca)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    audit_path = AUDIT
    if args.seed:
        if not AUDIT.exists(): block("audit missing for seed"); print("RESULT BLOCKED"); return 2
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-AUDIT.md"
        seed.write_bytes(AUDIT.read_bytes().replace(XHCI_GUID.encode(), b"C" + XHCI_GUID.encode()[1:]))
        audit_path = seed; print(f"SEED flipped XhciDxe GUID token in {seed}")
    sides = {}
    for spec in SIDES:
        s = parse_side(spec)
        if s: sides[spec[0]] = s
    if blocked: print("RESULT BLOCKED"); return 2
    o, f2, f17 = sides["orig"]["gl"], sides["fd2"]["gl"], sides["fd17"]["gl"]
    so, sf2, sf17 = set(o), set(f2), set(f17)
    check("orig==FD2 APRIORI list byte-identical raw", sides["orig"]["raw"] == sides["fd2"]["raw"] and o == f2)
    check("diff sets only_orig=0 only_fd2=0 only_fd17=2 common_all=71",
          so - sf2 - sf17 == set() and sf2 - so - sf17 == set() and sf17 - so - sf2 == {XHCI_EMU_GUID, XHCI_GUID} and len(so & sf2 & sf17) == 71,
          f"only_fd17={sorted(sf17-so-sf2)} common={len(so&sf2&sf17)}")
    check("fd17-only names = XhciPciEmulation,XhciDxe",
          {sides["fd17"]["namemap"][g] for g in (sf17 - so)} == {"XhciPciEmulation", "XhciDxe"})
    for a, b, la, lb in [("orig","fd2",o,f2), ("orig","fd17",o,f17), ("fd2","fd17",f2,f17)]:
        mc, same, n = moved_count(la, lb)
        check(f"order {a}->{b} common={n} moved-count={mc} common-seq-identical", mc == 0 and same, f"moved={mc} same={same}")
    check("FD17 insert idx53-54 Xhci pair after UsbfnDwc3Dxe before UsbBusDxe",
          f17[52] == "94F8A6A7-DC34-4101-88C1-99179CCEAE83" and f17[53] == XHCI_EMU_GUID and f17[54] == XHCI_GUID and f17[55] == "240612B7-A063-11D4-9A3A-0090273FC14D",
          f"{f17[52][:8]} {f17[53][:8]} {f17[54][:8]} {f17[55][:8]}")
    check("DisplayDxe idx orig61 fd2-61 fd17-63 (abs shift +2, rel none)",
          o.index(DISPLAYDXE_GUID) == 61 and f2.index(DISPLAYDXE_GUID) == 61 and f17.index(DISPLAYDXE_GUID) == 63)
    check("DxeCore idx0 all sides + first10 identical all sides",
          o[0] == f2[0] == f17[0] == DXECORE_GUID and o[:10] == f2[:10] == f17[:10],
          ",".join(sides["orig"]["namemap"][g] for g in o[:10]))
    check("early names first10 = DxeCore,PcdDxe,EnvDxe,ReportStatusCodeRouter,StatusCodeHandler,Runtime,ArmCpu,ArmGic,Metronome,ArmTimer",
          [sides["orig"]["namemap"][g] for g in o[:10]] == ["DxeCore","PcdDxe","EnvDxe","ReportStatusCodeRouterRuntimeDxe","StatusCodeHandlerRuntimeDxe","RuntimeDxe","ArmCpuDxe","ArmGicDxe","MetronomeDxe","ArmTimerDxe"])
    # module-set context (FD17 side mapping)
    om = {r["guid"]: r["name"] for r in sides["orig"]["rows"]}
    fm = {r["guid"]: r["name"] for r in sides["fd2"]["rows"]}
    hm = {r["guid"]: r["name"] for r in sides["fd17"]["rows"]}
    check("module sets orig92 fd2-94 fd17-97; fd17-only-vs-fd2 = UiApp+Xhci pair",
          len(om) == 92 and len(fm) == 94 and len(hm) == 97 and {hm[g] for g in set(hm)-set(fm)} == {"UiApp","XhciDxe","XhciPciEmulation"},
          f"only_fd17_vs_fd2={sorted(hm[g] for g in set(hm)-set(fm))}")
    check("UiApp GUID not in any APRIORI list (APPLICATION on-demand)",
          "462CAA21-7614-4503-836E-8AB6F4662331" not in so | sf2 | sf17)
    if AUDIT.exists():
        t = audit_path.read_text(errors="ignore")
        for tok in ("APRIORI-DELTA-NAMED", APRIORI_GUID, XHCI_GUID, XHCI_EMU_GUID, DISPLAYDXE_GUID,
                    "71/71/73", "1164", "1196", "73d25a1a95f2e775702b59494e2426185bbddb40a23e55f19ce0fb6bea381688",
                    "0d6c56a5e8715d77bb9d0d1b010212bb969b42afa7a2fbb9be4d81482fde69f0",
                    "moved-count=0", "unmapped=0", "a71pkg-dwc3-host", "UNKNOWN=0"):
            check(f"audit token {tok[:44]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")
    if args.seed:
        seed.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("seed production audit untouched", XHCI_GUID.encode() in AUDIT.read_bytes())
        check("seed tmp copy removed", not seed.exists())
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
