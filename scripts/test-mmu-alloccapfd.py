#!/usr/bin/env python3
"""MMU lane 9 harness: DXE_ALLOC_MAX_ADDRESS clamp evidence in current FD.

Host only, stdlib + llvm-objdump. No device/flash/build/QEMU.

Target ONLY out/SILICIUM_UEFI-windows10.fd (3145728 B,
sha256 284cf6951f3d748aceb10f73048ce58008dd4039d0481feeb1824bde32a66745).
SHA is asserted first; on mismatch the actual SHA is printed and all
remaining layers still run (verdict then FAIL on the SHA check alone).

Layers (like scripts/test-boot291.py FV layer, never conflated):
  FD layer: size + sha256 of file as-saved.
  FV layer: lzma FORMAT_ALONE decompress of the GUIDED section
    (EE4E5898-3914-4259-9D6E-DC7BD79403CF) under FV_IMAGE GUID
    9E21FD93-9C72-4C15-8C4B-E77F1DB2D792, inner FFS walk.
  DxeCore layer: exactly one FFS row, filetype 0x05 (DXE_CORE),
    GUID D6A2CB7F-6A18-4E2F-B43B-9920A733700A, UI name "DxeCore".
    Its PE32 section (after unwrapping a compression/GUID-defined
    section if present) must be an AArch64 PE.
  Clamp layer: llvm-objdump disassembly of the extracted PE32
    (scratch only). Source patch patches/mde-dxe-alloccap.patch:
      if (MaxAddress > 0xFFFFFFFFULL) MaxAddress = 0xFFFFFFFFULL;
    at the top of FindFreePages (Page.c). AArch64 min idiom expected:
      mov wR, #-0x1              ; zero-extended 0x00000000FFFFFFFF
      cmp xArg, xR
      csel xD, xArg, xR, lo      ; xD = min(xArg, 0xFFFFFFFF)
    within a few insns of each other. The movn x-form (#-0x1 as
    64-bit, = 0xFFFFFFFFFFFFFFFF) does NOT count. No match means
    NOT-EVIDENCED-FV for the clamp (module presence still reported).

Baseline: PASS rc0, <=5s. --seed N: N flipped-byte scratch copies,
each must FAIL (SHA assert), overall rc1. Scratch only
tmp/phase-mmu-allocapfd/; removed and verified absent on exit.
"""
import argparse
import hashlib
import lzma
import random
import re
import shutil
import struct
import subprocess
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FD_PATH = ROOT / "out/SILICIUM_UEFI-windows10.fd"
SCRATCH = ROOT / "tmp/phase-mmu-allocapfd"
FD_SHA = "284cf6951f3d748aceb10f73048ce58008dd4039d0481feeb1824bde32a66745"
FD_SIZE = 3145728
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
FFS_DXE_CORE = 0x05
SEC_COMPRESSION, SEC_GUID_DEFINED, SEC_PE32, SEC_UI = 0x01, 0x02, 0x10, 0x15
EXPECTED_FFS = 98
fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""), flush=True)
    if not ok:
        fails.append(label)
    return ok


def a8(x):
    return (x + 7) & ~7


def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)


def walk_ffs(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name = ""
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            if st == SEC_UI:
                name = blob[q + 4:q + ss].decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 18], "size": size, "name": name})
        p = a8(p + size)
    return rows, fvlen


def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found")
        start = i + 1
        sec = i + 24
        if sec + 24 > len(fd):
            raise ValueError("GUIDED section header out of range")
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        comp = fd[sec + doff:sec + size]
        out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        return out, {"fvimage_off": i, "guided_size": size, "comp_len": len(comp),
                     "lzma_usize": struct.unpack_from("<Q", comp, 5)[0]}


