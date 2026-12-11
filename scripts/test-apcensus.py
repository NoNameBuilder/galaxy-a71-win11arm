#!/usr/bin/env python3
"""APCENSUS harness (stdlib only, host-only).

Parses out/SILICIUM_UEFI-windows11.fd (FD11): outer FV + GUIDED LZMA
inner FVMAIN, FFS walk, APRIORI order AP1-AP8, per-module PE32:
file GUID/idx/DEPEX tokens, protocol GUID bytes (.data), entry-print
string tokens, and non-boilerplate assert census for AP1/AP3/AP4/AP5/
AP7/AP8 (AP2 EnvDxe / AP6 ArmCpuDxe internals cited from ENVDXE/CPUDXE
audits, entry tokens only here).

Assert classification (audit APCENSUS-AUDIT.md): assert-like = ASCII
>=4, no '%', cmp op present. Excluded: junk fragments, DebugLib macro
expansions (ASSERT_EFI_ERROR / ASSERT(FALSE)), ASSERTSCAN BaseLib
boilerplate classes (overflow 0xFFFF...ULL, SafeString/PcdMaximum,
MemLibGuid align, string align, DestMax/CopyLen, lib-ctor NULL set,
LockLib, IoLib align, BaseLib StrSize, LinkedList literals).
Remainder = non-boilerplate, asserted exact per module.

Seed: --seed (or APCENSUS_SEED=1) flips one byte of the PcdDxe entry
print `PcdDxe - SkuId 0x%lx is to be set.` inside the PcdDxe FFS in a
tmp/phase-apcensus/seed.fd copy (recompressed, sizes patched).
Checks on seeded copy must FAIL exit 1.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import lzma
import os
import re
import struct
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")

FD11_SIZE = 3145728
FD11_SHAS = {"b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82",
             "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1"}
INNER_N = 97
INNER_FVLEN = 9232384

# name -> (AP, file GUID, FFS idx, PE32 size, DEPEX parsed)
PCD_PROTO = "13A3F0F6-264A-3EF0-F2E0-DEC512342F34"
CPU_PROTO = "26BACCB1-6F42-11D4-BCE7-0080C73C8881"
RSC_PROTO = "86212936-0E76-41C8-A03A-2AF2FC1C39E2"
MODULES = {
    "PcdDxe": (1, "80CF7257-87AB-47F9-A3FE-D50B76D89541", 2, 91136,
               [("PUSH", PCD_PROTO), ("END", None)]),
    "EnvDxe": (2, "90A49AFD-422F-08AE-9611-E788D3804845", 24, 65536,
               [("TRUE", None), ("END", None)]),
    "ReportStatusCodeRouterRuntimeDxe": (3, "D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C", 10, 61440,
               [("PUSH", PCD_PROTO), ("END", None)]),
    "StatusCodeHandlerRuntimeDxe": (4, "6C2004EF-4E0E-4BE4-B14C-340EB4AA5891", 11, 74752,
               [("PUSH", RSC_PROTO), ("PUSH", PCD_PROTO), ("AND", None), ("END", None)]),
    "RuntimeDxe": (5, "B601F8C4-43B7-4784-95B1-F4226CB40CEE", 4, 75776,
               [("PUSH", PCD_PROTO), ("END", None)]),
    "ArmCpuDxe": (6, "B8D9777E-D72A-451F-9BDB-BAFB52A68415", 3, 97280,
               [("PUSH", PCD_PROTO), ("END", None)]),
    "ArmGicDxe": (7, "DE371F7C-DEC4-4D21-ADF1-593ABCC15882", 25, 96768,
               [("PUSH", CPU_PROTO), ("PUSH", PCD_PROTO), ("AND", None), ("END", None)]),
    "MetronomeDxe": (8, "4C6E0267-C77D-410D-8100-1495911A989D", 17, 72704,
               [("PUSH", PCD_PROTO), ("END", None)]),
}
AP1_8 = ["PcdDxe", "EnvDxe", "ReportStatusCodeRouterRuntimeDxe",
         "StatusCodeHandlerRuntimeDxe", "RuntimeDxe", "ArmCpuDxe",
         "ArmGicDxe", "MetronomeDxe"]

# protocol GUID .data bytes present in each PE (bytes_le)
PROTO_TOKENS = {
    "PcdDxe": ["11B34006-D85B-4D0A-A290-D5A571310EF7", PCD_PROTO],
    "EnvDxe": ["90A49AFD-422F-08AE-9611-E788D3804845"],
    "ReportStatusCodeRouterRuntimeDxe": [RSC_PROTO, "D2B2B828-0826-48A7-B3DF-983C006024F0"],
    "StatusCodeHandlerRuntimeDxe": [RSC_PROTO],
    "RuntimeDxe": ["B7DFB4E1-052F-449F-87BE-9818FC91B733"],
    "ArmCpuDxe": [CPU_PROTO],
    "ArmGicDxe": ["2890B3EA-053D-1643-AD0C-D64808DA3FF1", CPU_PROTO],
    "MetronomeDxe": ["26BACCB2-6F42-11D4-BCE7-0080C73C8881"],
}

# entry / module DEBUG literal tokens present in PE (exact substrings)
ENTRY_TOKENS = {
    "PcdDxe": ["PcdDxe - SkuId 0x%lx is to be set.",
               "PcdDxe - SkuId is same to current system Sku.",
               "PcdDxe - The SKU Id could be changed only once.",
               "PcdDxe - SkuId is found in SkuId table.",
               "PcdDxe - Set current SKU Id to 0x%lx.",
               "PcdDxe - The SKU Id was set to 0x%lx already, it could not be set to 0x%lx any more.",
               "PcdDxe - Invalid input SkuId, the default SKU Id will be still used.",
               "%a: Failed to find PCD with GUID: %g and token number: %d"],
    "EnvDxe": ["EnvDxe: ERROR, unable to allocate memory for runtime debug table",
               "Error: Unable to init runtime debug table",
               "Error: Unable to convert memory to runtime",
               "Error: Failed DEP registration",
               "Error: Unable to install RamPartition protocol",
               "Error: Unable to register 32-bit mode switch protocol",
               "32-bit mode switch protocol installation failed, Status =  (0x%x)",
               "Error: Unable to install QcomEnv protocol",
               "InfoBlkPtr != ((void *) 0)"],
    "ReportStatusCodeRouterRuntimeDxe": ["ReportStatusCodeRouterRuntimeDxe.pdb"],
    "StatusCodeHandlerRuntimeDxe": ["PROGRESS CODE: V%08x I%x",
                                    "Undefined: C%08x:V%08x I%x",
                                    "DXE_ASSERT!: %a (%d): %a"],
    "RuntimeDxe": [],
    "ArmCpuDxe": ["Failed to install Memory Attribute Protocol!"],
    "ArmGicDxe": ["%a: Failed to map GICv5 configuration frame: %r",
                  "%a: Failed to map GICv3 distributor MMIO interface: %r",
                  "%a: Failed to map GICv2 distributor MMIO interface: %r",
                  "%a: Failed to map GICv2 CPU MMIO interface: %r",
                  "%a: Failed to map GICv3 redistributor MMIO interface at 0x%lx: %r",
                  "%a: Cpu->RegisterInterruptHandler() - %r",
                  "&gHardwareInterruptProtocolGuid already installed in database"],
    "MetronomeDxe": [],
}

# non-boilerplate census: module -> (assertlike, junk, macro, boiler, keep_count)
CENSUS = {"PcdDxe": (62, 6, 2, 35, 19),
          "ReportStatusCodeRouterRuntimeDxe": (2, 2, 0, 0, 0),
          "StatusCodeHandlerRuntimeDxe": (20, 5, 1, 13, 1),
          "RuntimeDxe": (19, 5, 2, 12, 0),
          "ArmGicDxe": (29, 4, 3, 14, 8),
          "MetronomeDxe": (16, 4, 1, 11, 0)}
KEEP_EXACT = {
    "StatusCodeHandlerRuntimeDxe": ["CharCount > 0"],
    "ArmGicDxe": ["!((InterruptType == (1 << 29)) && (InterruptId >= 128))",
                  "(ArmGicV3GetControlSystemRegisterEnable () & (1 << 0)) != 0",
                  "IntId < 128", "IntId < mGicNumInterrupts", "InterruptId < 128",
                  "InterruptType == (3 << 29) || InterruptType == (1 << 29)",
                  "TriggerType == EFI_HARDWARE_INTERRUPT2_TRIGGER_EDGE_RISING || TriggerType == EFI_HARDWARE_INTERRUPT2_TRIGGER_LEVEL_HIGH",
                  "Type == (1 << 29) || Type == (3 << 29)"],
}
JUNK = {"<null guid>", "<null string>", "<null time>", "@9c<", "@9 <",
        "`.text.Ar<", "}<,h", "wn>Jj", "T.<C"}
LIBCTOR = {"gBS != ((void *) 0)", "gST != ((void *) 0)", "gRT != ((void *) 0)",
           "gImageHandle != ((void *) 0)", "mHobList != ((void *) 0)",
           "HobStart != ((void *) 0)", "Buffer != ((void *) 0)",
           "String != ((void *) 0)", "(String != ((void *) 0))",
           "(Format != ((void *) 0))", "Format != ((void *) 0)",
           "(Buffer != ((void *) 0))", "TimerFreq != 0",
           "ImageHandle != ((void *) 0)", "(Source != ((void *) 0))"}
LINKEDLIST = {"List != ((void *) 0)", "List->BackLink != ((void *) 0)",
              "List->ForwardLink != ((void *) 0)", "ListHead != ((void *) 0)"}
OP = {0: "BEFORE", 1: "AFTER", 2: "PUSH", 3: "AND", 4: "OR", 5: "NOT",
      6: "TRUE", 7: "FALSE", 8: "END", 9: "SOR"}
RE_ASCII = re.compile(rb"[ -~]{4,}")
RE_CMP = re.compile(r"(==|!=|>=|<=|>|<)")

fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def a8(x):
    return (x + 7) & ~7


def fv_header_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)


def parse_depex(d):
    out, k = [], 0
    while k < len(d):
        op = d[k]
        name = OP.get(op, f"?{op:#x}")
        if op in (0, 1, 2):
            if k + 17 > len(d):
                out.append((name, "TRUNC")); break
            out.append((name, str(uuid.UUID(bytes_le=d[k + 1:k + 17])).upper())); k += 17
        else:
            out.append((name, None)); k += 1
            if op == 8:
                break
    return out


def walk_ffs(blob, base):
    fvlen, start = fv_header_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, secs = "", []
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            payload = blob[q + 4:q + ss]; secs.append((st, payload))
            if st == 0x15:
                name = payload.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"idx": len(rows), "off": p,
                     "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 0x12], "size": size, "name": name, "secs": secs})
        p = a8(p + size)
    return rows, fvlen, start


def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found in FD")
        start = i + 1; sec = i + 24
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        comp = fd[sec + doff:sec + size]
        out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        return out, {"fvimage_off": i, "guided_sec_off": sec, "guided_size": size,
                     "doff": doff, "comp_start": sec + doff, "comp_end": sec + size}


def resolve(p):
    p = Path(p)
    return p if p.is_absolute() else (Path.cwd() / p if (Path.cwd() / p).exists() or not (ROOT / p).exists() else ROOT / p)


def is_macro(s):
    return s == "((BOOLEAN)(0==1))" or (">= 0x8000000000000000ULL" in s and "RETURN_STATUS" in s)


def is_boiler(s):
    if s in LIBCTOR or s in LINKEDLIST:
        return True
    if "0xFFFFFFFFFFFFFFFFULL" in s or "_gPcd_FixedAtBuild_PcdMaximum" in s:
        return True
    if "sizeof (*GuidPtr)" in s or "sizeof (Guid->Data1)" in s:
        return True
    if "DestMax" in s or "CopyLen" in s:
        return True
    if re.search(r"\(UINTN\)\s*(String|Source|Destination) & 0x00000001", s):
        return True
    if "Lock->Lock ==" in s or re.search(r"\(Address & [37]\) == 0", s):
        return True
    if re.search(r"StrSize \((First|Second)String\) != 0", s):
        return True
    return False


def census(pe):
    ss = [m.group().decode() for m in RE_ASCII.finditer(pe)]
    al = sorted(set(s for s in ss if "%" not in s and RE_CMP.search(s)))
    junk = [s for s in al if s in JUNK]
    macro = [s for s in al if s not in JUNK and is_macro(s)]
    boiler = [s for s in al if s not in JUNK and not is_macro(s) and is_boiler(s)]
    keep = [s for s in al if s not in JUNK and not is_macro(s) and not is_boiler(s)]
    return (len(al), len(junk), len(macro), len(boiler), len(keep)), keep


def apply_seed(args):
    src = resolve(args.fd)
    if not src.is_file():
        block(f"seed source FD missing: {src}"); return None
    seed_path = Path(args.seed_fd)
    if not seed_path.is_absolute():
        seed_path = ROOT / seed_path
    allowed = (ROOT / "tmp/phase-apcensus").resolve()
    if allowed not in seed_path.resolve().parents and seed_path.resolve() != allowed:
        block(f"seed path must be under tmp/phase-apcensus/: {seed_path}"); return None
    fd = bytearray(src.read_bytes())
    try:
        blob, info = decompress_inner(bytes(fd))
    except (ValueError, lzma.LZMAError) as e:
        block(f"seed decompress failed: {e}"); return None
    target = b"PcdDxe - SkuId 0x%lx is to be set."
    hit = blob.find(target)
    if hit < 0:
        block("seed target entry-print not found in inner blob"); return None
    blob = bytearray(blob)
    blob[hit] ^= 0xFF  # flip first byte of entry-print literal in tmp copy only
    new_comp = lzma.compress(bytes(blob), format=lzma.FORMAT_ALONE, preset=6)
    cs, ce = info["comp_start"], info["comp_end"]; old_len = ce - cs
    if len(new_comp) <= old_len:
        fd[cs:cs + len(new_comp)] = new_comp
        fd[cs + len(new_comp):ce] = b"\x00" * (old_len - len(new_comp)); delta = 0
    else:
        fd[cs:ce] = new_comp; delta = len(new_comp) - old_len
    new_guided = info["doff"] + len(new_comp); sec = info["guided_sec_off"]
    fd[sec:sec + 3] = new_guided.to_bytes(3, "little")
    ffs = info["fvimage_off"]
    fd[ffs + 0x14:ffs + 0x17] = (24 + new_guided).to_bytes(3, "little")
    if delta:
        ofvlen, = struct.unpack_from("<Q", fd, 0x20)
        struct.pack_into("<Q", fd, 0x20, ofvlen + delta)
    seed_path.parent.mkdir(parents=True, exist_ok=True)
    seed_path.write_bytes(bytes(fd))
    print(f"SEED applied: flipped first byte of PcdDxe entry-print at blob offset 0x{hit:x} "
          f"in tmp copy {seed_path}; recompressed {old_len}->{len(new_comp)} B, sizes patched")
    return seed_path


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows11.fd"))
    ap.add_argument("--seed", action="store_true", help="flip PcdDxe entry-print byte in tmp FD copy, must FAIL exit 1")
    ap.add_argument("--seed-fd", default=str(ROOT / "tmp/phase-apcensus/seed.fd"))
    args = ap.parse_args()
    if os.environ.get("APCENSUS_SEED") == "1":
        args.seed = True
    if args.seed:
        seeded = apply_seed(args)
        if seeded is None:
            print("RESULT: BLOCKED (seed copy failed)"); return 2
        args.fd = str(seeded)

    print(f"FD11: {args.fd}")
    path = resolve(args.fd)
    if not path.is_file():
        block(f"FD missing: {path}")
        print("RESULT: BLOCKED (FD11 missing)"); return 2
    fd = path.read_bytes()
    sha = hashlib.sha256(fd).hexdigest()
    check("FD11 size == 3145728", len(fd) == FD11_SIZE, f"got {len(fd)}")
    check("FD11 sha256 in {current, DXEPOST-era}", sha in FD11_SHAS, sha[:16])
    try:
        blob, info = decompress_inner(fd)
    except (ValueError, lzma.LZMAError, struct.error) as e:
        block(f"LZMA/FV extract failed: {e}")
        if fails:
            print(f"RESULT: FAIL ({len(fails)} failed)"); return 1
        print("RESULT: BLOCKED (FD11 parse failed)"); return 2
    base = 8 if blob[8 + 0x28:8 + 0x2C] == b"_FVH" else next(
        (c for c in range(min(0x100, len(blob) - 0x28)) if blob[c + 0x28:c + 0x2C] == b"_FVH"), 8)
    check("inner FV _FVH signature intact", blob[base + 0x28:base + 0x2C] == b"_FVH")
    try:
        rows, fvlen, start = walk_ffs(blob, base)
    except (struct.error, IndexError) as e:
        block(f"FV header parse failed: {e}"); print("RESULT: BLOCKED"); return 2
    check("inner FFS count == 97", len(rows) == INNER_N, f"got {len(rows)}")
    check("inner FvLength == 9232384", fvlen == INNER_FVLEN, f"got {fvlen}")

    by_name = {r["name"]: r for r in rows}
    by_guid = {r["guid"]: r["name"] for r in rows}
    ap_names = []
    if rows:
        raw = [d for s, d in rows[0]["secs"] if s == 0x19]
        if raw:
            pay = raw[0]
            ap_names = [by_guid.get(str(uuid.UUID(bytes_le=pay[k * 16:k * 16 + 16])).upper(), "?")
                        for k in range(len(pay) // 16)]
    check("APRIORI[1:9] == AP1-AP8 order", len(ap_names) >= 9 and ap_names[1:9] == AP1_8,
          f"got {ap_names[:9]}")

    def depex(name):
        r = by_name.get(name)
        if r is None:
            return None
        d = [pay for s, pay in r["secs"] if s == 0x13]
        return parse_depex(d[0]) if d else None

    for name in AP1_8:
        apn, guid, idx, pe_sz, want_depex = MODULES[name]
        r = by_name.get(name)
        check(f"AP{apn} {name}: present guid/idx/type", r is not None and r["guid"] == guid
              and r["idx"] == idx and r["type"] == 0x07,
              f"got {r['guid'] if r else None} idx={r['idx'] if r else None}")
        check(f"AP{apn} {name}: DEPEX", depex(name) == want_depex, f"{depex(name)}")
        if r is None:
            continue
        pe = [d for s, d in r["secs"] if s == 0x10]
        data = pe[0] if pe else b""
        check(f"AP{apn} {name}: PE32 size == {pe_sz}", len(data) == pe_sz, f"got {len(data)}")
        for g in PROTO_TOKENS[name]:
            check(f"AP{apn} {name}: proto/file GUID bytes {g} in PE",
                  uuid.UUID(g).bytes_le in data)
        for tok in ENTRY_TOKENS[name]:
            check(f"AP{apn} {name}: entry/module token present: {tok[:48]!r}",
                  tok.encode() in data)
        if name == "ReportStatusCodeRouterRuntimeDxe":
            check("AP3: no ASSERT fmt string in PE (binary-verified)",
                  b"ASSERT [%a] %a(%d): %a" not in data)
            check("AP3: no assert-like valid strings (census 2 junk only)", census(data)[0] == (2, 2, 0, 0, 0),
                  f"{census(data)[0]}")
        if name in CENSUS:
            got, keep = census(data)
            check(f"AP{apn} {name}: census (assertlike,junk,macro,boiler,keep) == {CENSUS[name]}",
                  got == CENSUS[name], f"got {got}")
            if name in KEEP_EXACT:
                check(f"AP{apn} {name}: non-boilerplate exact set", sorted(keep) == sorted(KEEP_EXACT[name]),
                      f"got {sorted(keep)}")
        else:
            print(f"SKIP census AP{apn} {name}: internals cited (ENVDXE/CPUDXE), entry tokens only")

    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails[:8])}{'...' if len(fails) > 8 else ''})")
        return 1
    if blocked:
        print("RESULT: BLOCKED"); return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
