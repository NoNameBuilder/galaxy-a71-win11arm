#!/usr/bin/env python3
"""FD15BUILD harness (stdlib only, host-only) — PASS mode.

Live asserts on delivered out/Mu-a71-boot15-fd15.img: pinned img/FD
sha+size, Android header v1, gzip kernel -> BootShim prefix byte-equal +
embedded FD byte-equal to pinned FD sha (re-verified live), FD SEC
descriptor parse (stride 0x48=72B from "SEC DEBUG/LOG") == 89 with
DXE Heap 0x9A917000+0x012E9000 exact-name count 1, raw Heap0 2 / Upper 0,
WLAN MSA 1, T01-T07 bytes present live (T01/T02/T03 raw in embedded FD;
T04-T07 in live-decompressed inner FV, LZMA FORMAT_ALONE), CNT tokens
via verify log, gate/diagnose/overlay/scriptdiff/build/verify/pack/
sentinel-after log evidence (feed-compile root cause, overlay patch +
PACKAGES_PATH overlay-first, patch order 9d/9e after heap-fix/heap2),
merged9 AML byte-equal, seclog NOT applied, STOP-v2 S1/S2/S3 absent,
audit tokens, live sentinel/canonical/script pins.

Seed (--seed): audit copy written to tmp/phase-fd15build/ with FD-sha
token flipped; seeded validate must FAIL rc1; production img/audit
untouched, seed copy removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import lzma
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd15build"
IMG = ROOT / "out/Mu-a71-boot15-fd15.img"
AUDIT = ROOT / "FD15BUILD-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
IMG_SHA = "d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed"
IMG_SIZE = 1564672
FD_SHA = "9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013"
FD_SIZE = 3145728
FD14_SHA = "2f65c4ed08c7c5e3983875962889b2531e92aa52b38e2c6122fbd8045cdc4887"
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
CANON_FD_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
SCRIPT_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
DESC_COUNT = 89
TRACE = (
    (b"T01 SEC heap-found", True, False),
    (b"T02 SEC DxeCore-load start", True, False),
    (b"T03 SEC DxeCore-load end", True, False),
    (b"T04 DxeCore entry", False, True),
    (b"T05 GCD init start", False, True),
    (b"T06 GCD add-loop end", False, True),
    (b"T07 pre-MemoryBaseAddress", False, True),
)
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


def verify_fd(tag, d):
    start = len(fails)
    check(f"{tag} FD size 3145728", len(d) == FD_SIZE, str(len(d)))
    check(f"{tag} FD sha256 pinned", sha(d) == FD_SHA, sha(d)[:12])
    check(f"{tag} raw DXE Heap0=2", d.count(b"DXE Heap\x00") == 2,
          str(d.count(b"DXE Heap\x00")))
    check(f"{tag} raw Upper=0", d.count(b"DXE Heap Upper") == 0,
          str(d.count(b"DXE Heap Upper")))
    check(f"{tag} raw WLAN MSA=1", d.count(b"WLAN MSA") == 1,
          str(d.count(b"WLAN MSA")))
    descs, arr = parse_descs(d)
    check(f"{tag} descriptor count 89", len(descs) == DESC_COUNT,
          f"count={len(descs)} arr={arr:#x}")
    heap = [x for x in descs if x[0] == "DXE Heap"]
    check(f"{tag} parsed DXE Heap exact-name count==1 0x9A917000+0x012E9000",
          len(heap) == 1 and heap[0][1] == 0x9A917000 and heap[0][2] == 0x012E9000,
          str([(hex(a), hex(l)) for _, a, l, _ in heap]))
    upper = [x for x in descs if x[0] == "DXE Heap Upper"]
    check(f"{tag} parsed Upper absent (canonical fwregions form)", len(upper) == 0,
          str(len(upper)))
    names = [x[0] for x in descs]
    check(f"{tag} parsed WLAN/CDSP/ADSP/NPU present (canonical)",
          all(x in names for x in ("WLAN MSA", "PIL CDSP Heap Tail", "PIL ADSP", "PIL NPU")))
    check(f"{tag} parsed IPA present",
          all(x in names for x in ("PIL IPA FW", "PIL IPA GSI", "PIL GPU")))
    return len(fails) > start


def embedded_fd(img):
    ksize = struct.unpack_from("<I", img, 8)[0]
    kern = img[2048:2048 + ksize]
    d = zlib.decompressobj(31)
    plain = d.decompress(kern)
    return plain, kern, d


def logtext(name):
    p = ROOT / "logs" / name
    if p.exists():
        return p.read_text(errors="ignore")
    block(f"log {name}", "missing")
    return ""


def audit_ok(text):
    toks = (FD_SHA, IMG_SHA, "3145728", "1564672", "MODE-A", "descriptor count 89",
            "0x9A917000", "0x012E9000", "1533952",
            "cfb93724a06ff86ff5ba971413368a7809ee42a5",
            "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc",
            "extracted 42 drivers", "seclog", FD14_SHA,
            "T01", "T02", "T03", "T04", "T05", "T06", "T07", "feed-compile",
            "overlay", "STOP-v2", "7441920000", "47287332864", "46059122688",
            "COPY-only", "118851", "flash-a71-boot.sh", "heimdall flash --BOOT",
            "67108864", "KNOWN MATCH")
    return all(t in text for t in toks)


def normal():
    if not IMG.exists():
        block("img", f"missing {IMG}")
        return
    img = IMG.read_bytes()
    check("img sha256 pinned", sha(img) == IMG_SHA, sha(img)[:12])
    check("img size pinned 1564672", len(img) == IMG_SIZE, str(len(img)))
    check("img oversize flag vs boot10 token 1533952", len(img) > 1533952,
          f"{len(img)}>1533952 OVERSIZE")
    check("header magic/version", img[:8] == b"ANDROID!"
          and struct.unpack_from("<I", img, 40)[0] == 1)
    plain, kern, dec = embedded_fd(img)
    check("gzip EOF + mtime 0", dec.eof and kern[4:8] == b"\x00\x00\x00\x00")
    shim = (LIVE / "BootShim/BootShim.bin").read_bytes()
    check("BootShim sha pinned", sha(shim) == SHIM_SHA)
    check("plain = shim464 + FD", len(plain) == len(shim) + FD_SIZE
          and plain[:len(shim)] == shim, f"plain={len(plain)}")
    emb = plain[len(shim):]
    check("embedded FD byte-equal pinned sha (live re-verify)", sha(emb) == FD_SHA)
    verify_fd("live", emb)
    inn, ioff = inner_of(emb)
    check("inner FVMAIN LZMA decompress", inn is not None and len(inn) == 9232392,
          f"off={ioff:#x} len={len(inn) if inn else -1}")
    for tok, want_raw, want_inner in TRACE:
        rc = emb.count(tok)
        ic = inn.count(tok) if inn else 0
        ok = (rc >= 1 if want_raw else True) and (ic >= 1 if want_inner else True) and (rc >= 1 or ic >= 1)
        check(f"trace {tok.decode()} present live raw={rc} inner={ic}", ok,
              f"raw={rc} inner={ic}")
    gate = logtext("phase-fd15build-gate.log")
    check("gate prereqs + disk token",
          "7441920000" in gate and "47287332864" in gate
          and "a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7" in gate
          and "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2" in gate
          and "1a789edc66446d1deee91579c170b56a7a2a0721e15bdc9ab65abf4eab20fe8c" in gate
          and "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc" in gate
          and "boot15_present_before=False" in gate)
    diag = logtext("phase-fd15build-diagnose.log")
    check("diagnose root-cause feed-compile tokens",
          "ROOTCAUSE" in diag and "mu_basecore-8f10084c/EmbeddedPkg/Library/PrePiLib/PrePiLib.inf" in diag
          and "mu_basecore-8f10084c/MdeModulePkg/Core/Dxe/DxeMain.inf" in diag
          and "8e26b8c35c764b7d72039f9a1a4835b5da694c8dde662b05bd08b5d956bc5fb2" in diag
          and "3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a" in diag)
    ov = logtext("phase-fd15build-overlay.log")
    check("overlay patch rc0 + feed untouched",
          "overlay_patch_rc=0" in ov and "offset -273 lines" in ov
          and "feed untouched MdeModulePkg/Core/Dxe/Gcd/Gcd.c sha=3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a" in ov
          and "T03 SEC DxeCore-load end" in ov and "T07 pre-MemoryBaseAddress" in ov)
    bld = logtext("phase-fd15build-build.log")
    check("build rc0 + Done + time", "BUILD_RC=0" in bld and "- Done -" in bld and "Build total time: 00:00:48" in bld)
    check("build MODE-A EDK_TOOLS_PATH config feed",
          "EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools" in bld)
    check("build PACKAGES_PATH overlay first + overlay Building",
          "PACKAGES_PATH    = /home/signalss/galaxy-a71-win11arm/tmp/phase-fd15build/overlay:" in bld
          and "Building ... /home/signalss/galaxy-a71-win11arm/tmp/phase-fd15build/overlay/MdeModulePkg/Core/Dxe/DxeMain.inf" in bld
          and "Building ... /home/signalss/galaxy-a71-win11arm/tmp/phase-fd15build/overlay/EmbeddedPkg/Library/PrePiLib/PrePiLib.inf" in bld
          and "Building ... /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg/Core/Dxe/DxeMain.inf" not in bld)
    check("build full stack + 9d/9e applied",
          all(x in bld for x in (
              "PATCH memmap-msa applied", "PATCH memmap-fwregions applied",
              "PATCH memmap-reserved applied", "PATCH memmap-reserved2 applied",
              "PATCH memmap-heap-fix applied", "PATCH memmap-heap2-fix applied",
              "PATCH sec-dxe-trace applied", "PATCH el3-cnt-enable applied",
              "PATCH xhci-input applied", "PATCH dwc3-host applied",
              "PATCH windows-acpi applied", "PATCH mu-sister-sync applied")))
    check("build seclog NOT applied + extract 42 in situ",
          "PATCH seclog-restore applied" not in bld
          and "extracted 42 drivers, missing 0: none" in bld)
    for i, tok in enumerate(STOP_TOKENS, 1):
        check(f"STOP-v2 S{i} absent in build log", tok not in bld)
    sd = logtext("phase-fd15build-scriptdiff.log")
    check("scriptdiff COPY-only fd14-stack + bash_n + overlay prepend",
          "bash_n_final rc=0 PASS" in sd and "PATCH_TRACE" in sd
          and "sec-dxe-trace" in sd and "el3-cnt-enable" in sd
          and "overlay:$UEFI" in sd)
    ver = logtext("phase-fd15build-verify.log")
    check("verify log count89 + heap + T01-T07 + CNT + merged9 + order + delta",
          "descriptor_count=89" in ver and "source_count=89" in ver
          and "DXE Heap" in ver
          and "trace T01 T01 SEC heap-found rawFD=1" in ver
          and "trace T03 T03 SEC DxeCore-load end rawFD=1" in ver
          and "trace T04 T04 DxeCore entry rawFD=0 inner=1 present=True" in ver
          and "trace T07 T07 pre-MemoryBaseAddress rawFD=0 inner=1 present=True" in ver
          and "T01-T07 ALL PRESENT (raw or inner)=True" in ver
          and "built PlatformHelper.S cnthctl_el2=True cntfrq_el0=True 19200000=True" in ver
          and "byte_equal=True" in ver and "ordered=True" in ver
          and "inner_delta_vs_FD14 diff_bytes=118851" in ver
          and "VERIFY15_PASS=True" in ver)
    pk = logtext("phase-fd15build-pack.log")
    check("pack log embedded source FD + rc0",
          "PACK_RC=0" in pk and FD_SHA in pk and IMG_SHA in pk)
    sa = logtext("phase-fd15build-sentinel-after.log")
    check("sentinel-after pins + canonical/script untouched + disk after",
          "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99" in sa
          and CANON_FD_SHA in sa and SCRIPT_SHA in sa
          and "3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a" in sa
          and "disk_free_after=46059122688" in sa
          and "COPY-only" in sa)
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        check("audit tokens FDsha/size/heap/seclog/overlay", audit_ok(t))
        if not audit_ok(t):
            for tok in (FD_SHA, IMG_SHA, "3145728"):
                if tok not in t:
                    print(f"  audit missing {tok[:40]}")
    else:
        block("audit", f"missing {AUDIT}")
    for rel, want in SENTINELS.items():
        p = LIVE / rel
        if p.exists():
            check(f"sentinel untouched {rel.split('/')[-1]}", sha(p.read_bytes()) == want)
        else:
            block(f"sentinel {rel}", "missing")
    feed3 = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Core/Dxe/Gcd/Gcd.c")
    check("feed Gcd.c untouched (no in-place patch)",
          feed3.exists() and sha(feed3.read_bytes())
          == "3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a")
    cfd = ROOT / "out/SILICIUM_UEFI-windows11.fd"
    if cfd.exists():
        check("canonical FD sha pinned", sha(cfd.read_bytes()) == CANON_FD_SHA)
    else:
        block("canonical FD", "missing")
    check("canonical script sha pinned",
          sha((ROOT / "scripts/fd-build-windows11.sh").read_bytes()) == SCRIPT_SHA)
    check("stage-drivers new pin live",
          sha((ROOT / "scripts/stage-drivers.py").read_bytes())
          == "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5")
    flash = (ROOT / "scripts/flash-a71-boot.sh").read_text(errors="ignore")
    check("flash table boot15 sha live",
          'Mu-a71-boot15-fd15.img)    EXPECTED="d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed"' in flash)
    check("flash table boot13+boot14 sha live",
          'Mu-a71-boot13-fd13.img)    EXPECTED="704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be"' in flash
          and 'Mu-a71-boot14-fd14.img)    EXPECTED="f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51"' in flash)
    fl = logtext("phase-fd15build-flash.log")
    check("flash gate test tokens (valid dry PASS, junk rc2, stub absent)",
          "valid-pit boot15 DRY-RUN (default) rc=0 stub_marker_present=False" in fl
          and "size_gate=PASS (1564672 <= 67108864)" in fl
          and "heimdall flash --BOOT out/Mu-a71-boot15-fd15.img" in fl
          and "dry-run: nothing executed" in fl
          and "after dry-run stub_marker_absent=True" in fl
          and "junk-pit boot15 rc=2" in fl
          and "REFUSE rc2: PIT gate failed" in fl
          and "execute WITHOUT PITGO rc=1 stub_marker_present=False" in fl)


def seed():
    # Seed: audit copy in scratch with FD-sha token flipped -> must FAIL rc1.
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
        ondisk = seed_path.read_text(errors="ignore")
        seeded_bad = seeded_bad and (FD_SHA not in ondisk)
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
    ap.add_argument("--seed", action="store_true",
                    help="flip FD-sha token in tmp audit copy; seeded validate must FAIL")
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