def extract_pe32(blob, row, depth=0):
    """PE32 payload of an FFS row; unwraps compression/GUID-defined layers."""
    if depth > 4:
        raise ValueError("section unwrap depth >4")
    q, end = row["off"] + 24, row["off"] + row["size"]
    while q + 4 <= end:
        ss = int.from_bytes(blob[q:q + 3], "little")
        st = blob[q + 3]
        if ss < 4 or q + ss > end:
            break
        payload = blob[q + 4:q + ss]
        if st == SEC_PE32:
            return payload, ["pe32-direct"]
        if st == SEC_COMPRESSION:
            inner = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(payload[5:])
            sub = {"off": -24, "size": len(inner) + 24}  # reuse walker on synthetic blob
            fake = b"\x00" * 24 + inner
            pe, how = extract_pe32(fake, sub, depth + 1)
            return pe, ["compression"] + how
        if st == SEC_GUID_DEFINED and payload[:16] == LZMA_GUID.bytes_le:
            doff, = struct.unpack_from("<H", payload, 16)
            inner = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(payload[doff - 4:])
            sub = {"off": -24, "size": len(inner) + 24}
            pe, how = extract_pe32(b"\x00" * 24 + inner, sub, depth + 1)
            return pe, ["guid-defined-lzma"] + how
        q = (q + ss + 3) & ~3
    raise ValueError("no PE32 section in DxeCore FFS")


INSN_RE = re.compile(r"^\s+([0-9a-f]+):\s+([0-9a-f]{8})\s+(.*\S)\s*$")
MOV_W_NEG1 = re.compile(r"^mov\s+(w\d+), #-0x1\b")
CMP_RE = re.compile(r"^cmp\s+(x\d+), (x\d+)$")
CSEL_RE = re.compile(r"^csel\s+(x\d+), (x\d+), (x\d+), lo$")
PROLOGUE_RE = re.compile(r"^stp\s+x19, x20, \[sp, #-0x[0-9a-f]+\]!")


def find_clamp(dis_text):
    """First mov wR,#-1 / cmp xA,xR / csel xD,xA,xR,lo triple, windows <=3 insns."""
    ins = []
    for line in dis_text.splitlines():
        m = INSN_RE.match(line)
        if m:
            ins.append((int(m.group(1), 16), m.group(2), m.group(3).strip()))
    for i, (addr, enc, txt) in enumerate(ins):
        m = MOV_W_NEG1.match(txt)
        if not m:
            continue
        r = "x" + m.group(1)[1:]
        for j in range(i + 1, min(i + 4, len(ins))):
            c = CMP_RE.match(ins[j][2])
            if not (c and c.group(2) == r):
                continue
            arg = c.group(1)
            for k in range(j + 1, min(j + 4, len(ins))):
                s = CSEL_RE.match(ins[k][2])
                if s and s.group(2) == arg and s.group(3) == r:
                    func = None
                    for b in range(i, max(-1, i - 40), -1):
                        if PROLOGUE_RE.match(ins[b][2]):
                            func = ins[b][0]
                            break
                    return {"mov_addr": addr, "mov_enc": enc, "mov": txt,
                            "cmp_addr": ins[j][0], "cmp_enc": ins[j][1], "cmp": ins[j][2],
                            "csel_addr": ins[k][0], "csel_enc": ins[k][1], "csel": ins[k][2],
                            "limit_reg": r, "arg_reg": arg, "dst_reg": s.group(1),
                            "func_addr": func, "insn_count": len(ins)}
    return None


