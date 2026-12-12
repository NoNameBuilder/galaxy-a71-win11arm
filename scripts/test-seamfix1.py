#!/usr/bin/env python3
"""SEAMFIX1 harness (stdlib): live chain seg1-3 in scratch.

Seg1 prodimg --execute rc0 -> GPT has NO pe, userdata covers future pe
region, windows slice sha256 == ISO sha256 (5242880 = slice-verify
window, raw ISO bytes copy only, userdata zeroed spot-check).
Seg2 deploy-winpe-pe --execute rc0 -> pe created, userdata shrunk
exactly by 1638332 sectors.
Seg3 push-winpe-contents --execute (synthetic pe-image) -> slice sha
match, sentinels clean, windows unchanged.
Plus: dry-run plan rc0 (pe created later by deploy), oversize /
ISO==out / no-force refusals rc1, bad-arg rc1 (FUZZFIX8 _Parser, not rc2).
--seed flips prodimg sha token in a tmp copy of SEAMFIX1-AUDIT.md ->
FAIL rc1. Scratch tmp/phase-seamfix1/ self-cleans; post-cleanup PASS.
"""
import hashlib, re, shutil, struct, subprocess, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
SCRATCH = ROOT / "tmp" / "phase-seamfix1"
PRODIMG = SCRIPTS / "make-production-image.py"
DEPLOY = SCRIPTS / "deploy-winpe-pe.py"
PUSH = SCRIPTS / "push-winpe-contents.py"
AUDIT = ROOT / "SEAMFIX1-AUDIT.md"
ISO_BYTES = 5242880
PE_IMAGE_BYTES = 65536
ESP_SECTORS, WIN_SECTORS, PE_SECTORS, MIN_UD = 1048576, 10240, 1638332, 2048
TOTAL_SECTORS = 34 + ESP_SECTORS + WIN_SECTORS + PE_SECTORS + MIN_UD + 34
TOTAL_BYTES = TOTAL_SECTORS * 512  # 1382023168
TOKENS = ["5242880", "slice-verify", "push-winpe-contents.py",
          "raw ISO bytes copy only", "zeroed"]
FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS; CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""), flush=True)
    if not ok: FAILS.append(name)
    return ok


def run(args):
    exe = shutil.which("nice")
    cmd = ([exe, "-n", "10"] if exe else []) + [sys.executable] + [str(a) for a in args]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60, cwd=ROOT)
    for ln in (r.stdout + r.stderr).splitlines(): print("  | " + ln, flush=True)
    return r


def sha_file(p, off=0, n=None):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        f.seek(off); left = n
        while left is None or left > 0:
            c = f.read(1 << 20 if left is None else min(1 << 20, left))
            if not c: break
            h.update(c)
            if left is not None: left -= len(c)
    return h.hexdigest()


def script_sha():
    return hashlib.sha256(PRODIMG.read_bytes()).hexdigest()


def bad_tokens(text):
    bad = [t for t in TOKENS if t not in text]
    if script_sha() not in text: bad.append("script-sha256")
    return bad


def gpt_parse(img):
    with open(img, "rb") as f:
        assert f.read(512)[510:512] == b"\x55\xaa", "PMBR"
        f.seek(512); hdr = f.read(512)
        assert hdr[:8] == b"EFI PART", "GPT sig"
        hsize = struct.unpack_from("<I", hdr, 12)[0]
        hcrc = struct.unpack_from("<I", hdr, 16)[0]
        assert zlib.crc32(hdr[:16] + b"\0\0\0\0" + hdr[20:hsize]) & 0xFFFFFFFF == hcrc, "hdr crc"
        ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", hdr, 72)
        f.seek(ent_lba * 512); ents = f.read(n_ent * ent_sz)
        assert zlib.crc32(ents) & 0xFFFFFFFF == ent_crc, "ent crc"
    out = []
    for i in range(n_ent):
        e = ents[i * ent_sz:(i + 1) * ent_sz]
        if e[:16] == b"\0" * 16: continue
        first, last = struct.unpack_from("<QQ", e, 32)
        name = e[56:128].decode("utf-16-le").rstrip("\0")
        out.append((name, first, last))
    return out


