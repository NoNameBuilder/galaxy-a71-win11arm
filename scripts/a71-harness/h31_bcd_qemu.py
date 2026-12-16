"""H31: the host-built Windows BCD boots in QEMU with -m 256M.

scripts/make-bcd.py turns the minimal Windows UEFI BCD template into the A71
BCD using the GPT disk GUID and the win / winpe partition GUIDs from the
device GPT dump.  The harness checks the bytes, then builds a QEMU disk with
the same GPT GUIDs and the same 4Kn-style layout and boots it under
qemu-system-aarch64 with exactly -m 256:

  * bootmgfw.efi from the ESP parses the BCD,
  * finds the `win` partition by its GPT unique GUID (the BCD device element),
  * loads \\Windows\\system32\\winload.efi from it and reaches the registry
    check ("config\\system" missing).

256 MiB is the memory cap: the guest must never be given more than 256 MiB.
Mutants (--self-test) that must fail to reach winload: the unpatched template,
a corrupted win GUID, and a missing winload.efi.
"""

import os
import re
import shutil
import struct
import subprocess
import sys
import uuid
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = "/home/signalss/galaxy-a71-win11arm"
MAKE_BCD = os.path.join(PROJ, "scripts", "make-bcd.py")
TEMPLATE = os.path.join(HERE, "fixtures", "BCDfresh")
GPT_DUMP = os.path.join(PROJ, "tmp", "gpt4k.bin")
ESP_TREE = os.path.join(PROJ, "tmp", "esp-tree")
INSTALL_ESD = os.path.join(PROJ, "tmp", "uup", "media", "install.esd")
SCRATCH = os.path.join(PROJ, "tmp", "h31-bcd")
QEMU = "qemu-system-aarch64"
AAVMF_CODE = "/usr/share/AAVMF/AAVMF_CODE.fd"
AAVMF_VARS = "/usr/share/AAVMF/AAVMF_VARS.fd"

sys.path.insert(0, HERE)
import lib

cs = lib.Checks()


def need(*paths):
    missing = [p for p in paths if not os.path.exists(p)]
    return missing


def parse_gpt_guids(path):
    d = open(path, "rb").read()
    hdr = d[4096:4096 + 92]
    if hdr[:8] != b"EFI PART":
        raise ValueError("no GPT header")
    disk = hdr[56:72]
    ent_lba, n, sz = struct.unpack_from("<QII", hdr, 72)
    ents = d[ent_lba * 4096:ent_lba * 4096 + n * sz]
    guids = {}
    for i in range(n):
        e = ents[i * sz:(i + 1) * sz]
        if len(e) < sz or e[:16] == b"\0" * 16:
            continue
        name = e[56:128].decode("utf-16le").rstrip("\0")
        guids[name] = e[16:32]
    return disk, guids


def run_make_bcd(out, template=TEMPLATE, gpt=GPT_DUMP):
    r = subprocess.run([sys.executable, MAKE_BCD, "--gpt", gpt,
                        "--template", template, "--out", out],
                       capture_output=True, text=True, timeout=30)
    return r.returncode, r.stdout + r.stderr


def mk_gpt_disk(path, disk_guid, esp_guid, win_guid,
                esp_first, esp_last, win_first, win_last,
                esp_raw, win_raw):
    LBA = 512
    total = win_last + 1 + 2048
    ents = bytearray(128 * 128)

    def ent(idx, tguid, uguid, f, l, name):
        e = (tguid.bytes_le + uguid.bytes_le + struct.pack("<QQQ", f, l, 0)
             + name.encode("utf-16le").ljust(72, b"\0"))
        ents[idx * 128:(idx + 1) * 128] = e

    esp_type = uuid.UUID("c12a7328-f81f-11d2-ba4b-00a0c93ec93b")
    win_type = uuid.UUID("ebd0a0a2-b9e5-4433-87c0-68b6b6b644a7")
    ent(0, esp_type, uuid.UUID(bytes_le=esp_guid), esp_first, esp_last, "winpe")
    ent(1, win_type, uuid.UUID(bytes_le=win_guid), win_first, win_last, "win")
    ents = bytes(ents)
    ecrc = zlib.crc32(ents) & 0xffffffff

    def hdr(cur, back, elba, first_usable, last_usable):
        h = bytearray(92)
        h[0:8] = b"EFI PART"
        struct.pack_into("<I", h, 8, 0x00010000)
        struct.pack_into("<I", h, 12, 92)
        struct.pack_into("<Q", h, 24, cur)
        struct.pack_into("<Q", h, 32, back)
        struct.pack_into("<Q", h, 40, first_usable)
        struct.pack_into("<Q", h, 48, last_usable)
        h[56:72] = disk_guid
        struct.pack_into("<Q", h, 72, elba)
        struct.pack_into("<I", h, 80, 128)
        struct.pack_into("<I", h, 84, 128)
        struct.pack_into("<I", h, 88, ecrc)
        struct.pack_into("<I", h, 16, zlib.crc32(h) & 0xffffffff)
        return bytes(h)

    with open(path, "wb") as f:
        f.truncate(total * LBA)
        mbr = bytearray(512)
        mbr[446] = 0
        mbr[447:450] = b"\x00\x02\x00"
        mbr[450] = 0xEE
        mbr[451:454] = b"\xff\xff\xff"
        struct.pack_into("<II", mbr, 454, 1, min(total - 1, 0xffffffff))
        struct.pack_into("<H", mbr, 510, 0xAA55)
        f.seek(0)
        f.write(mbr)
        f.seek(LBA)
        f.write(hdr(1, total - 1, 2, 34, win_last + 1024))
        f.seek(2 * LBA)
        f.write(ents)
        f.seek(esp_first * LBA)
        f.write(esp_raw)
        f.seek(win_first * LBA)
        f.write(win_raw)
        f.seek((total - 33) * LBA)
        f.write(ents)
        f.seek((total - 1) * LBA)
        f.write(hdr(total - 1, 1, total - 33, 34, win_last + 1024))


