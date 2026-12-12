"""PRODPAYLOAD1 harness (stdlib), SEAMFIX1-updated: live payload-copy tests.

Prodimg now creates NO pe entry (userdata covers the future pe region;
pe created later by deploy-winpe-pe.py). Runs make-production-image.py
--execute on a deterministic 5 MiB synthetic ISO in
tmp/phase-prodimg-payload/test/ (small/minimum layout via
--allow-small-iso; the >500MiB floor refusal is also checked),
independently re-parses the GPT, verifies NO pe + userdata covers pe
region, windows-slice sha256 == source ISO sha256, sentinel bytes outside
the windows slice (ESP marker, userdata zeroed incl future pe region,
PMBR/GPT CRCs), dry-run writes nothing, oversize-ISO and ISO==out refusals
rc1 with outputs untouched, out-exists-no-force rc1, and audit-token
checks (incl. current script sha256 token in SEAMFIX1-AUDIT.md).
--seed flips the sha token in a tmp copy of the audit -> FAIL rc1.
Scratch self-cleans; post-cleanup rerun PASS.
"""
import hashlib
import re
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "make-production-image.py"
AUDIT = ROOT / "SEAMFIX1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-prodimg-payload" / "test"
ISO_SIZE = 5242880
ISO6_SIZE = 6291456
ESP_SECTORS, PE_SECTORS, MIN_UD, TAIL = 1048576, 1638332, 2048, 34
WIN_SECTORS = ISO_SIZE // 512
MIN_SECTORS = 34 + ESP_SECTORS + WIN_SECTORS + PE_SECTORS + MIN_UD + TAIL
MIN_BYTES = MIN_SECTORS * 512
TOKENS = ["5242880", "slice-verify", "push-winpe-contents.py",
          "raw ISO bytes copy only", "zeroed"]
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def sha_file(p, offset=0, n=None):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        f.seek(offset)
        left = n
        while left is None or left > 0:
            chunk = f.read(1 << 20 if left is None else min(1 << 20, left))
            if not chunk:
                break
            h.update(chunk)
            if left is not None:
                left -= len(chunk)
    return h.hexdigest()


def sha_zero(n):
    h = hashlib.sha256()
    z = b"\0" * (1 << 20)
    while n:
        k = min(n, len(z))
        h.update(z[:k])
        n -= k
    return h.hexdigest()


def mkiso(p, size):
    block = bytes(((i * 31 + (i >> 8) * 7 + 13) & 0xFF) for i in range(65536))
    with open(p, "wb") as f:
        left = size
        while left:
            k = min(left, len(block))
            f.write(block[:k])
            left -= k


def run_tool(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=ROOT,
                       capture_output=True, text=True, timeout=55)
    return r.returncode, r.stdout + r.stderr


def script_sha():
    return hashlib.sha256(SCRIPT.read_bytes()).hexdigest()


def bad_tokens(text):
    bad = [t for t in TOKENS if t not in text]
    if script_sha() not in text:
        bad.append("script-sha256")
    return bad


def gpt_parse(img, total_sectors):
    """Independent GPT re-parse: header/entries CRC + name/first/last."""
    with open(img, "rb") as f:
        pmbr = f.read(512)
        assert pmbr[510:512] == b"\x55\xaa", "PMBR sig"
        f.seek(512)
        hdr = f.read(512)
        assert hdr[:8] == b"EFI PART", "GPT sig"
        hsize = struct.unpack_from("<I", hdr, 12)[0]
        hcrc = struct.unpack_from("<I", hdr, 16)[0]
        zeroed = hdr[:16] + b"\0\0\0\0" + hdr[20:hsize]
        assert zlib.crc32(zeroed) & 0xFFFFFFFF == hcrc, "header crc"
        cur, bak, first_u, last_u = struct.unpack_from("<QQQQ", hdr, 24)
        ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", hdr, 72)
        assert cur == 1 and bak == total_sectors - 1 and first_u == 34 \
            and last_u == total_sectors - 34, "header LBAs"
        f.seek(ent_lba * 512)
        ents = f.read(n_ent * ent_sz)
        assert zlib.crc32(ents) & 0xFFFFFFFF == ent_crc, "entries crc"
        out = []
        for i in range(n_ent):
            e = ents[i * ent_sz:(i + 1) * ent_sz]
            if e[:16] == b"\0" * 16:
                continue
            first, last = struct.unpack_from("<QQ", e, 32)
            name = e[56:128].decode("utf-16-le").rstrip("\0")
            out.append((name, first, last))
    return out


def seed_mode():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    text = AUDIT.read_text()
    sha = script_sha()
    flipped = ("0" if sha[0] != "0" else "1") + sha[1:]
    tmp = SCRATCH / "audit-seed.md"
    tmp.write_text(text.replace(sha, flipped))
    bad = bad_tokens(tmp.read_text())
    check("seed-token-flip-detected", bool(bad), f"bad={bad}")
    print("OVERALL FAIL (seed expected-fail run)")
    return 1