def verify(fd, tag):
    t0 = time.time()
    before = len(fails)
    sha = hashlib.sha256(fd).hexdigest()
    print(f"[{tag}] size={len(fd)} sha256={sha}")
    check(f"{tag} size == {FD_SIZE}", len(fd) == FD_SIZE, f"got {len(fd)}")
    check(f"{tag} sha256 == pinned 284cf695...", sha == FD_SHA, f"actual {sha}")
    check(f"{tag} outer _FVH at 0x28", fd[0x28:0x2C] == b"_FVH", f"got {fd[0x28:0x2C]!r}")
    try:
        blob, info = decompress_inner(fd)
    except (ValueError, lzma.LZMAError, struct.error, IndexError) as e:
        check(f"{tag} FV LZMA extract", False, str(e))
        print(f"[{tag}] FV layer NOT-EVIDENCED-FV (extract failed)")
        return len(fails) - before, time.time() - t0
    base = 8
    for cand in range(0, min(0x100, max(0, len(blob) - 0x28))):
        if blob[cand + 0x28:cand + 0x2C] == b"_FVH":
            base = cand
            break
    try:
        rows, fvlen = walk_ffs(blob, base)
    except (struct.error, IndexError) as e:
        check(f"{tag} FV FFS walk", False, str(e))
        print(f"[{tag}] FV layer NOT-EVIDENCED-FV (walk failed)")
        return len(fails) - before, time.time() - t0
    print(f"FV {tag} inner_rows={len(rows)} fvlen={fvlen} blob={len(blob)} info={info}")
    check(f"{tag} inner FFS count == {EXPECTED_FFS}", len(rows) == EXPECTED_FFS, f"got {len(rows)}")
    cores = [r for r in rows if r["guid"] == DXECORE_GUID]
    by_name = [r for r in rows if r["name"] == "DxeCore"]
    by_type = [r for r in rows if r["type"] == FFS_DXE_CORE]
    print(f"FV {tag} DxeCore guid_rows={len(cores)} name_rows={len(by_name)} type05_rows={len(by_type)}")
    ok_core = len(cores) == 1 and len(by_name) == 1 and len(by_type) == 1 and cores[0] is by_name[0]
    check(f"{tag} DxeCore FFS present once (guid+name+type0x05 agree)", ok_core,
          f"row={[(hex(r['off']), r['guid'], hex(r['type']), r['size'], r['name']) for r in cores]}")
    if not cores:
        print(f"[{tag}] clamp NOT-EVIDENCED-FV (no DxeCore FFS)")
        return len(fails) - before, time.time() - t0
    row = cores[0]
    try:
        pe, how = extract_pe32(blob, row)
    except (ValueError, lzma.LZMAError, struct.error, IndexError) as e:
        check(f"{tag} DxeCore PE32 extract", False, str(e))
        print(f"[{tag}] clamp NOT-EVIDENCED-FV (PE32 extract failed: {e})")
        return len(fails) - before, time.time() - t0
    machine = struct.unpack_from("<H", pe, struct.unpack_from("<I", pe, 0x3C)[0] + 4)[0] if pe[:2] == b"MZ" else 0
    print(f"FV {tag} DxeCore PE32 len={len(pe)} via={'>'.join(how)} machine={machine:#06x}")
    check(f"{tag} DxeCore PE32 is AArch64 PE", pe[:2] == b"MZ" and machine == 0xAA64,
          f"magic={pe[:2]!r} machine={machine:#06x}")
    SCRATCH.mkdir(parents=True, exist_ok=True)
    pe_path = SCRATCH / "DxeCore.efi"
    pe_path.write_bytes(pe)
    objdump = shutil.which("llvm-objdump")
    if not objdump:
        check(f"{tag} llvm-objdump available", False, "not on PATH")
        print(f"[{tag}] clamp NOT-EVIDENCED-FV (no llvm-objdump)")
        return len(fails) - before, time.time() - t0
    proc = subprocess.run([objdump, "-d", "--triple=aarch64", str(pe_path)],
                          capture_output=True, text=True, timeout=30)
    if proc.returncode != 0:
        check(f"{tag} llvm-objdump disasm", False, proc.stderr.strip()[:200])
        print(f"[{tag}] clamp NOT-EVIDENCED-FV (objdump failed)")
        return len(fails) - before, time.time() - t0
    clamp = find_clamp(proc.stdout)
    if clamp is None:
        check(f"{tag} alloc-cap clamp insn (mov wR,#-1; cmp xArg,xR; csel lo)", False,
              "NOT-EVIDENCED-FV: no mov-w #-1/cmp/csel-lo triple in DxeCore .text")
        print(f"[{tag}] clamp NOT-EVIDENCED-FV (no triple; x#-1 64-bit forms do not count)")
        return len(fails) - before, time.time() - t0
    func = f"{clamp['func_addr']:#x}" if clamp["func_addr"] is not None else "?"
    check(f"{tag} alloc-cap clamp insn (mov wR,#-1; cmp xArg,xR; csel lo)", True,
          f"func={func} mov@{clamp['mov_addr']:#x} {clamp['mov_enc']} "
          f"cmp@{clamp['cmp_addr']:#x} {clamp['cmp_enc']} csel@{clamp['csel_addr']:#x} {clamp['csel_enc']} "
          f"limit={clamp['limit_reg']}=0xFFFFFFFF arg={clamp['arg_reg']} dst={clamp['dst_reg']} "
          f"text_insns={clamp['insn_count']}")
    print(f"CLAMP {tag} func={func} mov='{clamp['mov']}' cmp='{clamp['cmp']}' csel='{clamp['csel']}'")
    return len(fails) - before, time.time() - t0


