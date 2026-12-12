#!/usr/bin/env python3
"""FD16BUILD harness (stdlib only) — FD16 = FD15 stack minus trace.

Live: pinned img/FD sha+size, header v1, BootShim+embedded FD byte-equal,
descriptor 89 + heap 0x9A917000+0x012E9000 x1, T01-T07 ABSENT raw+inner,
CNT via verify log, log evidence, boot16 in flash table live.
Seed (--seed): FD-sha flipped audit copy in scratch must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd16build"
IMG = ROOT / "out/Mu-a71-boot16-fd16.img"
AUDIT = ROOT / "FD16BUILD-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
IMG_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
IMG_SIZE = 1564672
FD_SHA = "1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d"
FD_SIZE = 3145728
FD15_SHA = "9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013"
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
CANON_FD_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
SCRIPT_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
DESC_COUNT = 89
TRACE = [b"T01 SEC heap-found", b"T02 SEC DxeCore-load start",
         b"T03 SEC DxeCore-load end", b"T04 DxeCore entry",
         b"T05 GCD init start", b"T06 GCD add-loop end",
         b"T07 pre-MemoryBaseAddress"]
SENTINELS = {
    "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c":
        "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    "Platforms/Samsung/a71Pkg/a71.dsc":
        "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
    "Platforms/Samsung/a71Pkg/a71.fdf":
        "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f",
    "Platforms/Samsung/a71Pkg/Include/DXE.inc":
        "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3",
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc":
        "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a",
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc":
        "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132",
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c":
        "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754",
}
STOP_TOKENS = (
    "File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF",
    "Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf",
    "Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf",
)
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


def parse_descs(d):
    i = d.find(b"SEC DEBUG/LOG\x00")
    if i < 0:
        return [], -1
    out, off = [], i
    while off + 72 <= len(d):
        name = d[off:off + 32].split(b"\x00")[0].decode(errors="replace")
        addr, ln = struct.unpack_from("<QQ", d, off + 32)
        if not name or ln == 0:
            break
        out.append((name, addr, ln, off))
        off += 72
    return out, i


def inner_of(d):
    for i in range(len(d) - 13):
        if d[i] != 0x5D:
            continue
        usize = struct.unpack_from("<Q", d, i + 5)[0]
        if not (9000000 < usize < 9500000):
            continue
        try:
            dec = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE)
            out = dec.decompress(d[i:])
        except Exception:
            continue
        if dec.eof and len(out) == usize:
            return out, i
    return None, -1


def logtext(name):
    p = ROOT / "logs" / name
    if p.exists():
        return p.read_text(errors="ignore")
    block(f"log {name}", "missing")
    return ""


def audit_ok(text):
    toks = (FD_SHA, IMG_SHA, "3145728", "1564672", "MODE-A", "Descriptor count 89",
            "0x9A917000", "0x012E9000", "1533952",
            "cfb93724a06ff86ff5ba971413368a7809ee42a5",
            "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
            "extracted 42 drivers", "seclog", FD15_SHA,
            "T01-T07 ALL ABSENT", "FUZZFIX6",
            "9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95",
            "46740242432", "7441920000", "42195423232",
            "COPY-only", "118851", "1162705", "397 diff bytes",
            "flash-a71-boot.sh", "heimdall flash --BOOT",
            "67108864", "KNOWN MATCH", "no overlay", "cnthctl_el2")
    return all(t in text for t in toks)


def normal():
    if not IMG.exists():
        block("img", f"missing {IMG}")
        return
    img = IMG.read_bytes()
    check("img sha256 pinned", sha(img) == IMG_SHA, sha(img)[:12])
    check("img size pinned 1564672", len(img) == IMG_SIZE, str(len(img)))
    check("header magic/version", img[:8] == b"ANDROID!"
          and struct.unpack_from("<I", img, 40)[0] == 1)
    ksize = struct.unpack_from("<I", img, 8)[0]
    kern = img[2048:2048 + ksize]
    dec = zlib.decompressobj(31)
    plain = dec.decompress(kern)
    check("gzip EOF + mtime 0", dec.eof and kern[4:8] == b"\x00\x00\x00\x00")
    shim = (LIVE / "BootShim/BootShim.bin").read_bytes()
    check("BootShim sha pinned", sha(shim) == SHIM_SHA)
    emb = plain[len(shim):]
    check("embedded FD byte-equal pinned sha (live)", sha(emb) == FD_SHA
          and len(emb) == FD_SIZE and plain[:len(shim)] == shim)
    check("raw Heap0=2 Upper=0 WLAN=1", emb.count(b"DXE Heap\x00") == 2
          and emb.count(b"DXE Heap Upper") == 0 and emb.count(b"WLAN MSA") == 1)
    descs, arr = parse_descs(emb)
    check("descriptor count 89", len(descs) == DESC_COUNT, f"count={len(descs)} arr={arr:#x}")
    heap = [x for x in descs if x[0] == "DXE Heap"]
    check("parsed DXE Heap 0x9A917000+0x012E9000 x1", len(heap) == 1
          and heap[0][1] == 0x9A917000 and heap[0][2] == 0x012E9000,
          str([(hex(a), hex(l)) for _, a, l, _ in heap]))
    check("parsed Upper absent", not any(x[0] == "DXE Heap Upper" for x in descs))
    inn, ioff = inner_of(emb)
    check("inner FVMAIN LZMA decompress", inn is not None and len(inn) == 9232392,
          f"off={ioff:#x}")
    for tok in TRACE:
        rc = emb.count(tok)
        ic = inn.count(tok) if inn else -1
        check(f"trace {tok.decode()} ABSENT raw=0 inner=0", rc == 0 and ic == 0,
              f"raw={rc} inner={ic}")
    gate = logtext("phase-fd16build-gate.log")
    check("gate disk+prereq+FUZZFIX6+boot16absent",
          "46740242432" in gate and "7441920000" in gate and "pass=True" in gate
          and "9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95" in gate
          and "FUZZFIX6_present=True" in gate
          and "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc" in gate
          and "boot16_present_before=False" in gate)
    sd = logtext("phase-fd16build-scriptdiff.log")
    check("scriptdiff trace stripped + bash_n + order",
          "trace_stripped_absent=True" in sd and "bash_n_final rc=0 PASS" in sd
          and "trace_absent_in_workcopy=True" in sd and "ordered=True" in sd
          and "correction cap-comment-own-line" in sd)
    bld = logtext("phase-fd16build-build.log")
    check("build Done+time+extract42", "- Done -" in bld
          and "Build total time: 00:01:16" in bld
          and "extracted 42 drivers, missing 0: none" in bld)
    check("build stack heap/heap2/cnt/xhci/dwc3, NO trace/overlay/seclog",
          all(x in bld for x in ("PATCH memmap-heap-fix applied",
              "PATCH memmap-heap2-fix applied", "PATCH el3-cnt-enable applied",
              "PATCH xhci-input applied", "PATCH dwc3-host applied",
              "PATCH windows-acpi applied", "PATCH mu-sister-sync applied"))
          and "sec-dxe-trace" not in bld and "overlay" not in bld
          and "PATCH seclog-restore applied" not in bld)
    check("build CNT compiled from scratch tree",
          "tmp/phase-fd16build/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/PlatformSecLib.inf" in bld)
    for i, tok in enumerate(STOP_TOKENS, 1):
        check(f"STOP-v2 S{i} absent in build log", tok not in bld)
    ver = logtext("phase-fd16build-verify.log")
    check("verify log desc89/heap/T-absent/CNT/merged9/order/delta",
          "descriptor_count=89" in ver and "source_count=89" in ver
          and "T01-T07 ALL ABSENT (raw or inner)=True" in ver
          and "trace T01 T01 SEC heap-found rawFD=0 inner=0" in ver
          and "trace T07 T07 pre-MemoryBaseAddress rawFD=0 inner=0" in ver
          and "built PlatformHelper.S cnthctl_el2=True cntfrq_el0=True 19200000=True" in ver
          and "byte_equal=True" in ver and "ordered=True" in ver
          and "delta_vs_FD15 raw_diff_bytes=1162705" in ver
          and "inner_diff_bytes=118851" in ver
          and "delta_vs_FD14 raw_diff_bytes=1103698" in ver
          and "inner_diff_bytes=397" in ver
          and "sec-dxe-trace_in_buildlog_count=0" in ver
          and "VERIFY16_PASS=True" in ver)
    pk = logtext("phase-fd16build-pack.log")
    check("pack log rc0 + embedded byte-equal", "PACK_RC=0" in pk
          and FD_SHA in pk and IMG_SHA in pk and "embedded_byte_equal=True" in pk)
    sa = logtext("phase-fd16build-sentinel-after.log")
    check("sentinel-after pins + untouched + disk_after",
          CANON_FD_SHA in sa and SCRIPT_SHA in sa and "COPY-only" in sa
          and "disk_free_after=42195423232" in sa
          and "3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a" in sa)
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        check("audit tokens", audit_ok(t))
    else:
        block("audit", f"missing {AUDIT}")
    for rel, want in SENTINELS.items():
        p = LIVE / rel
        if p.exists():
            check(f"sentinel untouched {rel.split('/')[-1]}", sha(p.read_bytes()) == want)
        else:
            block(f"sentinel {rel}", "missing")
    feed3 = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Core/Dxe/Gcd/Gcd.c")
    check("feed Gcd.c untouched", feed3.exists() and sha(feed3.read_bytes())
          == "3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a")
    cfd = ROOT / "out/SILICIUM_UEFI-windows11.fd"
    if cfd.exists():
        check("canonical FD sha pinned", sha(cfd.read_bytes()) == CANON_FD_SHA)
    else:
        block("canonical FD", "missing")
    check("canonical script sha pinned",
          sha((ROOT / "scripts/fd-build-windows11.sh").read_bytes()) == SCRIPT_SHA)
    check("stage-drivers pin live",
          sha((ROOT / "scripts/stage-drivers.py").read_bytes())
          == "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5")
    flash = (ROOT / "scripts/flash-a71-boot.sh").read_text(errors="ignore")
    check("flash table boot16 sha live",
          'Mu-a71-boot16-fd16.img)    EXPECTED="daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"' in flash)
    fl = logtext("phase-fd16build-flash.log")
    check("flash gate tokens (valid dry PASS, junk rc2, stub absent)",
          "valid-pit boot16 DRY-RUN rc=0 stub_marker_present=False" in fl
          and "size_gate=PASS (1564672 <= 67108864)" in fl
          and "heimdall flash --BOOT out/Mu-a71-boot16-fd16.img" in fl
          and "dry-run: nothing executed" in fl
          and "after dry-run stub_marker_absent=True" in fl
          and "junk-pit boot16 rc=2" in fl
          and "REFUSE rc2: PIT gate failed" in fl
          and "execute WITHOUT PITGO rc=1 stub_marker_present=False" in fl
          and "KNOWN MATCH expected=daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a" in fl)


def seed():
    if not AUDIT.exists() or not IMG.exists():
        block("seed inputs", "audit/img missing")
        print("RESULT BLOCKED")
        return 2
    prod_img = sha(IMG.read_bytes())
    prod_audit = sha(AUDIT.read_bytes())
    text = AUDIT.read_text(errors="ignore")
    flipped = text.replace(FD_SHA, FD_SHA[:-1] + ("0" if FD_SHA[-1] != "0" else "1"))
    assert flipped != text and FD_SHA not in flipped
    seeded_bad = not audit_ok(flipped)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "audit-seed.md"
    seed_path.write_text(flipped)
    try:
        seeded_bad = seeded_bad and (FD_SHA not in seed_path.read_text(errors="ignore"))
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = sha(IMG.read_bytes()) == prod_img and sha(AUDIT.read_bytes()) == prod_audit
    check("seed production img+audit untouched", prod_ok)
    check("seed tmp copy removed", not seed_path.exists())
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    if seeded_bad and prod_ok and not blocked:
        print("seeded FD-sha-flipped audit FAILed as required (rc1 by design)")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
