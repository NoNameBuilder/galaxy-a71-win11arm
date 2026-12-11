#!/usr/bin/env python3
"""Harness: local WinPE zip inventory vs WINPE-AUDIT required tree.

Stdlib only. Bounded search (depth <=4) of ~/Downloads + project tmp/out
for *winpe* names and *.zip >50MiB. If a live WinPE zip is found (largest
*winpe*.zip), asserts recorded member tokens/sizes/hashes by zipfile
central-directory listing (no full extract; only the 1.5 MiB bootaa64.efi
member is read for its hash). Tokens recorded absent at media level
(bootmgfw.efi, winload.efi) are NEGATIVE asserts: PASS means correctly
absent. If no live zip is found, NEGATIVE asserts record that absence.
Builder static asserts: scripts/make-winpe-image.py hard-requires
bootmgfw.efi+BCD+boot.wim, synthesizes BOOTAA64.EFI from bootmgfw and
(reverse, landed) bootmgfw.efi from BOOTAA64.EFI when the tree lacks
bootmgfw, and does not require media-level winload.efi (winload lives
inside boot.wim).
Seed: tiny tmp zip mirroring live tokens passes inventory; same zip with
sources/boot.wim member removed must FAIL inventory (SEED-DETECTED).
Scratch: tmp/phase-winpechk/test, removed by this harness at exit.
Exit 0 PASS, 1 FAIL.
"""
import hashlib, shutil, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-winpechk" / "test"
SEED_ONLY = "--seed-only" in sys.argv[1:]
FAILS = []

REC_ZIP_NAME = "winpe_desktop_nodrivers.zip"
REC_ZIP_SIZE = 611718614
REC_ZIP_SHA = "d60f2f012fea787224e347b4c8c2e9f4ba32aca7e23e68e2ef4cc0fbc468c7c7"
REC_BOOTWIM_SIZE = 593484575
REC_BOOTAA64_SIZE = 1538888
REC_BOOTAA64_SHA = "501fbc16120c43027d8ecab4482f6571adbdc9dd75048472ffc3031662bb1be1"
REC_BCD_SIZE = 16384
REC_ENTRIES, REC_FILES = 63, 53

PRESENT_TOKENS = ("efi/boot/bootaa64.efi", "efi/microsoft/boot/bcd",
                  "sources/boot.wim", "boot/boot.sdi")
ABSENT_TOKENS = ("efi/microsoft/boot/bootmgfw.efi",
                 "efi/microsoft/boot/winload.efi",
                 "efi/microsoft/boot/boot.sdi")


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def norm_names(names):
    out = []
    for n in names:
        s = n.replace("\\", "/")
        while s.startswith("./"):
            s = s[2:]
        out.append(s.lower())
    return out


def inventory_violations(names):
    """Violations vs recorded live-zip media layout (case-insensitive)."""
    low = norm_names(names)
    v = []
    for t in PRESENT_TOKENS:
        if t not in low:
            v.append(f"missing-present-token:{t}")
    for t in ABSENT_TOKENS:
        if t in low:
            v.append(f"unexpected-absent-token-present:{t}")
    files = [n for n in low if not n.endswith("/")]
    if any("winload" in n for n in files):
        v.append("unexpected-winload-at-media-level")
    if any("bootmgfw" in n for n in files):
        v.append("unexpected-bootmgfw-at-media-level")
    tops = sorted({n.split("/")[0] for n in files if n})
    if tops != ["boot", "efi", "sources"]:
        v.append(f"top-level-mismatch:{tops}")
    if any(n.endswith(".inf") for n in files):
        v.append("unexpected-media-driver-inf")
    return v


def bounded_search():
    roots = []
    for r in (Path.home() / "Downloads", Path("/home/signalss/Downloads"),
              ROOT / "tmp", ROOT / "out"):
        try:
            rr = r.resolve()
        except OSError:
            rr = r
        if rr not in roots:
            roots.append(rr)
    skip = WORK.resolve()
    cands = []
    for root in roots:
        scanned = 0
        if not root.is_dir():
            print(f"SEARCH-RECORD root={root} MISSING depth<=4", flush=True)
            continue
        stack = [(root, 0)]
        while stack:
            d, depth = stack.pop()
            try:
                entries = list(d.iterdir())
            except OSError:
                continue
            for e in entries:
                scanned += 1
                try:
                    if e.is_symlink():
                        continue
                    if e.is_dir():
                        er = e.resolve()
                        if depth < 4 and er != skip and not str(er).startswith(str(skip) + "/"):
                            stack.append((e, depth + 1))
                    elif e.is_file():
                        low = e.name.lower()
                        if "winpe" in low or (low.endswith(".zip") and e.stat().st_size > 50 * 1024 * 1024):
                            cands.append((e.stat().st_size, str(e)))
                except OSError:
                    continue
        print(f"SEARCH-RECORD root={root} depth<=4 scanned={scanned}", flush=True)
    cands.sort(reverse=True)
    for sz, p in cands:
        print(f"CANDIDATE size={sz} {p}", flush=True)
    print(f"SEARCH-RECORD total_candidates={len(cands)}", flush=True)
    return cands


