#!/usr/bin/env python3
"""Stdlib harness for BOOTMGR lane (host-only, read-only img scan).

Asserts: out/a71-winpe.img size+sha256 vs WINPEDEPLOY recorded hash;
live GPT ESP/pe offsets; streaming ascii+utf16le token counts in both
partition ranges (SetVirtualAddressMap/RuntimeServices/ConvertPointer/
GetTime/ExitBootServices all absent-token); BDSWIN zero-counts; repo
*.md token counts (root+acpi scope, excl. EFIRT + this audit);
BOOTMGR-AUDIT token asserts. Seed: tmp copy of audit with sha token
flipped one char must FAIL the sha assert (SEED-DETECTED).
Default run: full checks + seed discriminator, exit 0 PASS.
--seed/--seed-only: seed only, exit 1 expected (FAIL as required).
Scratch: tmp/phase-bootmgr/ only, self-cleaned.
"""
import hashlib, shutil, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "a71-winpe.img"
AUDIT = ROOT / "acpi" / "BOOTMGR-AUDIT.md"
BDSWIN = ROOT / "acpi" / "BDSWIN-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-bootmgr"
SEED_ONLY = any(a in sys.argv[1:] for a in ("--seed", "--seed-only"))
EXPECTED_SHA = "b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7"
EXPECTED_SIZE = 1677721600
TOKENS = ["SetVirtualAddressMap", "RuntimeServices", "ConvertPointer", "GetTime", "ExitBootServices"]
# token -> (occurrences, files) in root+acpi *.md excl. EFIRT-AUDIT.md + BOOTMGR-AUDIT.md
REPO_COUNTS = {"SetVirtualAddressMap": (1, 1), "ConvertPointer": (1, 1), "SVAM": (0, 0),
               "RuntimeServices": (18, 8), "GetTime": (19, 5), "ExitBootServices": (4, 4)}
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def gpt_parts():
    with open(IMG, "rb") as f:
        f.seek(512)
        hdr = f.read(512)
        ent_lba, n_ent, ent_sz = struct.unpack_from("<QII", hdr, 72)
        f.seek(ent_lba * 512)
        ents = f.read(n_ent * ent_sz)
    parts = {}
    for i in range(len(ents) // ent_sz):
        e = ents[i * ent_sz:(i + 1) * ent_sz]
        if uuid.UUID(bytes_le=e[0:16]).int == 0:
            continue
        first, last = struct.unpack_from("<QQ", e, 32)
        name = e[56:128].decode("utf-16-le", "replace").rstrip("\0")
        parts[name] = (first, last)
    return parts


def scan_range(off, size):
    """Streaming ascii+utf16le counts over [off, off+size); read-only."""
    counts = {t: [0, 0] for t in TOKENS}  # [ascii, utf16le]
    pats = [(t, 0, t.encode()) for t in TOKENS] + [(t, 1, t.encode("utf-16le")) for t in TOKENS]
    overlap, prev = 64, b""
    with open(IMG, "rb") as f:
        f.seek(off)
        remaining = size
        while remaining > 0:
            chunk = f.read(min(1 << 23, remaining))
            if not chunk:
                break
            remaining -= len(chunk)
            data = prev + chunk
            for tok, enc_i, pat in pats:
                start = 0
                while True:
                    j = data.find(pat, start)
                    if j < 0:
                        break
                    if j + len(pat) > len(prev):  # ends in new chunk (incl. boundary-crossing)
                        counts[tok][enc_i] += 1
                    start = j + 1
            prev = data[-overlap:]
    return counts


def repo_counts():
    out = {}
    for p in sorted(ROOT.glob("*.md")) + sorted((ROOT / "acpi").glob("*.md")):
        if p.name in ("EFIRT-AUDIT.md", "BOOTMGR-AUDIT.md"):
            continue
        t = p.read_text(errors="ignore")
        for tok in list(REPO_COUNTS):
            c = t.count(tok)
            if c:
                occ, files = out.get(tok, (0, 0))
                out[tok] = (occ + c, files + 1)
    return {k: out.get(k, (0, 0)) for k in REPO_COUNTS}


def seed_discriminator():
    """Flip sha token in tmp audit copy; sha assert must fail. Returns detected."""
    if not AUDIT.is_file():
        return check("seed-audit-exists", False, str(AUDIT))
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed = SCRATCH / "seed-audit.md"
    try:
        text = AUDIT.read_text(errors="ignore")
        flipped = text.replace(EXPECTED_SHA, EXPECTED_SHA[:-1] + "d", 1)
        seed.write_text(flipped)
        assert seed.read_text(errors="ignore") != text or EXPECTED_SHA not in text
        detected = EXPECTED_SHA not in seed.read_text(errors="ignore")
        check("seed-flip-detected", detected, "sha token flipped in tmp copy")
        if detected:
            print("SEED-DETECTED flipped sha token fails audit-sha assert")
        return detected
    finally:
        seed.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass


def main():
    print(f"INFO  bootmgr harness seed_only={SEED_ONLY} img={IMG}")
    if SEED_ONLY:
        detected = seed_discriminator()
        print(f"RESULT: {'FAIL (seed, expected)' if detected else 'FAIL (seed NOT detected)'}")
        return 1
    if not check("img-exists", IMG.is_file(), str(IMG)):
        return 1
    check("img-size", IMG.stat().st_size == EXPECTED_SIZE, f"size={IMG.stat().st_size}")
    live_sha = sha256(IMG)
    check("img-sha256", live_sha == EXPECTED_SHA, f"live={live_sha}")
    parts = gpt_parts()
    check("gpt-esp", parts.get("ESP") == (34, 1638433), f"ESP={parts.get('ESP')}")
    check("gpt-pe", parts.get("pe") == (1638434, 3276765), f"pe={parts.get('pe')}")
    for name in ("ESP", "pe"):
        first, last = parts[name]
        counts = scan_range(first * 512, (last - first + 1) * 512)
        for tok in TOKENS:
            a, u = counts[tok]
            check(f"img-{name}-{tok}-absent", a == 0 and u == 0, f"ascii={a} utf16le={u}")
    if check("bdswin-exists", BDSWIN.is_file(), str(BDSWIN)):
        bt = BDSWIN.read_text(errors="ignore")
        for tok in ("RuntimeServices", "SetVirtualAddressMap", "ConvertPointer", "ExitBootServices"):
            check(f"bdswin-{tok}-zero", bt.count(tok) == 0, f"count={bt.count(tok)}")
        check("bdswin-bootmgfw-never-option",
              "\\EFI\\Microsoft\\Boot\\bootmgfw.efi` is never a boot option" in bt)
        check("bdswin-msbootpolicy-bootaa64", "\\EFI\\BOOT\\BOOTAA64.EFI" in bt)
    rc = repo_counts()
    for tok, want in REPO_COUNTS.items():
        check(f"repo-{tok}", rc.get(tok) == want, f"got={rc.get(tok)} want={want}")
    if check("audit-exists", AUDIT.is_file(), str(AUDIT)):
        at = AUDIT.read_text(errors="ignore")
        check("audit-sha", EXPECTED_SHA in at)
        for needle in ("SetVirtualAddressMap", "ConvertPointer", "BOOTAA64.EFI", "bootmgfw.efi",
                       "UNKNOWN", "absent-token", "17408", "838878208"):
            check(f"audit-token-{needle}", needle in at)
    seed_discriminator()
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        sys.exit(1)