def main():
    if "--seed" in sys.argv[1:]:
        return seed_mode()
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        iso, iso6 = SCRATCH / "test.iso", SCRATCH / "test6.iso"
        out = SCRATCH / "out.img"
        mkiso(iso, ISO_SIZE)
        mkiso(iso6, ISO6_SIZE)
        iso_sha = sha_file(iso)
        check("synthetic-iso-size", iso.stat().st_size == ISO_SIZE, iso_sha[:12])

        rc, txt = run_tool("--iso", str(iso), "--out", str(out), "--execute")
        check("small-iso-floor-refusal", rc == 1 and not out.exists(),
              f"rc={rc} {'below minimum' in txt}")

        rc, txt = run_tool("--iso", str(iso), "--out", str(out), "--dry-run",
                           "--allow-small-iso")
        check("dryrun-plan-only", rc == 0 and not out.exists()
              and f"minimum_total_bytes={MIN_BYTES}" in txt, f"rc={rc}")
        sentinel = SCRATCH / "sentinel.bin"
        sentinel.write_bytes(b"SENTINEL" * 128)
        s_sha = sha_file(sentinel)
        rc, txt = run_tool("--iso", str(iso), "--out", str(sentinel), "--dry-run",
                           "--allow-small-iso", "--force")
        check("dryrun-out-unchanged", rc == 0 and sha_file(sentinel) == s_sha, f"rc={rc}")

        rc, txt = run_tool("--iso", str(iso), "--out", str(out), "--allow-small-iso",
                           "--execute", "--size-bytes", str(MIN_BYTES))
        plan = {m.group(1): (int(m.group(2)), int(m.group(3)))
                for m in re.finditer(r"PLAN (\S+) LBA \[(\d+),(\d+)\]", txt)}
        check("execute-rc0", rc == 0, f"rc={rc}")
        check("execute-payload-line", f"sha256={iso_sha}" in txt and "slice-verify=OK" in txt, "")
        check("execute-size", out.exists() and out.stat().st_size == MIN_BYTES, "")

        parts = gpt_parse(out, MIN_SECTORS)
        want = [(n, plan[n][0], plan[n][1]) for n in ("ESP", "Windows", "userdata")]
        check("gpt-reparse-matches-plan", parts == want, f"{parts}")
        check("no-pe-entry", "pe" not in [p[0] for p in parts] and "pe" not in plan,
              f"names={[p[0] for p in parts]}")
        # userdata covers future pe region: at minimum size its sectors ==
        # PE_SECTORS + MIN_UD and it starts right after Windows.
        ud_sectors = plan["userdata"][1] - plan["userdata"][0] + 1
        check("userdata-covers-future-pe-region",
              ud_sectors == PE_SECTORS + MIN_UD
              and plan["userdata"][0] == plan["Windows"][1] + 1
              and "deploy-winpe-pe.py" in txt and "created later" in txt, f"ud_sectors={ud_sectors}")

        win_off = plan["Windows"][0] * 512
        slice_sha = sha_file(out, win_off, ISO_SIZE)
        check("windows-slice-sha-eq-source", slice_sha == iso_sha,
              f"slice={slice_sha[:12]} src={iso_sha[:12]}")

        with open(out, "rb") as f:
            f.seek(34 * 512)
            esp_head = f.read(64)
        check("esp-marker-kept", esp_head.startswith(b"A71PRODIMG1 PLACEHOLDER partition=ESP"), "")
        ud_off = plan["userdata"][0] * 512
        ud_bytes = ud_sectors * 512
        check("userdata-slice-zeroed-incl-future-pe",
              sha_file(out, ud_off, ud_bytes) == sha_zero(ud_bytes), f"bytes={ud_bytes}")

        before = (out.stat().st_size, slice_sha)
        rc, txt = run_tool("--iso", str(iso), "--out", str(out), "--allow-small-iso", "--execute")
        check("out-exists-no-force-refusal", rc == 1 and "already exists" in txt
              and (out.stat().st_size, sha_file(out, win_off, ISO_SIZE)) == before, f"rc={rc}")

        over = SCRATCH / "over.img"
        rc, txt = run_tool("--iso", str(iso6), "--out", str(over), "--allow-small-iso",
                           "--execute", "--windows-bytes", str(ISO_SIZE))
        check("oversize-iso-refusal", rc == 1 and not over.exists()
              and "exceeds Windows partition capacity" in txt, f"rc={rc}")
        rc, txt = run_tool("--iso", str(iso6), "--out", str(sentinel), "--allow-small-iso",
                           "--execute", "--windows-bytes", str(ISO_SIZE), "--force")
        check("oversize-out-untouched", rc == 1 and sha_file(sentinel) == s_sha, f"rc={rc}")

        rc, txt = run_tool("--iso", str(iso), "--out", str(iso), "--allow-small-iso", "--execute")
        check("iso-eq-out-refusal", rc == 1 and sha_file(iso) == iso_sha, f"rc={rc}")

        audit_text = AUDIT.read_text() if AUDIT.exists() else ""
        bad = bad_tokens(audit_text)
        check("audit-tokens", not bad, f"bad={bad}")
        tampered = audit_text.replace(script_sha(), "0" * 64)
        check("audit-token-seed-detects-flip", bool(bad_tokens(tampered)), "")
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