def cleanup_scratch():
    if SCRATCH.resolve().parent != (ROOT / "tmp").resolve() or SCRATCH.name != "phase-mmu-allocapfd":
        print(f"SCRATCH-GUARD REFUSED {SCRATCH}")
        return False
    shutil.rmtree(SCRATCH, ignore_errors=True)
    absent = not SCRATCH.exists()
    print(f"SCRATCH {SCRATCH} absent_after_cleanup={absent}")
    return absent


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(FD_PATH))
    ap.add_argument("--seed", nargs="?", const=1, type=int, default=None,
                    help="fuzz scratch copies (N=1..10 cases, else RNG seed, 3 cases); must FAIL rc1")
    args = ap.parse_args(argv)
    print(f"FD {args.fd}")
    print(f"SCRATCH {SCRATCH}")
    fd_file = Path(args.fd)
    if not fd_file.is_file():
        print(f"BLOCKED FD missing: {fd_file}")
        cleanup_scratch()
        return 2
    try:
        if args.seed is None:
            new, dt = verify(fd_file.read_bytes(), "baseline")
            print(f"BASELINE elapsed_s={dt:.3f} new_fails={new}")
            if dt > 5:
                check("baseline <=5s", False, f"{dt:.3f}s")
            if fails:
                print(f"RESULT: FAIL rc1 fails={len(fails)}")
                return 1
            print("RESULT: PASS rc0")
            return 0
        n_cases = args.seed if 1 <= args.seed <= 10 else 3
        rng = random.Random(args.seed * 1000003 + 0xA11C)
        original = fd_file.read_bytes()
        print(f"SEED N={args.seed} cases={n_cases} rng=Random({args.seed * 1000003 + 0xA11C:#x})")
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_bad = 0
        for i in range(n_cases):
            mutated = bytearray(original)
            off = rng.randrange(len(mutated))
            mutated[off] ^= 0xFF
            case_path = SCRATCH / f"seed-{i}.fd"
            case_path.write_bytes(mutated)
            saved = list(fails)
            fails.clear()
            new, dt = verify(case_path.read_bytes(), f"seed{i}")
            case_fails = list(fails)
            fails[:] = saved
            if dt > 5:
                seed_bad += 1
                print(f"SEED-CASE {i} off={off} elapsed_s={dt:.3f} >5s VIOLATION")
            elif new == 0:
                seed_bad += 1
                print(f"SEED-CASE {i} off={off} elapsed_s={dt:.3f} UNEXPECTED-PASS (must FAIL)")
            else:
                print(f"SEED-CASE {i} off={off} elapsed_s={dt:.3f} fails={new} as_required=FAIL")
                for f in case_fails:
                    print(f"  seed-fail: {f}")
            case_path.unlink(missing_ok=True)
        if seed_bad:
            print(f"RESULT: FAIL rc1 (seed harness defect, bad_cases={seed_bad})")
            return 1
        print("RESULT: FAIL rc1 (all seeded copies failed their checks, as required)")
        return 1
    finally:
        if not cleanup_scratch():
            print("SCRATCH-CLEANUP FAILED")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
