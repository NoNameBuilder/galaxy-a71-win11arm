#!/usr/bin/env python3
"""TOUCHVENDOR harness (stdlib only).

Live: vendor/drivers/fingertips556a/ trio exact names, sizes, sha256,
.sys PE Machine=0xAA64 via struct, .cat presence/PKCS7 head,
INF decoded HardwareID line ACPI\\STFT556A verbatim (+ key tokens).
--seed: byte-flip a tmp copy of staged .sys under
tmp/phase-touchvendor/; sha assert must FAIL (exit 1).
Post-cleanup: same live checks vs staged vendor tree only (no clone).
"""
import hashlib
import pathlib
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STAGED = ROOT / "vendor/drivers/fingertips556a"
SCRATCH = ROOT / "tmp/phase-touchvendor"
AUDIT = ROOT / "TOUCHVENDOR-AUDIT.md"
COMMIT = "da4c28f26ea886c66691537d0c432cd2377d2309"
TRIO = {
    "FingerTipS556A.inf": (4968, "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"),
    "FingerTipS556A.sys": (36400, "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"),
    "fingertips556a.cat": (11887, "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052"),
}
failures = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def pe_machine(b):
    if b[:2] != b"MZ":
        return None
    off = struct.unpack_from("<I", b, 0x3C)[0]
    if b[off:off + 4] != b"PE\x00\x00":
        return None
    return struct.unpack_from("<H", b, off + 4)[0]


def decode_inf(raw):
    return raw.decode("utf-16") if raw[:2] == b"\xff\xfe" else raw.decode("utf-8", errors="ignore")


def trio_check(base, label):
    check(f"{label} dir exists", base.is_dir(), str(base))
    if not base.is_dir():
        return
    names = sorted(p.name for p in base.iterdir() if p.is_file())
    check(f"{label} exactly trio (exact case)", names == sorted(TRIO), str(names))
    for name, (size, sha) in TRIO.items():
        p = base / name
        if not p.is_file():
            check(f"{label} {name} present", False)
            continue
        b = p.read_bytes()
        check(f"{label} {name} size+sha256", p.stat().st_size == size and sha256(b) == sha,
              f"size={len(b)} sha256={sha256(b)}")
    sysp = base / "FingerTipS556A.sys"
    if sysp.is_file():
        check(f"{label} sys PE Machine == 0xAA64 (ARM64)", pe_machine(sysp.read_bytes()) == 0xAA64)
    catp = base / "fingertips556a.cat"
    if catp.is_file():
        b = catp.read_bytes()
        check(f"{label} cat present + PKCS7 head 3082", b[:2] == b"\x30\x82", b[:4].hex())
    infp = base / "FingerTipS556A.inf"
    if infp.is_file():
        raw = infp.read_bytes()
        text = decode_inf(raw)
        check(f"{label} inf UTF-16LE+BOM", raw[:2] == b"\xff\xfe")
        for tok in ("ACPI\\STFT556A", "%DeviceDesc% = FingerTipS556A, ACPI\\STFT556A",
                    "Class       = HIDClass", "CatalogFile = fingertips556a.cat",
                    "ServiceBinary = %13%\\FingerTipS556A.sys", "KmdfLibraryVersion = 1.15",
                    "DriverVer = 06/03/2025,13.26.59.980"):
            check(f"{label} inf token {tok!r}", tok in text)


def main():
    seed = "--seed" in sys.argv
    print(f"staged={STAGED} seed={seed}")
    if seed:
        src = STAGED / "FingerTipS556A.sys"
        check("seed source staged sys present", src.is_file())
        if src.is_file():
            SCRATCH.mkdir(parents=True, exist_ok=True)
            b = bytearray(src.read_bytes())
            b[128] ^= 0xFF  # byte flip in tmp staged copy only
            tmp = SCRATCH / "seed-FingerTipS556A.sys"
            tmp.write_bytes(bytes(b))
            exp = TRIO["FingerTipS556A.sys"][1]
            check("seed flip applied (tmp copy differs)", sha256(bytes(b)) != sha256(src.read_bytes()))
            check("seeded copy sha must match (expect FAIL)", sha256(tmp.read_bytes()) == exp,
                  sha256(tmp.read_bytes()))
            tmp.unlink(missing_ok=True)
    else:
        trio_check(STAGED, "staged")
        check("audit exists", AUDIT.is_file())
        if AUDIT.is_file():
            a = AUDIT.read_text(errors="ignore")
            for tok in (COMMIT, "FingerTipS556A.inf", "FingerTipS556A.sys",
                        "fingertips556a.cat", "0xAA64", "ACPI\\STFT556A",
                        TRIO["FingerTipS556A.inf"][1], TRIO["FingerTipS556A.sys"][1],
                        TRIO["fingertips556a.cat"][1]):
                check(f"audit token {tok[:40]!r}", tok in a)
        # in-memory seed detector: flipped staged bytes fail sha
        sysp = STAGED / "FingerTipS556A.sys"
        if sysp.is_file():
            b = bytearray(sysp.read_bytes()); b[128] ^= 0xFF
            check("seed detector (byte-flipped .sys fails sha)", sha256(bytes(b)) != TRIO["FingerTipS556A.sys"][1])
    print("failures:", len(failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