def make_esp_raw(path, bcd_path):
    """512 MiB FAT32 ESP holding the media boot files with our BCD."""
    subprocess.run(["truncate", "-s", "512M", path], check=True)
    subprocess.run(["mkfs.fat", "-F", "32", "-n", "ESP", path],
                   check=True, capture_output=True)
    src = os.path.join(SCRATCH, "esp-src")
    shutil.rmtree(src, ignore_errors=True)
    shutil.copytree(os.path.join(ESP_TREE, "efi"), os.path.join(src, "efi"))
    mb = os.path.join(src, "efi", "microsoft", "boot")
    for name in os.listdir(mb):
        if name.lower() == "bcd":
            os.remove(os.path.join(mb, name))
    shutil.copy(bcd_path, os.path.join(mb, "BCD"))
    subprocess.run(["mcopy", "-s", "-i", path, os.path.join(src, "efi"), "::"],
                   capture_output=True)
    return path


def make_win_raw(path, winload, with_winload=True):
    subprocess.run(["truncate", "-s", "300M", path], check=True)
    subprocess.run(["mkfs.fat", "-F", "32", "-n", "WIN", path],
                   check=True, capture_output=True)
    subprocess.run(["mmd", "-i", path, "::/Windows"], check=True)
    subprocess.run(["mmd", "-i", path, "::/Windows/System32"], check=True)
    if with_winload:
        subprocess.run(["mcopy", "-i", path, winload,
                        "::/Windows/System32/winload.efi"], check=True)
    return path


def run_qemu(disk, serial, mem=256):
    if os.path.exists(serial):
        os.remove(serial)
    varsf = os.path.join(SCRATCH, "vars.fd")
    shutil.copy(AAVMF_VARS, varsf)
    cmd = [
        QEMU, "-M", "virt", "-cpu", "max", "-m", str(mem), "-smp", "2",
        "-drive", "if=pflash,format=raw,file=%s,readonly=on" % AAVMF_CODE,
        "-drive", "if=pflash,format=raw,file=%s" % varsf,
        "-drive", "if=none,format=raw,file=%s,id=d0" % disk,
        "-device", "virtio-blk-pci,drive=d0",
        "-nographic", "-serial", "file:%s" % serial, "-monitor", "none",
    ]
    try:
        subprocess.run(cmd, capture_output=True, timeout=45)
    except subprocess.TimeoutExpired:
        pass
    raw = open(serial, "rb").read() if os.path.exists(serial) else b""
    txt = raw.decode("utf-8", "replace")
    return re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", txt)


def reached_winload(txt):
    return ("Windows failed to start" in txt
            and ("config\\system" in txt or "system registry" in txt))


def build_and_boot(tag, bcd, winload, with_winload=True, mem=256):
    d = os.path.join(SCRATCH, tag)
    os.makedirs(d, exist_ok=True)
    esp = make_esp_raw(os.path.join(d, "esp.raw"), bcd)
    win = make_win_raw(os.path.join(d, "win.raw"), winload, with_winload)
    disk_guid, guids = parse_gpt_guids(GPT_DUMP)
    esp_guid = guids["winpe"]
    win_guid = guids["win"]
    disk = os.path.join(d, "disk.img")
    mk_gpt_disk(disk, disk_guid, esp_guid, win_guid,
                2048, 2048 + 1048576 - 1, 1060864, 1060864 + 614400 - 1,
                open(esp, "rb").read(), open(win, "rb").read())
    txt = run_qemu(disk, os.path.join(d, "serial.log"), mem)
    return txt