def write_pattern(p, size, pat):
    block = (pat * ((1 << 20) // len(pat) + 1))[:1 << 20]
    with open(p, "wb") as f:
        left = size
        while left > 0:
            n = min(left, len(block)); f.write(block[:n]); left -= n


def seed_mode():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    text = AUDIT.read_text(); sha = script_sha()
    flipped = ("0" if sha[0] != "0" else "1") + sha[1:]
    tmp = SCRATCH / "audit-seed.md"
    tmp.write_text(text.replace(sha, flipped))
    bad = bad_tokens(tmp.read_text())
    check("seed-token-flip-detected", bool(bad), f"bad={bad}")
    print("OVERALL FAIL (seed expected-fail run)")
    shutil.rmtree(SCRATCH, ignore_errors=True)
    return 1


def main():
    if "--seed" in sys.argv[1:]: return seed_mode()
    shutil.rmtree(SCRATCH, ignore_errors=True)
    SCRATCH.mkdir(parents=True)
    try:
        iso, img, pe_img = SCRATCH / "synth.iso", SCRATCH / "prod.img", SCRATCH / "pe-synth.bin"
        write_pattern(iso, ISO_BYTES, b"SEAMFIX1-SYNTH-ISO\x00")
        write_pattern(pe_img, PE_IMAGE_BYTES, b"SEAMFIX1-SYNTHETIC-PE\x00")
        iso_sha = sha_file(iso)
        check("synthetic-iso-size", iso.stat().st_size == ISO_BYTES, iso_sha[:12])

        # FUZZFIX8 surface: bad arg -> rc1 not rc2, no traceback
        r = run([PRODIMG, "--out", img, "--bogus-flag"])
        check("bad-arg-rc1-not-rc2", r.returncode == 1 and "Traceback" not in (r.stdout + r.stderr), f"rc={r.returncode}")

        # Dry-run plan rc0, pe created later stated, nothing written
        r = run([PRODIMG, "--iso", iso, "--out", img, "--allow-small-iso", "--dry-run",
                 "--size-bytes", TOTAL_BYTES])
        check("dryrun-plan-rc0-no-out", r.returncode == 0 and not img.exists(), f"rc={r.returncode}")
        check("dryrun-plan-pe-later-by-deploy", "deploy-winpe-pe.py" in r.stdout and "created later" in r.stdout)
        check("dryrun-plan-no-pe-entry-line", not re.search(r"PLAN pe LBA", r.stdout))
        check("dryrun-min-total-unchanged", f"minimum_total_bytes={TOTAL_BYTES}" in r.stdout, "")

        # Oversize ISO refusal (6 MiB ISO vs 5 MiB windows capacity)
        iso6 = SCRATCH / "big.iso"; write_pattern(iso6, ISO_BYTES + 1048576, b"SEAMFIX1-BIG\x00")
        r = run([PRODIMG, "--iso", iso6, "--out", img, "--allow-small-iso", "--execute",
                 "--windows-bytes", ISO_BYTES])
        check("oversize-refusal-rc1-no-out", r.returncode == 1 and not img.exists()
              and "exceeds Windows partition capacity" in r.stdout, f"rc={r.returncode}")

        # ISO == out refusal
        r = run([PRODIMG, "--iso", iso, "--out", iso, "--allow-small-iso", "--execute"])
        check("iso-eq-out-refusal-rc1", r.returncode == 1 and sha_file(iso) == iso_sha, f"rc={r.returncode}")

        # SEG1: prodimg --execute
        r = run([PRODIMG, "--iso", iso, "--out", img, "--allow-small-iso", "--execute",
                 "--size-bytes", TOTAL_BYTES])
        check("seg1-prodimg-rc0", r.returncode == 0, f"rc={r.returncode}")
        check("seg1-payload-line", f"sha256={iso_sha}" in r.stdout and "slice-verify=OK" in r.stdout)
        check("seg1-size", img.exists() and img.stat().st_size == TOTAL_BYTES)
        parts = gpt_parse(img)
        names = [p[0] for p in parts]
        check("seg1-no-pe-entry", "pe" not in names and names == ["ESP", "Windows", "userdata"], f"{parts}")
        exp1 = [("ESP", 34, 1048609), ("Windows", 1048610, 1058849), ("userdata", 1058850, 2699229)]
        check("seg1-gpt-geometry", parts == exp1, f"{parts}")
        ud = parts[2]
        check("seg1-userdata-covers-future-pe", (ud[2] - ud[1] + 1) == PE_SECTORS + MIN_UD,
              f"sectors={ud[2]-ud[1]+1}")
        win_off = parts[1][1] * 512
        check("seg1-windows-slice-sha-eq-iso", sha_file(img, win_off, ISO_BYTES) == iso_sha)
        with open(img, "rb") as f:
            f.seek(34 * 512); esp_head = f.read(64)
            f.seek(ud[1] * 512); ud_head = f.read(512)
        check("seg1-esp-marker", esp_head.startswith(b"A71PRODIMG1 PLACEHOLDER partition=ESP"))
        check("seg1-future-pe-region-zeroed-spot", ud_head == b"\0" * 512)

        # No-force refusal on existing out (unchanged image)
        before = sha_file(img, win_off, ISO_BYTES)
        r = run([PRODIMG, "--iso", iso, "--out", img, "--allow-small-iso", "--execute"])
        check("no-force-refusal-rc1", r.returncode == 1 and "already exists" in r.stdout
              and sha_file(img, win_off, ISO_BYTES) == before, f"rc={r.returncode}")

        # SEG2: deploy creates pe
        r = run([DEPLOY, img, "--execute"])
        check("seg2-deploy-rc0", r.returncode == 0, f"rc={r.returncode}")
        parts2 = gpt_parse(img)
        exp2 = [("ESP", 34, 1048609), ("Windows", 1048610, 1058849),
                ("userdata", 1058850, 1060897), ("pe", 1060898, 2699229)]
        check("seg2-gpt-geometry-pe-created", parts2 == exp2, f"{parts2}")
        pe = [p for p in parts2 if p[0] == "pe"][0]; ud2 = [p for p in parts2 if p[0] == "userdata"][0]
        check("seg2-pe-sectors-1638332-bytes-838825984", (pe[2] - pe[1] + 1) == PE_SECTORS
              and (pe[2] - pe[1] + 1) * 512 == 838825984, f"{pe}")
        check("seg2-userdata-shrunk-exactly", (ud[2] - ud2[2]) == PE_SECTORS and (ud2[2] - ud2[1] + 1) == MIN_UD,
              f"shrink={ud[2]-ud2[2]}")
        check("seg2-bak-gpt-written", Path(str(img) + ".bak-gpt").exists())

        # SEG3: sentinels + push
        pe_off = pe[1] * 512
        marks = {"esp_tail": parts2[0][2] * 512, "userdata_first": ud2[1] * 512,
                 "pe_after_write": pe_off + PE_IMAGE_BYTES, "pe_tail": pe[2] * 512}
        sent = {}
        with open(img, "r+b") as f:
            for k, off in marks.items():
                v = f"SEAMFIX1-SENTINEL-{k}\x00".encode().ljust(40, b"\x00")[:40]
                f.seek(off); f.write(v); sent[k] = (off, v)
        r = run([PUSH, img, "--pe-image", pe_img, "--execute"])
        check("seg3-push-rc0", r.returncode == 0, f"rc={r.returncode}")
        check("seg3-pe-slice-sha-match", sha_file(img, pe_off, PE_IMAGE_BYTES) == sha_file(pe_img))
        check("seg3-windows-unchanged", sha_file(img, win_off, ISO_BYTES) == iso_sha)
        clean = True
        with open(img, "rb") as f:
            for k, (off, v) in sent.items():
                f.seek(off)
                if f.read(len(v)) != v: clean = False
        check("seg3-sentinels-clean", clean)

        bad = bad_tokens(AUDIT.read_text() if AUDIT.exists() else "")
        check("audit-tokens", not bad, f"bad={bad}")
        tampered = (AUDIT.read_text() if AUDIT.exists() else "").replace(script_sha(), "0" * 64)
        check("audit-token-seed-detects-flip", bool(bad_tokens(tampered)))
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        check("cleanup-scratch-absent", not SCRATCH.exists(), str(SCRATCH))
    print(f"CHECKS {CHECKS} FAILURES {len(FAILS)} {FAILS}")
    print("OVERALL", "FAIL" if FAILS else "PASS", f"({len(FAILS)} fail)")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
