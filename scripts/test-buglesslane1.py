#!/usr/bin/env python3
"""BUGLESSLANE1 harness (stdlib only, <=60s): live re-verify patch shas,
preimage spots, FD17/FD18 descriptor re-parse, checker/flash facts.
--seed flips reserved2 sha in a scratch audit copy -> FAIL rc1."""
import collections, hashlib, pathlib, shutil, struct, sys, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane"
AUDIT = ROOT / "BUGLESSLANE1-AUDIT.md"

PATCHES = {
    "a71pkg-memmap-reserved2.patch": (3579, "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67"),
    "memmap-heap-fix.patch": (1282, "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975"),
    "sec-heap-lookup-fix.patch": (1777, "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df"),
    "silicbug1-d2-framebuffer-zero.patch": (1847, "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792"),
    "silicbug1-d3-dram-unique.patch": (4033, "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f"),
    "silicbug1-d4-qtimer-skipdebug.patch": (3035, "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828"),
    "silicbug1-d5-sec-deadloop.patch": (1978, "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055"),
    "merged10-gpu0-crs-v2.patch": (1732, "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc"),
}
FD17_IMG = (1564672, "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56",
            3145728, "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c")
FD18_IMG = (1564672, "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41",
            3145728, "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4")
TBL17 = "71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb"
TBL18 = "b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460"

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def check(cond, msg, fails):
    print(("OK " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
    return cond

def parse_descs(imgpath):
    img = pathlib.Path(imgpath).read_bytes()
    ks = struct.unpack_from("<I", img, 8)[0]
    plain = zlib.decompressobj(31).decompress(img[2048:2048 + ks])
    fd = plain[464:]
    assert hashlib.sha256(plain[:464]).hexdigest() == "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
    off = fd.find(b"SEC DEBUG/LOG\x00")
    recs = []
    for i in range(200):
        r = fd[off + i * 72: off + (i + 1) * 72]
        name = r[:32].split(b"\x00")[0].decode()
        if not name: break
        addr, length = struct.unpack_from("<QQ", r, 32)
        if length == 0: break
        recs.append((name, addr, length, struct.unpack_from("<5I", r, 48), r[68:72], r))
    tbl = b"".join(r[5] for r in recs)
    return fd, off, recs, hashlib.sha256(tbl).hexdigest()

def audit_tokens_ok(text):
    toks = ["BUGLESSLANE1-PACK-NAMED", "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67",
            "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc",
            "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56",
            "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41",
            "common=83", "only_fd18=6", "only_fd17=6", "renamed=5", "changed-range=1",
            "16/0/255", "77/0/42", "88/86/87", "default_dts"]
    missing = [t for t in toks if t not in text]
    return missing

def main():
    seed = "--seed" in sys.argv
    fails = []
    audit_text = AUDIT.read_text(errors="replace")
    if seed:
        seeddir = SCRATCH / "seed"; seeddir.mkdir(parents=True, exist_ok=True)
        seeded = seeddir / "BUGLESSLANE1-AUDIT.md"
        seeded.write_text(audit_text.replace("9a560660", "00006066", 1))
        missing = audit_tokens_ok(seeded.read_text(errors="replace"))
        print(f"SEED flipped reserved2 sha in {seeded}")
        print("SEED missing tokens:", missing)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        ok = bool(missing)
        print("RESULT " + ("FAIL (seed expected)" if ok else "PASS (seed NOT detected)"))
        return 1 if ok else 0
    # 1 patches live
    for name, (size, exp) in PATCHES.items():
        p = ROOT / "patches" / name
        check(p.exists() and p.stat().st_size == size and sha(p) == exp, f"patch {name} size={size} sha MATCH", fails)
    # headers spot
    def hdr(name): return (ROOT / "patches" / name).read_text(errors="replace")
    check("+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c" in hdr("a71pkg-memmap-reserved2.patch") and "@@ -33,14 +33,40 @@" in hdr("a71pkg-memmap-reserved2.patch"), "reserved2 header", fails)
    check("@@ -55,19 +55,21 @@" in hdr("sec-heap-lookup-fix.patch"), "D1 header", fails)
    check("@@ -23,14 +23,17 @@" in hdr("silicbug1-d2-framebuffer-zero.patch"), "D2 header", fails)
    check(sum(1 for l in hdr("silicbug1-d3-dram-unique.patch").splitlines() if l.startswith("@@")) == 2, "D3 2 hunks", fails)
    check("MemoryInitPei.c" in hdr("silicbug1-d4-qtimer-skipdebug.patch") and "0x00110000" in hdr("silicbug1-d4-qtimer-skipdebug.patch"), "D4 header", fails)
    check(hdr("silicbug1-d5-sec-deadloop.patch").count("CpuDeadLoop ();") == 5, "D5 CpuDeadLoop x5 in patch", fails)
    check("@@ -1036,6 +1036,14 @@" in hdr("merged10-gpu0-crs-v2.patch"), "gpu-v2 header", fails)
    # preimage spots in pristine uefi tree (hakios-copy equivalent, SILICIUMBUG1:24-30)
    sec = (UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c").read_text(errors="replace")
    mem = (UEFI / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c").read_text(errors="replace")
    pei = (UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c").read_text(errors="replace")
    dsl = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="replace")
    hakmem = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
    check(hakmem.exists() and sha(hakmem) == "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99", "hakios memmap sha == uefi pristine", fails)
    check('{"DRAM Above Kernel", 0xA2B00000, 0x04D500000' in mem, "reserved2 preimage PRESENT pristine", fails)
    check('{"DXE Heap Upper", 0x9A917000' not in mem, "heap-fix preimage ABSENT pristine (post-fwregions)", fails)
    check("EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;" in sec, "D1 preimage PRESENT", fails)
    check("EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;" in sec, "D2 preimage PRESENT", fails)
    check('{"DRAM Above Kernel", 0xA4C00000' not in mem, "D3 preimage ABSENT pristine (post-reserved2)", fails)
    check('{"QTIMER", 0x17C00000, 0x00110000' in mem and "// Skip Register Regions" in pei, "D4 preimage PRESENT both files", fails)
    check("Status = SerialPortInitialize ();" in sec, "D5 context PRESENT (pure additions)", fails)
    check("Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)" in dsl, "gpu-v2 context PRESENT (pure additions)", fails)
    # FD17 mapping: in vs absent filenames
    htxt = (ROOT / "FD17HAKIOS1-AUDIT.md").read_text(errors="replace")
    check("memmap-reserved2" in htxt and "memmap-heap-fix" in htxt, "FD17HAKIOS1 reserved2+heap-fix rows present", fails)
    for gone in ["sec-heap-lookup-fix", "silicbug1-d2", "silicbug1-d3", "silicbug1-d4", "silicbug1-d5", "merged10-gpu0-crs-v2"]:
        check(gone not in htxt, f"FD17HAKIOS1 absent {gone}", fails)
    # descriptors live
    f17, o17, r17, t17 = parse_descs(ROOT / "out/Mu-hakios-fd17.img")
    f18, o18, r18, t18 = parse_descs(ROOT / "out/Mu-hakios-fd18.img")
    for lbl, img, exp in [("FD17", ROOT / "out/Mu-hakios-fd17.img", FD17_IMG), ("FD18", ROOT / "out/Mu-hakios-fd18.img", FD18_IMG)]:
        check(img.exists() and img.stat().st_size == exp[0] and sha(img) == exp[1], f"{lbl} img size/sha MATCH", fails)
    check(len(r17) == 89 and len(r18) == 89 and o17 == o18 == 0xc070, "desc count 89/89 arr 0xc070", fails)
    check(hashlib.sha256(f17).hexdigest() == FD17_IMG[3] and hashlib.sha256(f18).hexdigest() == FD18_IMG[3], "embedded FD shas MATCH", fails)
    check(t17 == TBL17 and t18 == TBL18, "table shas MATCH", fails)
    check(len(set(r[0] for r in r17)) == 84 and len(set(r[0] for r in r18)) == 89, "distinct 84 -> 89", fails)
    c17 = collections.Counter((r[0], r[1], r[2], r[3]) for r in r17); c18 = collections.Counter((r[0], r[1], r[2], r[3]) for r in r18)
    check(sum((c17 & c18).values()) == 83 and sum((c18 - c17).values()) == 6 and sum((c17 - c18).values()) == 6, "common=83 only_fd18=6 only_fd17=6", fails)
    check([i for i in range(89) if r17[i][5] != r18[i][5]] == [5, 8, 10, 12, 16, 84], "positional diff idx [5,8,10,12,16,84]", fails)
    heap = lambda recs: [(i, r[1], r[2]) for i, r in enumerate(recs) if r[0] == "DXE Heap"]
    check(heap(r17) == heap(r18) == [(28, 0x9A917000, 0x12E9000)], "DXE Heap idx28 identical both", fails)
    check([r[2] for r in r17 if r[0] == "QTIMER"] == [0x110000] and [r[2] for r in r18 if r[0] == "QTIMER"] == [0x100000], "QTIMER len 0x110000 -> 0x100000", fails)
    def overlaps(recs):
        s = sorted(recs, key=lambda x: x[1]); mx = -1; n = 0
        for r in s:
            if r[1] < mx: n += 1
            mx = max(mx, r[1] + r[2])
        return n
    check(overlaps(r17) == 4 and overlaps(r18) == 4, "overlaps=4 both", fails)
    # checker drift live lines
    clines = (ROOT / "scripts/check-acpi.py").read_text(errors="replace").splitlines()
    check("def default_dts(root):" in clines[715], "checker default_dts at line 716", fails)
    check("sm7150.dtsi" in clines[717] and "p.exists()" in clines[719], "checker default_dts candidates+exists-filter lines 718-720", fails)
    check(not pathlib.Path("/home/signalss/a71-mainline/linux-mainline").exists(), "linux-mainline tree absent", fails)
    check(sha(ROOT / "scripts/check-acpi.py") == "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000", "checker sha MATCH CHECKDRIFT1", fails)
    # flash entries (grep only, no execute, no pit)
    flines = (ROOT / "scripts/flash-a71-boot.sh").read_text(errors="replace").splitlines()
    check(flines[94].strip().startswith("Mu-hakios-fd17.img)") and FD17_IMG[1] in flines[94], "flash entry17 line95", fails)
    check(flines[95].strip().startswith("Mu-hakios-fd18.img)") and FD18_IMG[1] in flines[95], "flash entry18 line96", fails)
    check(sha(ROOT / "scripts/flash-a71-boot.sh") == "8e6a5595dc05259012c43935556a3070d67f08ac9800846de77c1c1ef1434a8a", "flash script sha MATCH FD18BUILD1 G12", fails)
    # модуль AUDIT-ONLY tokens
    btxt = (ROOT / "FD18BIN1-AUDIT.md").read_text(errors="replace")
    for tok in ["45 changed, 52 identical", "97 FFS", "DisplayDxe"]:
        check(tok in btxt, f"FD18BIN1 token {tok!r} (AUDIT-ONLY basis)", fails)
    check(not audit_tokens_ok(audit_text), "audit tokens present", fails)
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    print("RESULT " + ("PASS" if not fails else f"FAIL {len(fails)}"))
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