def main():
    self_test = "--self-test" in sys.argv
    missing = need(MAKE_BCD, TEMPLATE, GPT_DUMP, ESP_TREE, INSTALL_ESD,
                   AAVMF_CODE, AAVMF_VARS)
    if missing:
        for m in missing:
            cs.skip(m, "input missing: " + m)
        print("SKIP H31 inputs missing: " + ", ".join(missing))
        return 0
    if shutil.which("qemu-system-aarch64") is None:
        print("SKIP H31 qemu-system-aarch64 not installed")
        return 0

    try:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        os.makedirs(SCRATCH)

        # 1. BCD bytes.
        disk_guid, guids = parse_gpt_guids(GPT_DUMP)
        want_bcd = os.path.join(SCRATCH, "BCD")
        rc, out = run_make_bcd(want_bcd)
        cs.check(rc == 0, "make-bcd-ok", out.strip())
        bcd = open(want_bcd, "rb").read()
        cs.equal(len(bcd), os.path.getsize(TEMPLATE), "bcd-size")
        cs.equal(bcd.count(guids["win"]), 2, "win-guid-in-loader")
        cs.equal(bcd.count(guids["winpe"]), 1, "esp-guid-in-bootmgr")
        cs.equal(bcd.count(disk_guid), 3, "disk-guid-count")

        # 2. QEMU -m 256: BCD must resolve the win partition and load winload.
        winload = os.path.join(SCRATCH, "winload.efi")
        r = subprocess.run(["wimlib-imagex", "extract", INSTALL_ESD, "1",
                            "--dest-dir=" + SCRATCH,
                            "Windows/System32/winload.efi"],
                           capture_output=True, timeout=300)
        if not os.path.exists(winload):
            cs.skip("qemu-winload-boot", "winload.efi extract failed")
            print("SKIP H31 winload extract failed")
            return 0
        txt = build_and_boot("main", want_bcd, winload)
        cs.check(reached_winload(txt), "qemu-256M-reaches-winload",
                 (txt.strip().splitlines() or [""])[-1][:160])

        if self_test:
            # Mutant A: unpatched template -> win volume not found.
            mut_a = os.path.join(SCRATCH, "BCD.tpl")
            shutil.copy(TEMPLATE, mut_a)
            t = build_and_boot("mut-a", mut_a, winload)
            cs.check("Windows failed to start" in t and "0xc000000e" in t
                     and not reached_winload(t),
                     "mutant-template-not-reached",
                     (t.strip().splitlines() or [""])[-1][:120])

            # Mutant B: flip one byte of the win GUID in the BCD.
            mut_b = os.path.join(SCRATCH, "BCD.badguid")
            bad = bytearray(bcd)
            i = bad.find(guids["win"])
            bad[i] ^= 0xFF
            open(mut_b, "wb").write(bad)
            t = build_and_boot("mut-b", mut_b, winload)
            cs.check("Windows failed to start" in t
                     and ("0xc0000225" in t or "0xc000000e" in t)
                     and not reached_winload(t),
                     "mutant-badguid-not-reached",
                     (t.strip().splitlines() or [""])[-1][:120])

            # Mutant C: win partition without winload.efi.
            t = build_and_boot("mut-c", want_bcd, winload, with_winload=False)
            cs.check("Windows failed to start" in t and "winload.efi" in t.lower()
                     and not reached_winload(t),
                     "mutant-nowinload-not-reached",
                     (t.strip().splitlines() or [""])[-1][:120])

            # Mutant D: make-bcd must refuse a template with a missing GUID.
            mut_d = os.path.join(SCRATCH, "BCD.mut")
            tpl = bytearray(open(TEMPLATE, "rb").read())
            tpl[:-1] = tpl[:-1]
            pos = tpl.find(bytes.fromhex("4720b367fabe224b906c207b4b651b93"))
            tpl[pos] ^= 0xFF
            open(mut_d, "wb").write(tpl)
            rc, _ = run_make_bcd(os.path.join(SCRATCH, "x.bcd"), template=mut_d)
            cs.check(rc != 0, "mutant-badtemplate-rejected", "rc=%d" % rc)

        ok = cs.report()
        if not ok:
            print("FAIL H31 BCD/QEMU checks failed")
            return 1
        print("PASS H31 host BCD resolves win partition in QEMU -m 256M")
        return 0
    except Exception as e:
        print("FAIL H31 exception: %s" % e)
        return 1
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