def builder_static_checks():
    src = ROOT / "scripts" / "make-winpe-image.py"
    ok = check("builder-exists", src.is_file(), str(src))
    if not ok:
        return
    t = src.read_text(errors="replace")
    req_line = next((ln for ln in t.splitlines() if ln.startswith("REQUIRED =")), "")
    check("builder-required-bootmgfw", "bootmgfw.efi" in req_line, req_line.strip())
    check("builder-required-bcd", "BCD" in req_line, req_line.strip())
    check("builder-required-bootwim", "sources/boot.wim" in req_line, req_line.strip())
    check("builder-required-no-winload", "winload" not in req_line, req_line.strip())
    check("builder-synth-bootaa64-from-bootmgfw",
          "shutil.copy2(bootmgfw, dest)" in t and "BOOTAA64.EFI" in t)
    # ponytail: builder now reverse-synthesizes bootmgfw from BOOTAA64.EFI
    check("builder-reverse-synth-bootmgfw-from-bootaa64",
          "bootmgfw is None and boot_aa64 is not None" in t
          and "shutil.copy2(boot_aa64, dest)" in t)


def live_checks(cands):
    winpe_zips = [(sz, p) for sz, p in cands
                  if "winpe" in Path(p).name.lower() and p.lower().endswith(".zip")]
    if not winpe_zips:
        check("live-absent-no-winpe-zip-candidate", True,
              "NEGATIVE assert: bounded search found no *winpe*.zip (see SEARCH-RECORD)")
        print("NOTE  live WinPE zip absent; negative asserts recorded, no member checks", flush=True)
        return
    size, path = max(winpe_zips)
    p = Path(path)
    check("live-winpe-zip-found", True, f"{p} size={size}")
    check("live-larger-or-recorded-name", p.name.lower() == REC_ZIP_NAME or size >= REC_ZIP_SIZE,
          p.name)
    check("live-zip-size-recorded", size == REC_ZIP_SIZE, f"size={size} recorded={REC_ZIP_SIZE}")
    sha = sha256_file(p)
    check("live-zip-sha256-recorded", sha == REC_ZIP_SHA, f"sha256={sha}")
    print(f"SNAP  live zip sha256={sha} size={size} (largest *winpe*.zip hashed; others size-only)", flush=True)
    try:
        with zipfile.ZipFile(p) as z:
            infos = z.infolist()
            names = [i.filename for i in infos]
            files = [i for i in infos if not i.is_dir()]
            check("live-member-entries-recorded", len(infos) == REC_ENTRIES, f"entries={len(infos)}")
            check("live-member-files-recorded", len(files) == REC_FILES, f"files={len(files)}")
            by_low = {i.filename.lower().lstrip("./"): i for i in infos}
            for tok in PRESENT_TOKENS:
                check(f"live-present-{tok}", tok in norm_names(names))
            for tok in ABSENT_TOKENS:
                check(f"live-absent-{tok}", tok not in norm_names(names),
                      "NEGATIVE assert: recorded absent at media level")
            v = inventory_violations(names)
            check("live-inventory-no-violations", v == [], f"violations={v}")
            bw = by_low.get("sources/boot.wim")
            check("live-bootwim-size-recorded", bool(bw) and bw.file_size == REC_BOOTWIM_SIZE,
                  f"size={bw.file_size if bw else None}")
            ba = by_low.get("efi/boot/bootaa64.efi")
            check("live-bootaa64-size-recorded", bool(ba) and ba.file_size == REC_BOOTAA64_SIZE,
                  f"size={ba.file_size if ba else None}")
            if ba:
                data = z.read(ba.filename)
                check("live-bootaa64-sha256-recorded",
                      hashlib.sha256(data).hexdigest() == REC_BOOTAA64_SHA)
            bcd = by_low.get("efi/microsoft/boot/bcd")
            check("live-bcd-size-recorded", bool(bcd) and bcd.file_size == REC_BCD_SIZE,
                  f"size={bcd.file_size if bcd else None}")
            check("live-no-media-inf", not any(i.filename.lower().endswith(".inf") for i in files))
    except zipfile.BadZipFile as e:
        check("live-zip-readable", False, str(e))


def seed_checks():
    WORK.mkdir(parents=True, exist_ok=True)
    members = {
        "boot/": b"",
        "boot/boot.sdi": b"tiny-sdi",
        "efi/boot/bootaa64.efi": b"tiny-bootmgfw-role",
        "efi/microsoft/boot/bcd": b"tiny-bcd",
        "sources/boot.wim": b"tiny-wim",
    }
    intact = WORK / "seed-intact.zip"
    removed = WORK / "seed-removed-bootwim.zip"
    with zipfile.ZipFile(intact, "w") as z:
        for n, d in members.items():
            z.writestr(n, d)
    with zipfile.ZipFile(removed, "w") as z:
        for n, d in members.items():
            if n != "sources/boot.wim":
                z.writestr(n, d)
    with zipfile.ZipFile(intact) as z:
        v_ok = inventory_violations(z.namelist())
    check("seed-intact-passes-inventory", v_ok == [], f"violations={v_ok}")
    with zipfile.ZipFile(removed) as z:
        v_bad = inventory_violations(z.namelist())
    detected = "missing-present-token:sources/boot.wim" in v_bad and v_bad != []
    check("seed-removed-bootwim-fails-inventory", detected, f"violations={v_bad}")
    if detected:
        print("SEED-DETECTED tiny zip copy with sources/boot.wim member removed FAILS inventory as required", flush=True)


def main():
    print(f"INFO  winpechk harness seed_only={SEED_ONLY} work={WORK}", flush=True)
    print(f"SNAP  builder sha256={sha256_file(ROOT / 'scripts' / 'make-winpe-image.py') if (ROOT / 'scripts' / 'make-winpe-image.py').is_file() else 'MISSING'}", flush=True)
    try:
        builder_static_checks()
        if not SEED_ONLY:
            live_checks(bounded_search())
        seed_checks()
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        print(f"CLEAN removed scratch {WORK}", flush=True)
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}", flush=True)
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}", flush=True)
        print(f"\nFAILURES: {', '.join(FAILS + [str(e)])}", flush=True)
        sys.exit(1)
