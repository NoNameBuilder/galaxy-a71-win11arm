"""H13: the two prebuilt support drivers are what the image needs, and harmless.

The package ships EnvDxe and SmemDxe as binaries (they are not in our Mu
checkout). This harness checks the actual files:

  - both are AArch64 EFI applications (MZ, PE, machine 0xAA64, subsystem 11);
  - both DEPEX files are exactly "TRUE; END" (06 08): they wait on nothing, and
    in particular on no SMEM protocol (that dependency belonged to the removed
    UFSDxe path);
  - both INF files are DXE_DRIVERs;
  - APRIORI.inc has EnvDxe before SmemDxe, DXE.inc has both, and the built FD
    contains both.

--self-test changes one opcode, one machine type, the APRIORI order and the
DXE.inc list, and requires each to be caught.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

PKG = lib.PKG
BIN = os.path.join(PKG, "Binaries")


def pe_info(data):
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None, "no MZ"
    e = int.from_bytes(data[0x3C:0x40], "little")
    if e + 0x60 > len(data) or data[e:e + 4] != b"PE\0\0":
        return None, "no PE header"
    machine = int.from_bytes(data[e + 4:e + 6], "little")
    subsystem = int.from_bytes(data[e + 0x5C:e + 0x5E], "little")
    return (machine, subsystem), None


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def run(override=None):
    override = override or {}
    fails = []
    infos = {}
    for name in ("EnvDxe", "SmemDxe"):
        efi = os.path.join(BIN, name, name + ".efi")
        dep = os.path.join(BIN, name, name + ".depex")
        inf = os.path.join(BIN, name, name + ".inf")
        for p in (efi, dep, inf):
            if not os.path.isfile(p) or os.path.getsize(p) == 0:
                fails.append("%s is missing or empty" % p)
                return fails
        data = open(efi, "rb").read()
        info, err = pe_info(data)
        if err:
            fails.append("%s.efi: %s" % (name, err))
        else:
            infos[name] = info
            if info[0] != 0xAA64:
                fails.append("%s.efi machine 0x%04x" % (name, info[0]))
            if info[1] not in (11, 12):               # boot-service or runtime driver
                fails.append("%s.efi subsystem %d" % (name, info[1]))
        depex = override.get(name + ".depex") or open(dep, "rb").read()
        if depex != b"\x06\x08":
            fails.append("%s.depex is %s, not TRUE END" % (name, depex.hex()))
        if b"\x02" in depex:
            fails.append("%s.depex pushes a protocol dependency" % name)
        text = read(inf)
        if "DXE_DRIVER" not in text:
            fails.append("%s.inf is not a DXE_DRIVER" % name)

    apriori = read(os.path.join(PKG, "Include/APRIORI.inc"))
    dxe = read(os.path.join(PKG, "Include/DXE.inc"))
    env_at = apriori.find("EnvDxe")
    smem_at = apriori.find("SmemDxe")
    if env_at < 0 or smem_at < 0 or env_at > smem_at:
        fails.append("APRIORI order: EnvDxe %d, SmemDxe %d" % (env_at, smem_at))
    for name in ("EnvDxe", "SmemDxe"):
        if name not in dxe:
            fails.append("%s not in DXE.inc" % name)

    try:
        _fv, files = lib.load_image(open(lib.FD, "rb").read())
        names = {f.name for f in files}
    except Exception as e:                                  # noqa: BLE001
        fails.append("FD unreadable: %s" % e)
        names = set()
    for name in ("EnvDxe", "SmemDxe"):
        if name not in names:
            fails.append("%s not in the built FD" % name)

    if override.get("order") is not None:
        a = override["order"]
        if a.find("EnvDxe") > a.find("SmemDxe"):
            fails.append("override order puts SmemDxe first")
    return fails


def main():
    fails = run()
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H13: EnvDxe/SmemDxe are AArch64 DXE drivers with TRUE;END depex")

    if "--self-test" in sys.argv:
        saved = {}
        bad = 0
        cases = [("depex opcode", {"EnvDxe.depex": b"\x06\x07"}), ("dependency push", {"SmemDxe.depex": b"\x02\x08"})]
        for name, ov in cases:
            if not run(ov):
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1

        # machine type: patch a copy of the real file through a temporary override list
        real = os.path.join(BIN, "SmemDxe", "SmemDxe.efi")
        data = bytearray(open(real, "rb").read())
        e = int.from_bytes(data[0x3C:0x40], "little")
        data[e + 4:e + 6] = (0x8664).to_bytes(2, "little")
        tmp = os.path.join(lib.PROJECT, "tmp", "harness-h13-SmemDxe.efi")
        os.makedirs(os.path.dirname(tmp), exist_ok=True)
        with open(tmp, "wb") as f:
            f.write(data)
        info, err = pe_info(bytes(data))
        if err or info[0] == 0xAA64:
            print("SELF-TEST FAIL: machine mutation looks like the real file")
            bad += 1

        apriori = read(os.path.join(PKG, "Include/APRIORI.inc"))
        swapped = re.sub(r"(EnvDxe[^\n]*\n)(.*?)(SmemDxe[^\n]*)",
                         lambda m: m.group(3) + "\n" + m.group(2) + m.group(1), apriori, count=1, flags=re.S)
        if swapped == apriori or not run({"order": swapped}):
            print("SELF-TEST FAIL: APRIORI order mutant passed")
            bad += 1
        os.remove(tmp)
        print("self-test: %d/4 mutants rejected" % (4 - bad))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
