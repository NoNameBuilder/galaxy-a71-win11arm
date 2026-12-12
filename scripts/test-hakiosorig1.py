#!/usr/bin/env python3
"""HAKIOSORIG1 harness (stdlib). Post-cleanup: audit pins + out img + embedded FD."""
import hashlib
import pathlib
import struct
import sys
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "HAKIOSORIG1-AUDIT.md"
IMG = ROOT / "out" / "Mu-hakios-orig.img"
SCRATCH = ROOT / "tmp" / "phase-hakiosorig1"

HAKIOS_SHA = "85f10e23b8185adf854df78f63a721a0012b6240"
FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
FD_SIZE = 3145728
IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
IMG_SIZE = 1488896
DTB_SHA = "451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def embedded_fd(img_bytes):
    assert img_bytes[:8] == b"ANDROID!", "bad magic"
    ks, _ka, _rs, _ra, _ss, _sa, _ta, ps, hv = struct.unpack_from("<9I", img_bytes, 8)
    assert hv == 1 and ps > 0, f"header v{hv} page {ps}"
    d = zlib.decompressobj(31)
    plain = d.decompress(img_bytes[ps:ps + ks])
    assert len(plain) == 464 + FD_SIZE, f"plain {len(plain)}"
    return plain[:464], plain[464:]


def check(img_path):
    audit = AUDIT.read_text()
    for tok in (HAKIOS_SHA, FD_SHA, IMG_SHA, DTB_SHA, "HAKIOSORIG1-PACK-PASS",
                "descriptor_count=71", "67108864", "Mu-hakios-orig.img",
                "cfb93724a06ff86ff5ba971413368a7809ee42a5"):
        assert tok in audit, f"audit missing token {tok}"
    assert "no-UniXNU" in audit or "No-UniXNU" in audit
    data = img_path.read_bytes()
    assert len(data) == IMG_SIZE, f"img size {len(data)} != {IMG_SIZE}"
    assert sha(data) == IMG_SHA, "img sha mismatch"
    shim, emb = embedded_fd(data)
    assert len(emb) == FD_SIZE and sha(emb) == FD_SHA, "embedded FD sha mismatch"


def main():
    if "--seed" in sys.argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed.img"
        data = bytearray(IMG.read_bytes())
        # flip one byte inside the compressed FD region (past header page)
        data[4096] ^= 0xFF
        seed.write_bytes(bytes(data))
        try:
            check(seed)
        except AssertionError as e:
            print(f"SEED FAIL (expected): {e}")
            seed.unlink()
            print("seed copy removed; production img untouched")
            return 1
        seed.unlink()
        print("SEED UNEXPECTED PASS")
        return 1
    check(IMG)
    print(f"PASS hakios={HAKIOS_SHA[:8]} img={IMG_SIZE} sha={IMG_SHA} embedded_fd={FD_SHA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
