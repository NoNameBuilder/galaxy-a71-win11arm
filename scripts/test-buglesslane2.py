#!/usr/bin/env python3
"""BUGLESSLANE2 harness (stdlib only): copy+apply FD18 8-patch stack on
scratch copies only, no build/device/QEMU/network. Originals read-only.

Order: reserved2 -> memmap-heap-fix -> D1 -> D2 -> D3 -> D4 -> D5
(`patch --batch --fuzz=0 -p1`, nice -n 10, timeout 10/patch), gpu-v2 on
separate DSL copy. Expected rc table (pristine uefi targets):
heap-fix rc1 REJECT (needs fwregions context, absent pristine),
all others rc0 (D4 offset 26, D5 offset 5). Dependence tree:
D3-before-reserved2 rc1, then D1 rc0 + reserved2 rc0.
--seed flips D4 QTIMER added length in a patch copy -> FAIL rc1.
Default run removes its own scratch tmp/phase-buglesslane2/.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
HAKIOS_MM = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
SEC_REL = "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
MI_REL = "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
DSL_REL = "acpi/merged9/a71-merged9.dsl"
SRC = {
    MM_REL: (UEFI / MM_REL, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99", 9123),
    SEC_REL: (UEFI / SEC_REL, "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754", 5158),
    MI_REL: (UEFI / MI_REL, "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb", 4891),
    DSL_REL: (ROOT / DSL_REL, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b", 161533),
}
# tag: (patch file, sha256, target rels, hunk headers, expected rc in main order)
PATCHES = {
    "reserved2": ("a71pkg-memmap-reserved2.patch", "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67", [MM_REL], ["@@ -33,14 +33,40 @@"], 0),
    "heap-fix": ("memmap-heap-fix.patch", "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975", [MM_REL], ["@@ -94,7 +94,13 @@"], 1),
    "D1": ("sec-heap-lookup-fix.patch", "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df", [SEC_REL], ["@@ -55,19 +55,21 @@"], 0),
    "D2": ("silicbug1-d2-framebuffer-zero.patch", "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792", [SEC_REL], ["@@ -23,14 +23,17 @@"], 0),
    "D3": ("silicbug1-d3-dram-unique.patch", "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f", [MM_REL], ["@@ -45,14 +45,14 @@", "@@ -66,7 +66,7 @@"], 0),
    "D4": ("silicbug1-d4-qtimer-skipdebug.patch", "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828", [MI_REL, MM_REL], ["@@ -63,6 +63,9 @@", "@@ -101,7 +101,7 @@"], 0),
    "D5": ("silicbug1-d5-sec-deadloop.patch", "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055", [SEC_REL], ["@@ -103,6 +103,7 @@", "@@ -117,6 +118,7 @@", "@@ -129,6 +131,7 @@", "@@ -145,6 +148,7 @@", "@@ -152,6 +156,7 @@"], 0),
    "gpu-v2": ("merged10-gpu0-crs-v2.patch", "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc", [DSL_REL], ["@@ -1036,6 +1036,14 @@"], 0),
}
MAIN_ORDER = ["reserved2", "heap-fix", "D1", "D2", "D3", "D4", "D5"]
POST_SHA = {
    MM_REL: "be9fc8a7e1be52d587a0c8d48ef62549f797f2a4a558944f7f1705a823598814",
    SEC_REL: "6c33400b7cc74595b11aadf79353fe12d27950ae2ba8e00c0d14bb7af39ad688",
    MI_REL: "6a225a3feb4cb50e5f6c4ceedbeffdb2b0ee8629fb34e1b047cbce0c3cdd845c",
    DSL_REL: "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4",
}
AUDIT = ROOT / "BUGLESSLANE2-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-buglesslane2"
AUDIT_TOKENS = [
    "BUGLESSLANE2-7OF8-CLEAN-HEAPFIX-REJECT",
    "Hunk #1 FAILED at 94.", "Hunk #1 FAILED at 45.", "Hunk #2 FAILED at 66.",
    "offset 26 lines", "offset 5 lines",
    "be9fc8a7e1be52d587a0c8d48ef62549f797f2a4a558944f7f1705a823598814",
    "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4",
    "tmp/phase-buglesslane2/",
] + [v[1] for v in PATCHES.values()] + [v[1] for v in SRC.values()]


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def scope(tag, path, files, hunks):
    fails = []
    if not path.is_file():
        return [f"{tag}: patch missing {path}"]
    lines = path.read_bytes().decode(errors="replace").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("--- a/")), None)
    if start is None:
        return [f"{tag}: no --- a/ header"]
    want = []
    for rel in files:
        want += [f"--- a/{rel}", f"+++ b/{rel}"]
    got = [l for l in lines[start:] if l.startswith(("--- a/", "+++ b/"))]
    if got != want:
        fails.append(f"{tag}: headers {got} != {want}")
    got_h = [l for l in lines if l.startswith("@@")]
    if got_h != hunks:
        fails.append(f"{tag}: hunks {got_h} != {hunks}")
    return fails


def run_patch(tree, patch_path, tag, fuzz0=True):
    cmd = ["nice", "-n", "10", "patch", "--batch", "-p1", "-d", str(tree), "-i", str(patch_path)]
    if fuzz0:
        cmd.insert(4, "--fuzz=0")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10, stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz={'0' if fuzz0 else 'default'}")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def copy_targets(tree, rels):
    for rel in rels:
        src = SRC[rel][0]
        dst = tree / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)


def check_markers(texts, fails):
    mm, sec, mi, dsl = texts[MM_REL], texts[SEC_REL], texts[MI_REL], texts[DSL_REL]
    for tok, n in [("UefiMemoryRegion = {0}", 1), ("EFI_ERROR (Status) ||", 1),
                   ("FrameBufferRegion = {0}", 1), ("EFI_SUCCESS (Status)", 1),
                   ("CpuDeadLoop ();", 5)]:
        if sec.count(tok) != n:
            fails.append(f"Sec marker {tok!r} count {sec.count(tok)} != {n}")
    if "!EFI_ERROR (Status)" in sec:
        fails.append("Sec verbatim D2: !EFI_ERROR unexpected (FD18 scratch fix not in patch file)")
    for name in ["DRAM Above Kernel", "DRAM Above Kernel 2", "DRAM Above Kernel 3",
                 "DRAM Above Kernel 4", "DRAM Above Kernel 5",
                 "DRAM Above Payload", "DRAM Above Payload 2"]:
        if mm.count(f'"{name}",') != 1:
            fails.append(f"MML D3 name {name!r} count {mm.count(chr(34)+name+chr(34)+',')} != 1")
    if '{"QTIMER", 0x17C00000, 0x00100000,' not in mm:
        fails.append("D4 QTIMER shrunk line missing")
    if "0x00110000" in mm:
        fails.append("D4 old QTIMER length 0x00110000 still present")
    if '"DXE Heap Upper",' in mm:
        fails.append("heap-fix DXE Heap Upper still present (unexpected)")
    if mi.count("Overlap!") != 2:
        fails.append(f"D4 Overlap! count {mi.count('Overlap!')} != 2")
    if "      if (EndAddress > NextRegion->Address) {\n        DEBUG" not in mi:
        fails.append("D4 skip-branch DEBUG block missing")
    for tok in ["0x05000000, 0x0003F010", "0x0000014C", "0x05060000"]:
        if dsl.count(tok) != 1:
            fails.append(f"gpu-v2 DSL marker {tok!r} count {dsl.count(tok)} != 1")


def main(argv):
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    if AUDIT.is_file():
        atext = AUDIT.read_text(errors="replace")
        fails += [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in atext]
    else:
        fails.append(f"audit missing: {AUDIT}")
    patch_paths = {}
    for tag, (fname, pin, files, hunks, _rc) in PATCHES.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        if not p.is_file() or sha(p) != pin:
            fails.append(f"{tag}: patch sha != pin")
        fails += scope(tag, p, files, hunks)
    before = {}
    for rel, (src, pin, size) in SRC.items():
        if not src.is_file():
            fails.append(f"source missing {src}")
            continue
        before[rel] = sha(src)
        print(f"SOURCE-SHA {rel} size={src.stat().st_size} sha={before[rel]}")
        if before[rel] != pin or src.stat().st_size != size:
            fails.append(f"source pin mismatch {rel}")
    if HAKIOS_MM.is_file():
        h = sha(HAKIOS_MM)
        print(f"HAKIOS-MM-SHA {HAKIOS_MM} {h}")
        if h != SRC[MM_REL][1]:
            fails.append("hakios MemoryMapLib.c sha != uefi pristine pin")
    else:
        fails.append(f"hakios MM missing {HAKIOS_MM}")
    # pristine precondition for heap-fix reject
    mm0 = SRC[MM_REL][0].read_text(errors="replace")
    if mm0.count('"DXE Heap Upper",') != 0 or mm0.count('"DXE Heap",') != 1:
        fails.append("pristine heap precondition drift: DXE Heap Upper/Heap counts")

    shutil.rmtree(SCRATCH, ignore_errors=True)
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "silicbug1-d4.seed.patch"
        raw = patch_paths["D4"].read_bytes().replace(
            b'{"QTIMER", 0x17C00000, 0x00100000,', b'{"QTIMER", 0x17C00000, 0x00110000,')
        assert raw != patch_paths["D4"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED flipped D4 copy at {flipped} (must FAIL rc1)")
        patch_paths["D4"] = flipped

    try:
        main_tree = SCRATCH / "main"
        copy_targets(main_tree, [MM_REL, SEC_REL, MI_REL])
        for tag in MAIN_ORDER:
            rc, out = run_patch(main_tree, patch_paths[tag], f"main/{tag}")
            exp = PATCHES[tag][4]
            if rc != exp:
                fails.append(f"main {tag} rc={rc} != expected {exp}")
            if tag == "heap-fix" and "Hunk #1 FAILED at 94." not in out:
                fails.append("main heap-fix: expected Hunk #1 FAILED at 94.")
            if tag == "D4" and "offset 26 lines" not in out:
                fails.append("main D4: expected offset 26 lines")
            if tag == "D5" and out.count("offset 5 lines") != 5:
                fails.append("main D5: expected 5x offset 5 lines")
        # gpu-v2 separate tree (ACPI copy only)
        gpu_tree = SCRATCH / "gpu"
        copy_targets(gpu_tree, [DSL_REL])
        rc, _out = run_patch(gpu_tree, patch_paths["gpu-v2"], "gpu/gpu-v2")
        if rc != 0:
            fails.append(f"gpu-v2 rc={rc} != 0")
        # heap-fix default-fuzz probe (never force): still rc1 expected
        heap_tree = SCRATCH / "heapprobe"
        copy_targets(heap_tree, [MM_REL])
        rc, _ = run_patch(heap_tree, patch_paths["reserved2"], "heapprobe/reserved2")
        if rc != 0:
            fails.append("heapprobe reserved2 rc!=0")
        rc, out = run_patch(heap_tree, patch_paths["heap-fix"], "heapprobe/heap-fix-defaultfuzz", fuzz0=False)
        if rc != 1:
            fails.append(f"heapprobe heap-fix default fuzz rc={rc} != 1 (expected reject)")
        # dependence tree: D3 before reserved2 must fail; D1 independent
        dep_tree = SCRATCH / "depend"
        copy_targets(dep_tree, [MM_REL, SEC_REL, MI_REL])
        rc, out = run_patch(dep_tree, patch_paths["D3"], "depend/D3-before-reserved2")
        if rc != 1 or "Hunk #1 FAILED at 45." not in out or "Hunk #2 FAILED at 66." not in out:
            fails.append(f"depend D3-before rc={rc} expected rc1 hunks 45/66")
        rc, _ = run_patch(dep_tree, patch_paths["D1"], "depend/D1-first")
        if rc != 0:
            fails.append("depend D1-first rc!=0 (independence failed)")
        rc, _ = run_patch(dep_tree, patch_paths["reserved2"], "depend/reserved2-after-D1")
        if rc != 0:
            fails.append("depend reserved2-after-D1 rc!=0")

        rej_main = sorted(str(p.relative_to(main_tree)) for p in main_tree.rglob("*.rej"))
        rej_dep = sorted(str(p.relative_to(dep_tree)) for p in dep_tree.rglob("*.rej"))
        print(f"REJ main={rej_main} depend={rej_dep}")
        if rej_main != [f"{MM_REL}.rej"]:
            fails.append(f"main rej mismatch {rej_main}")
        if rej_dep != [f"{MM_REL}.rej"]:
            fails.append(f"depend rej mismatch {rej_dep}")

        texts = {}
        post = {}
        for rel, tree in [(MM_REL, main_tree), (SEC_REL, main_tree), (MI_REL, main_tree), (DSL_REL, gpu_tree)]:
            p = tree / rel
            texts[rel] = p.read_text(errors="replace")
            post[rel] = sha(p)
            print(f"POST-SHA {rel} size={p.stat().st_size} sha={post[rel]}")
            if post[rel] != POST_SHA[rel]:
                fails.append(f"post sha mismatch {rel}: {post[rel]}")
        check_markers(texts, fails)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    for rel, (src, _pin, _size) in SRC.items():
        if src.is_file() and rel in before and sha(src) != before[rel]:
            fails.append(f"source changed by harness: {rel}")
    for tag, (_f, pin, _files, _h, _rc) in PATCHES.items():
        p = ROOT / "patches" / _f
        if p.is_file() and sha(p) != pin:
            fails.append(f"patch changed by harness: {tag}")

    for f in fails:
        print(f"FAIL: {f}")
    print("checks: 8 patch pins+headers, 4 source pins (hakios MM == uefi), "
          "main rc table reserved2/heap/D1-D5, gpu separate, heap default-fuzz probe rc1, "
          "depend D3-before rc1 + D1-first rc0, rej sets, post shas, D1/D2/D3/D4/D5/gpu markers, audit tokens")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
