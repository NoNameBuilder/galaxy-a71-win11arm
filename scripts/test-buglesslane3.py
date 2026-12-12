#!/usr/bin/env python3
"""BUGLESSLANE3 harness (stdlib only): close memmap-heap-fix precondition gap.

Scratch copies only under tmp/phase-buglesslane3/, originals read-only,
`nice -n 10 patch --batch --fuzz=0 -p1`, timeout 10s/patch, <=60s.
Tasked sequences (fresh pristine MemoryMapLib.c):
  A fwregions -> reserved2 -> heap-fix   expect rc [1,0,1]
  B fwregions -> heap-fix                expect rc [1,1]
Canonical MM substack (FD17 order steps 5-12 subset):
  C msa -> fwregions -> reserved -> reserved2 -> modem -> heap-fix  rc0 all
  D msa -> fwregions -> reserved -> heap-fix (no reserved2/modem)   rc0 all
  E msa -> fwregions -> reserved (pre-heap-fix stage counts)
--seed flips heap-fix added name DXE Heap -> DXE Heaq in a patch copy
under scratch/seed/ -> canonical marker/sha asserts FAIL rc1.
Default run removes its own scratch; post-cleanup run -> PASS rc0.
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
SRC_PATH = UEFI / MM_REL
SRC_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
SRC_SIZE = 9123
SCRATCH = ROOT / "tmp/phase-buglesslane3"
AUDIT = ROOT / "BUGLESSLANE3-AUDIT.md"

# tag: (patch file, sha256, size B, target rels, hunk headers)
PATCHES = {
    "msa": ("a71pkg-memmap-msa.patch", "2e08f24a0113d4b3f183e98ace2e413960dcd1137bde4e82b3f0432e1e9016ef", 1523, [MM_REL], ["@@ -45,7 +45,14 @@"]),
    "fwregions": ("a71pkg-memmap-fwregions.patch", "f288505573cb79b05a948d78c46617f43ca21d975e408e97eff9a006e35bb16a", 2363, [MM_REL], ["@@ -45,14 +45,19 @@"]),
    "reserved": ("a71pkg-memmap-reserved.patch", "8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd", 1715, [MM_REL], ["@@ -63,7 +63,18 @@"]),
    "reserved2": ("a71pkg-memmap-reserved2.patch", "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67", 3579, [MM_REL], ["@@ -33,14 +33,40 @@"]),
    "modem": ("a71pkg-memmap-modem.patch", "b4226ed27318134ddcd1d597660526bcf5c6d68efb505b1baa902c1b44f34fcd", 1108, [MM_REL], ["@@ -44,6 +44,12 @@"]),
    "heap-fix": ("memmap-heap-fix.patch", "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975", 1282, [MM_REL], ["@@ -94,7 +94,13 @@"]),
}
HEAP2 = ("memmap-heap2-fix.patch", "490c5228162deac24f9289ba11ea617d21ef2dba57f5c84418aa42480510777f", 1445, [MM_REL], ["@@ -106,6 +106,12 @@"])

HEAP_PRISTINE = '  {"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
HEAP_FW_UPPER = '  {"DXE Heap Upper", 0x9A900000, 0x01300000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
HEAP_RESERVED_UPPER = '  {"DXE Heap Upper", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
HEAP_RENAMED = '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'

POST_SHA = {
    "A": ("62df5db0e18d89e54fe8b4d3662945ebcf14d6ea28383f47a12a415d70108020", 11104),
    "B": (SRC_SHA, SRC_SIZE),
    "C": ("9854437d23ee07c35adeb43a134c3b96fffaca91c0fb83aee9903cc1e2a45d3b", 13521),
    "D": ("d7bc0ee20e1984a82add5605596a2f92cd5d00e6c077a74124ede257e9fe5233", 11167),
    "E": ("a8081afe77f34ef46d5426ace840f9b75246d664d47a7d1de088a59272972926", 10822),
}
AUDIT_TOKENS = [
    "BUGLESSLANE3-FWREGIONS-INSUFFICIENT-MSA+RESERVED-REQUIRED-HEAPFIX-RC0-CANONICAL",
    "Hunk #1 FAILED at 45.", "Hunk #1 FAILED at 94.",
    "succeeded at 57 (offset -6 lines)", "succeeded at 70 (offset 26 lines)",
    "succeeded at 100 (offset 6 lines)", "succeeded at 68 (offset -26 lines)",
    HEAP_PRISTINE, HEAP_FW_UPPER, HEAP_RESERVED_UPPER, HEAP_RENAMED,
    "tmp/phase-buglesslane3/",
    SRC_SHA,
] + [v[1] for v in list(PATCHES.values()) + [HEAP2]] \
  + [v[0] for v in POST_SHA.values()]


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def scope(tag, path, files, hunks):
    fails = []
    if not path.is_file():
        return [f"{tag}: patch missing {path}"]
    lines = path.read_bytes().decode(errors="replace").splitlines()
    if next((i for i, l in enumerate(lines) if l.startswith("--- a/")), None) is None:
        return [f"{tag}: no --- a/ header"]
    start = next(i for i, l in enumerate(lines) if l.startswith("--- a/"))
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


def run_patch(tree, patch_path, tag):
    cmd = ["nice", "-n", "10", "patch", "--batch", "--fuzz=0", "-p1",
           "-d", str(tree), "-i", str(pathlib.Path(patch_path).resolve())]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=10,
                       stdin=subprocess.DEVNULL)
    out = r.stdout + r.stderr
    print(f"APPLY {tag} rc={r.returncode} fuzz=0")
    for line in out.splitlines():
        print(f"  | {line}")
    return r.returncode, out


def fresh_tree(name):
    t = SCRATCH / name
    dst = t / MM_REL
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC_PATH, dst)
    return t


def heap_lines(text):
    return [l for l in text.splitlines()
            if "DXE Heap" in l and l.strip().startswith("{")]


def check_end(text, label, fails, want_heap):
    lines = heap_lines(text)
    print(f"HEAP {label}: lines={lines}")
    if want_heap:
        if lines != [HEAP_RENAMED]:
            fails.append(f"{label}: heap lines {lines} != [renamed sole site]")
        if text.count('{"DXE Heap Upper",') != 0:
            fails.append(f"{label}: DXE Heap Upper exact-name still present")
    for tok in ['{"PIL IPA FW",', '{"PIL IPA GSI",', '{"PIL GPU",',
                '{"WLAN MSA",', '{"PIL NPU",', '{"PIL ADSP",']:
        if text.count(tok) != 1:
            fails.append(f"{label}: marker {tok} count {text.count(tok)} != 1")


def main(argv):
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    if AUDIT.is_file():
        atext = AUDIT.read_text(errors="replace")
        fails += [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in atext]
    else:
        fails.append(f"audit missing: {AUDIT}")
    # live patches/ listing evidence
    listing = sorted(p.name for p in (ROOT / "patches").iterdir() if p.is_file())
    print(f"PATCHES-DIR count={len(listing)}")
    for name in listing:
        if "memmap" in name or "heap" in name:
            p = ROOT / "patches" / name
            print(f"PATCHES-DIR {name} size={p.stat().st_size} sha256={sha(p)}")
    if "a71pkg-memmap-fwregions.patch" not in listing:
        fails.append("fwregions patch absent from live patches/ listing")
    patch_paths = {}
    for tag, (fname, pin, size, files, hunks) in list(PATCHES.items()) + [("heap2", HEAP2)]:
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        actual = sha(p) if p.is_file() else "ABSENT"
        print(f"PATCH-SHA {tag} {fname} size={p.stat().st_size if p.is_file() else -1} sha={actual}")
        if actual != pin or (p.is_file() and p.stat().st_size != size):
            fails.append(f"{tag}: patch pin mismatch")
        fails += scope(tag, p, files, hunks)
    # source pins (read-only before/after)
    if not SRC_PATH.is_file() or sha(SRC_PATH) != SRC_SHA or SRC_PATH.stat().st_size != SRC_SIZE:
        fails.append("source pin mismatch MemoryMapLib.c")
    else:
        print(f"SOURCE-SHA {MM_REL} size={SRC_SIZE} sha={SRC_SHA}")
    if HAKIOS_MM.is_file():
        if sha(HAKIOS_MM) != SRC_SHA:
            fails.append("hakios MemoryMapLib.c sha != uefi pristine pin")
    else:
        fails.append(f"hakios MM missing {HAKIOS_MM}")
    src_before = sha(SRC_PATH) if SRC_PATH.is_file() else None

    # Task 1 static preimage analysis (patch texts only vs pristine text)
    pristine = SRC_PATH.read_text(errors="replace") if SRC_PATH.is_file() else ""
    if heap_lines(pristine) != [HEAP_PRISTINE]:
        fails.append(f"pristine heap lines drift: {heap_lines(pristine)}")
    txt = {t: patch_paths[t].read_text(errors="replace") for t in PATCHES}
    # heap-fix removed/context lines (minus the '-' removal marker)
    if f"-{HEAP_RESERVED_UPPER}" not in txt["heap-fix"]:
        fails.append("heap-fix removed Upper 0x9A917 line not verbatim in patch")
    for ctx in ['{"PIL IPA FW", 0x9A900000,', '{"PIL IPA GSI", 0x9A910000,', '{"PIL GPU", 0x9A915000,']:
        if ctx not in txt["heap-fix"]:
            fails.append(f"heap-fix context {ctx} missing")
    # fwregions added lines: Upper is 0x9A900000/0x01300000, NOT the 0x9A917 line
    if f"+{HEAP_FW_UPPER}" not in txt["fwregions"]:
        fails.append("fwregions added Upper 0x9A900 line not verbatim")
    if "0x9A917000" in txt["fwregions"]:
        fails.append("fwregions unexpectedly contains heap-fix 0x9A917000 preimage")
    for added in ['{"PIL CDSP Heap Tail", 0x97700000, 0x00800000,',
                  '{"PIL ADSP", 0x97F00000,', '{"PIL NPU", 0x9A880000,']:
        if added not in txt["fwregions"]:
            fails.append(f"fwregions added line missing: {added}")
    # reserved (not fwregions/reserved2) adds IPA lines + exact 0x9A917 Upper
    if f"+{HEAP_RESERVED_UPPER}" not in txt["reserved"]:
        fails.append("reserved added Upper 0x9A917 line not verbatim")
    for added in ['{"PIL IPA FW", 0x9A900000,', '{"PIL IPA GSI", 0x9A910000,', '{"PIL GPU", 0x9A915000,']:
        if f"+  {added}" not in txt["reserved"]:
            fails.append(f"reserved added IPA line missing: {added}")
        if added not in txt["reserved2"]:
            pass  # reserved2 must NOT carry IPA lines; checked below
    if "PIL IPA" in txt["reserved2"]:
        fails.append("reserved2 unexpectedly contains PIL IPA (R11) lines")
    # fwregions removed lines are exactly msa-added lines (msa precondition)
    for rem in ['{"DXE Heap", 0x97700000, 0x03000000,',
                '{"DXE Heap Upper", 0x9A880000, 0x01380000,',
                "// WLAN MSA (wlan_msa_mem"]:
        if f"-  {rem}" not in txt["fwregions"]:
            fails.append(f"fwregions removed (msa) line missing: {rem}")
        if rem not in txt["msa"]:
            fails.append(f"msa added line missing for fwregions precondition: {rem}")
    if '  {"DXE Heap", 0x97700000, 0x03000000,' not in txt["msa"]:
        fails.append("msa DXE Heap 0x03000000 added line missing")

    shutil.rmtree(SCRATCH, ignore_errors=True)
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "memmap-heap-fix.seed.patch"
        raw = patch_paths["heap-fix"].read_bytes().replace(
            b'{"DXE Heap", 0x9A917000,', b'{"DXE Heaq", 0x9A917000,')
        assert raw != patch_paths["heap-fix"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED flipped heap-fix copy at {flipped} (must FAIL rc1)")
        patch_paths["heap-fix"] = flipped

    try:
        # A: tasked fwregions -> reserved2 -> heap-fix (pristine)
        ta = fresh_tree("A")
        rcs, outs = [], {}
        for tag in ["fwregions", "reserved2", "heap-fix"]:
            rc, out = run_patch(ta, patch_paths[tag], f"A/{tag}")
            rcs.append(rc); outs[tag] = out
        if rcs != [1, 0, 1]:
            fails.append(f"A rcs {rcs} != [1, 0, 1]")
        if "Hunk #1 FAILED at 45." not in outs["fwregions"]:
            fails.append("A fwregions: expected Hunk #1 FAILED at 45.")
        if "Hunk #1 FAILED at 94." not in outs["heap-fix"]:
            fails.append("A heap-fix: expected Hunk #1 FAILED at 94.")
        # B: tasked fwregions -> heap-fix, no reserved2 (pristine)
        tb = fresh_tree("B")
        rcs_b, outs_b = [], {}
        for tag in ["fwregions", "heap-fix"]:
            rc, out = run_patch(tb, patch_paths[tag], f"B/{tag}")
            rcs_b.append(rc); outs_b[tag] = out
        if rcs_b != [1, 1]:
            fails.append(f"B rcs {rcs_b} != [1, 1]")
        if "Hunk #1 FAILED at 45." not in outs_b["fwregions"] or "Hunk #1 FAILED at 94." not in outs_b["heap-fix"]:
            fails.append("B: expected FAILED at 45. and 94.")
        # C: canonical msa -> fwregions -> reserved -> reserved2 -> modem -> heap-fix
        tc = fresh_tree("C")
        rcs_c, outs_c = [], {}
        for tag in ["msa", "fwregions", "reserved", "reserved2", "modem", "heap-fix"]:
            rc, out = run_patch(tc, patch_paths[tag], f"C/{tag}")
            rcs_c.append(rc); outs_c[tag] = out
        if rcs_c != [0, 0, 0, 0, 0, 0]:
            fails.append(f"C rcs {rcs_c} != all 0")
        if "succeeded at 57 (offset -6 lines)" not in outs_c["reserved"]:
            fails.append("C reserved: expected succeeded at 57 (offset -6 lines)")
        if "succeeded at 70 (offset 26 lines)" not in outs_c["modem"]:
            fails.append("C modem: expected succeeded at 70 (offset 26 lines)")
        if "succeeded at 100 (offset 6 lines)" not in outs_c["heap-fix"]:
            fails.append("C heap-fix: expected succeeded at 100 (offset 6 lines)")
        # D: canonical without reserved2/modem (reserved2-independence probe)
        td = fresh_tree("D")
        rcs_d, outs_d = [], {}
        for tag in ["msa", "fwregions", "reserved", "heap-fix"]:
            rc, out = run_patch(td, patch_paths[tag], f"D/{tag}")
            rcs_d.append(rc); outs_d[tag] = out
        if rcs_d != [0, 0, 0, 0]:
            fails.append(f"D rcs {rcs_d} != all 0")
        if "succeeded at 68 (offset -26 lines)" not in outs_d["heap-fix"]:
            fails.append("D heap-fix: expected succeeded at 68 (offset -26 lines)")
        # E: stage proof msa -> fwregions -> reserved (stop before heap-fix)
        te = fresh_tree("E")
        rc, _ = run_patch(te, patch_paths["msa"], "E/msa")
        if rc != 0:
            fails.append("E msa rc!=0")
        rc, _ = run_patch(te, patch_paths["fwregions"], "E/fwregions")
        if rc != 0:
            fails.append("E fwregions rc!=0")
        mid = (te / MM_REL).read_text(errors="replace")
        print(f"HEAP E-after-fwregions: lines={heap_lines(mid)}")
        if heap_lines(mid) != [HEAP_FW_UPPER]:
            fails.append(f"E after fwregions heap lines drift: {heap_lines(mid)}")
        rc, _ = run_patch(te, patch_paths["reserved"], "E/reserved")
        if rc != 0:
            fails.append("E reserved rc!=0")

        rej = {}
        texts = {}
        for label, tree in [("A", ta), ("B", tb), ("C", tc), ("D", td), ("E", te)]:
            rej[label] = sorted(str(p.relative_to(tree)) for p in tree.rglob("*.rej"))
            p = tree / MM_REL
            texts[label] = p.read_text(errors="replace")
            post = sha(p)
            print(f"POST-SHA {label} size={p.stat().st_size} sha={post}")
            if not seed and (post, p.stat().st_size) != POST_SHA[label]:
                fails.append(f"post sha/size mismatch {label}")
            if seed and label == "C" and post == POST_SHA["C"][0]:
                fails.append("seed C unexpectedly matched unseeded post sha")
        print(f"REJ {rej}")
        if rej["A"] != [f"{MM_REL}.rej"] or rej["B"] != [f"{MM_REL}.rej"]:
            fails.append(f"A/B rej mismatch {rej}")
        for lab in ["C", "D", "E"]:
            if rej[lab] != []:
                fails.append(f"{lab} rej unexpected {rej[lab]}")
        # heap-name end states
        print(f"HEAP A-end: lines={heap_lines(texts['A'])}")
        if heap_lines(texts["A"]) != [HEAP_PRISTINE]:
            fails.append("A-end heap lines != pristine sole line")
        if heap_lines(texts["B"]) != [HEAP_PRISTINE]:
            fails.append("B-end heap lines != pristine sole line")
        print(f"HEAP E-after-reserved: lines={heap_lines(texts['E'])}")
        if heap_lines(texts["E"]) != [HEAP_RESERVED_UPPER]:
            fails.append("E-after-reserved heap lines != Upper 0x9A917 sole line")
        check_end(texts["C"], "C-end", fails, want_heap=True)
        check_end(texts["D"], "D-end", fails, want_heap=True)
        if seed:
            if '{"DXE Heaq", 0x9A917000,' not in texts["C"]:
                fails.append("seed: flipped DXE Heaq line missing in C (seed ineffective)")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SRC_PATH.is_file() and src_before and sha(SRC_PATH) != src_before:
        fails.append("source changed by harness")
    for tag, (fname, pin, _s, _f, _h) in PATCHES.items():
        p = ROOT / "patches" / fname
        if p.is_file() and sha(p) != pin:
            fails.append(f"patch changed by harness: {tag}")

    for f in fails:
        print(f"FAIL: {f}")
    print("checks: live patches listing+pins/headers (6 applied + heap2), source/hakios pin, "
          "static preimage (fwregions Upper 0x9A900 != heap-fix 0x9A917; reserved adds exact line; "
          "fwregions removals == msa additions), A rcs[1,0,1] B[1,1] C/D canonical rc0 offsets, "
          "E stage heap lines, rej sets, post shas A-E, heap-name sole-site C/D, audit tokens")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
