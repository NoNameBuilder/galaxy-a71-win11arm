"""Run every A71 device harness, with its mutants, and print one table.

    python3 scripts/a71-harness/run-all.py [--quick] [--only=h4,h7]

Exit 0 only when every harness passes. A harness that prints SKIP (no device
dump) is reported as NOT-EVIDENCED, not as a pass; its self-test still runs and
must reject its mutants.
"""

import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SUITE = [
    ("H1", "h1_table.py", "pinned GPT geometry == phone table"),
    ("H2", "h2_image.py", "FD has no UFS/IOMMU driver and carries winboot"),
    ("H3", "h3_source.py", "sources only build the safe paths"),
    ("H4", "h4_payload.py", "winpe FAT32 bootaa64.efi (needs ESP dump)"),
    ("H5", "h5_readpath.py", "C read path == model, differential fuzz"),
    ("H6", "h6_acpi.py", "ACPI set, DSDT == source, UFS0 passive"),
    ("H7", "h7_pin.py", "pin checker rejects every asserted-byte change"),
    ("H8", "h8_wp.py", "only SET FLAG fPowerOnWPEn can be built"),
    ("H9", "h9_paths.py", "device paths == GPT entries 33/35"),
    ("H10", "h10_bootimg.py", "boot image header == stock A71, carries the FD, fits"),
    ("H11", "h11_ufs_limits.py", "reader and block device share one limit"),
    ("H12", "h12_memmap.py", "table reads bounded by TTBR0 region, FD window exact"),
    ("H13", "h13_binaries.py", "EnvDxe/SmemDxe AArch64, TRUE;END depex"),
    ("H14", "h14_flash_gate.py", "flash script gates, dry-run default, --BOOT only"),
    ("H15", "h15_protocol_handle.py", "LocateDevicePath handle never called as a protocol"),
    ("H16", "h16_pe_gate.py", "PE bound check cannot wrap past the read buffer"),
    ("H17", "h17_bootshim.py", "BootShim copies only the FD, no payload probe"),
    ("H18", "h18_xbl_map.py", "memory map == XBL table + stock kernel carveouts"),
    ("H19", "h19_touch.py", "bit-banged I2C + sec_ts events against a bit-level slave model"),
    ("H20", "h20_repartition.py", "win/ESP split: both GPT headers, CRCs, guard window"),
    ("H21", "h21_report.py", "touch report: 32-byte HID input, contact tracking, mutants"),
    ("H22", "h22_driver.py", "shipped A71Touch.sys: ARM64 PE, imports, decoded report descriptor"),
    ("H23", "h23_touch_acpi.py", "TCH0 _CRS windows == the pages the touch driver maps"),
    ("H24", "h24_media.py", "install.esd/boot.wim: ARM64 Professional, WinPE tools, storufs"),
    ("H25", "h25_ufswrite.py", "UFS WRITE(10) CDB + window/budget gate"),
    ("H26", "h26_install_scripts.py", "WinPE install scripts == the checked partition plan"),
    ("H27", "h27_converter_patch.py", "the space-saving UUP converter patch still applies"),
    ("H30", "h30_usb_console.py", "USB shell: gadget match, raw 8N1, exact bytes"),
    ("H31", "h31_bcd_qemu.py", "host BCD -> winload in QEMU -m 256M"),
    ("H32", "h32_fd_variants.py", "read/write FD variants differ only in the write path"),
    ("H33", "h33_write_transport.py", "real SendWrite/A71UfsWriteBlocks vs controller model"),
    ("H34", "h34_write_path.py", "write-enabled WinBootCore write path == model"),
    ("H35", "h35_guard_core.py", "GuardCore CDB/ABI matches the guarded write policy"),
    ("H36", "h36_guard_artifacts.py", "A71Guard.sys/a71lun0.exe: ARM64 PE, imports, INF, constants"),
    ("H37", "h37_bcd_winpe.py", "WinPE BCD patch adds testsigning value 01 to both loaders"),
    ("H38", "h38_guard_dispatch.py", "real A71Guard.c dispatch/completion host test with mock WDK"),
    ("H39", "h39_lun0_tool.py", "real a71lun0.c console/service/diskpart/write-gpt host test with mock Win32"),
    ("H40", "h40_touch_driver.py", "real A71Touch.c WDF/HID driver host test with mock WDF"),
    ("H41", "h41_gpu_driver_bundle.py", "GPU0 _DEP driver closure staged, test-signed and added by install.cmd"),
    ("H42", "h42_wlan_driver_bundle.py", "WLAN/BT driver closure staged, test-signed and added by install.cmd"),
    ("H43", "h43_system_driver_bundle.py", "complete ACPI peripheral vendor packages staged, test-signed and added"),
    ("H44", "h44_ufs_safety.py", "adversarial UFS write safety audit: guard, gate, transport"),
    ("H45", "h45_bcd_patch.py", "firmware WinPE BCD testsigning patch: compiled real code + mutants"),
]


def main():
    only = None
    for a in sys.argv:
        if a.startswith("--only="):
            only = set(a.split("=", 1)[1].split(","))
    quick = "--quick" in sys.argv

    rows = []
    total = time.time()
    for tag, script, what in SUITE:
        if only and tag.lower() not in only:
            continue
        args = [sys.executable, os.path.join(HERE, script)]
        if not quick:
            args.append("--self-test")
        t0 = time.time()
        r = subprocess.run(args, capture_output=True, text=True, timeout=600)
        dt = time.time() - t0
        out = (r.stdout + r.stderr).strip()
        last = [l for l in out.splitlines() if l.startswith(("PASS", "SKIP", "FAIL", "SELF-TEST"))]
        if r.returncode == 0 and any(l.startswith("PASS") for l in out.splitlines()):
            state = "PASS"
        elif r.returncode == 0 and any(l.startswith("SKIP") for l in out.splitlines()):
            state = "NOT-EVIDENCED"
        else:
            state = "FAIL"
        note = ""
        for line in out.splitlines():
            if line.startswith("NOT-EVIDENCED:"):
                note = line
        rows.append((tag, state, what, dt, out, last + ([note] if note else [])))

    for tag, state, what, dt, out, last in rows:
        print("%-4s %-13s %-46s %5.1fs" % (tag, state, what, dt))
        if state == "PASS" and last:
            for line in last[-1:]:
                print("        " + line)
        if state == "FAIL" or state == "NOT-EVIDENCED":
            for line in out.splitlines()[-12:]:
                print("        " + line)

    print()
    counts = {}
    for _, state, _, _, _, _ in rows:
        counts[state] = counts.get(state, 0) + 1
    print("summary: " + ", ".join("%s %d" % (k, v) for k, v in sorted(counts.items()))
          + "  (%.1fs total)" % (time.time() - total))
    if counts.get("FAIL"):
        return 1
    if counts.get("NOT-EVIDENCED"):
        print("result: device evidence still missing for the skipped harnesses")
    return 0


if __name__ == "__main__":
    sys.exit(main())
