#!/usr/bin/env python3
"""BUGLESSLANE6 harness (stdlib only): canonical patch-stack manifest v2.

Pin sha256+size of EVERY file in patches/ vs BUGLESSLANE1 (8) + BUGLESSLANE5
regen pair (2) tokens; rest = NEW-SINCE-LANE1. Full fuzz0 replay on scratch
copies only (tmp/phase-buglesslane6/): canonical 18 steps (15 patch files,
steps 9/12 = .fuzz0.patch regen files, 16-18 NO-PATCH-FILE) then FD18 cont
D1->D2->D3->D4->D5->gpu-v2. 21 patch-files, stop-at-failure, failures
verbatim, no force. End markers vs BUGLESSLANE4 tokens.
nice -n 10 patch --batch --fuzz=0 -p1, timeout 10s/patch. patches/ read-only.
--seed flips gpu-v2 marker 0x05060000 -> 0x05060001 in scratch copy -> rc1.
Default run removes scratch; post-cleanup run -> PASS rc0, scratch absent.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-buglesslane6"
PATCHDIR = ROOT / "patches"

MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
PH_REL = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
DSL_REL = "acpi/merged9/a71-merged9.dsl"
HEAP_RENAMED = '  {"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},'
QTIMER_NEW = '  {"QTIMER", 0x17C00000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},'
GPU_MARKER = "Memory32Fixed (ReadWrite, 0x05060000, 0x0002D000)"

# BUGLESSLANE1 8 pin tokens: name -> (size, sha256)
LANE1 = {
    "a71pkg-memmap-reserved2.patch": (3579, "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67"),
    "memmap-heap-fix.patch": (1282, "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975"),
    "sec-heap-lookup-fix.patch": (1777, "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df"),
    "silicbug1-d2-framebuffer-zero.patch": (1847, "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792"),
    "silicbug1-d3-dram-unique.patch": (4033, "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f"),
    "silicbug1-d4-qtimer-skipdebug.patch": (3035, "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828"),
    "silicbug1-d5-sec-deadloop.patch": (1978, "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055"),
    "merged10-gpu0-crs-v2.patch": (1732, "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc"),
}
# BUGLESSLANE5 regen pair tokens: name -> (size, sha256)
REGEN = {
    "a71pkg-gic-timer-fix.patch.fuzz0.patch": (721, "d884a39680793468f8837f129bc9921e4910fa18435d571c00b9a3ff4c7a15f3"),
    "memmap-heap2-fix.patch.fuzz0.patch": (724, "b321bd78363d700545e74161331345329b64b0bc848ca5ab750459536754fe35"),
}
# Full manifest v2 pins: name -> (size, sha256), every patches/ file
ALL_PINS = {
    "a71pkg-dwc3-host.patch": (4448, "aeda9ee006456ee875fbc4f9579525a5384d14af2b78c119def3bb8514dfb6fb"),
    "a71pkg-fv-reclaim.patch": (2636, "79e51c6b4cd68564252720fe8c28d4e6af8aba7ffd00e280b6478c61c258dca1"),
    "a71pkg-fv-trim-fix.patch": (1879, "700a42e7a4687d3f9927d5ab56055f4055562c46ea5a437799514a67e2466655"),
    "a71pkg-fv-trim.patch": (4758, "7ea7ae9984061271ac3cfeacd1aae0080e1f700319a2752512a997dcb0b79a07"),
    "a71pkg-gic-timer-fix.patch": (846, "e5638f51de18beb7ea3bb36db429c92a1910018b75d7126ef3013b710ffbcf63"),
    "a71pkg-gic-timer-fix.patch.fuzz0.patch": (721, "d884a39680793468f8837f129bc9921e4910fa18435d571c00b9a3ff4c7a15f3"),
    "a71pkg-memmap-fwregions.patch": (2363, "f288505573cb79b05a948d78c46617f43ca21d975e408e97eff9a006e35bb16a"),
    "a71pkg-memmap-modem.patch": (1108, "b4226ed27318134ddcd1d597660526bcf5c6d68efb505b1baa902c1b44f34fcd"),
    "a71pkg-memmap-msa.patch": (1523, "2e08f24a0113d4b3f183e98ace2e413960dcd1137bde4e82b3f0432e1e9016ef"),
    "a71pkg-memmap-reserved.patch": (1715, "8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd"),
    "a71pkg-memmap-r12rev.patch": (2354, "bcdaa91e92acc6e43fc3dd93e3bbc0811bf514e8449e4ca13972b8a2a419b089"),
    "a71pkg-memmap-reserved2.patch": (3579, "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67"),
    "a71pkg-moorea-fixed-acpi.patch": (377, "25ba56211301223f7bff7a4057539c6db62152d6660b9925c2ca9505678432b9"),
    "a71pkg-mu-perfect2.patch": (3047, "278d953d9c00a74143a01f4dc8bcb549ab7069ab7131617b07bf2444cac955d6"),
    "a71pkg-mu-sister-sync.patch": (2070, "c128c0c7cbf8b3bc166d27769d16072257f52c65d46c95a944e718b1e4719088"),
    "a71pkg-perfect-mu.patch": (5069, "957cda3a28acdebac86bc3702e518eb8ce1c314b6e23776c35f89080aba4ce41"),
    "a71pkg-seclog-restore.patch": (311, "962186cfe44d2c0b15e27b075f782217b4e373a8eaa35d3844dcb8317c1d5e70"),
    "a71pkg-windows-acpi.patch": (3205, "ce60346abdc8709cf97e85901acb4e33d088b0cea3d5a58f5da63100e79949e2"),
    "a71pkg-xhci-input.patch": (5581, "4e8377851fad15b5beb689997bf2507141dfff8de13bbcf2a4513b91bb1acbdb"),
    "audio-subsys-fix.patch": (1149, "d4922472737d164359d53439cc9a408022805a15a0fba2ceb49ef8c0e8e52278"),
    "check-acpi-6035fix.patch": (642, "b9bd89cef957385bf14297e1b9bb2bdeeddd634cfbbac89c2c8fbcce347744a1"),
    "check-acpi-campfix.patch": (4219, "6c72b44ef899f57c2cf44a2a76a57210f55d9869239986d92c6710f742c3d814"),
    "debugcap-note.patch": (2436, "84856c9557653d6826e399a8f4b0ab634982262dc726996186ef5abe4ac92a4b"),
    "el3-cnt-enable.patch": (809, "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2"),
    "fd10fv-note.patch": (1909, "4e039117dc47f3c372c647b3e5e8b7e2cb198a776765399752d6ea1bd6615cc2"),
    "fd11-defaults.patch": (7241, "d47af193840d8885881213d3f4e2e5e6619230527d95a75e57c651f6e224da0c"),
    "fd14-stack.patch": (3473, "1a789edc66446d1deee91579c170b56a7a2a0721e15bdc9ab65abf4eab20fe8c"),
    "fd17-board-acpi-packages.patch": (395, "f8b62ff762a9c81826f63f561e7601efd2059bb9f7b5c67865a1311373767e37"),
    "gpu-imm-complete.patch": (3978, "7f29e09a358e84d3cd4ddb3eaf9884315b76a797c57ce058e2b947b619b80154"),
    "hobzero-note.patch": (1161, "84ab5f3bbaef2540222927c95123023174707fa6805b5423235dbf4ec94a8399"),
    "iort-sid-fix.patch": (2032, "fb670e1bd81ec7b3b3281945c1e87149be6bc2f3f853438d5ca954e67362cb26"),
    "mcfg-subsys-fix.patch": (454, "ada19b6cacc026b92d1b05578f21d8569cd53edab4b807357b281e8a1aa08dcc"),
    "memmap-heap-fix.patch": (1282, "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975"),
    "memmap-heap2-fix.patch": (1445, "490c5228162deac24f9289ba11ea617d21ef2dba57f5c84418aa42480510777f"),
    "memmap-heap2-fix.patch.fuzz0.patch": (724, "b321bd78363d700545e74161331345329b64b0bc848ca5ab750459536754fe35"),
    "merged10-gpu0-crs-v2.patch": (1732, "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc"),
    "merged10-gpu0-crs.patch": (1494, "655bc02addda2fc93bf7ee4478722b37167440a0f98e1efef3a4c5d9ca07178f"),
    "merged8-fixes.patch": (1062, "4ad0b0854ee54999d592e3ee5471dfb8af6059220fbc60e374a47e619b61872f"),
    "mmualoc-note.patch": (1427, "848efd7626efd175320cc92699ce88bf9acafe917dec6e9ea41908ae5d3ebc02"),
    "moorea-a71-subsys.patch": (2307, "e7e196cb79006b17f238c3655b542fd2ae74cd26f04797d20dc3f7f6216439a0"),
    "moorea-amss-subsys.patch": (1125, "9ad0c807dec1729056964aceafbeca6dad0383cc282697f58598a948ed0b6203"),
    "moorea-pil-ext-subsys.patch": (3692, "6db013cdf3b07a8302692523c9b4abd8ca68954b91877ec97ec6867a65287422"),
    "moorea-pil-pgm.patch": (1905, "d476fad2ac1673e0976357e9602ab94e0aa9a501ba8bc4c4113359b445595bf5"),
    "pwrbtn-complete.patch": (1284, "35e4200fe48625f22c52bfbc48a25ecf58775116c451f5e6cfde75c99ccbadac"),
    "sec-dxe-trace.patch": (2226, "a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7"),
    "sec-heap-lookup-fix.patch": (1777, "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df"),
    "secphit-note.patch": (926, "f668e75a035b4de1b367b585356893f403b872f8eff29646ec5842cbd7abdd60"),
    "silicbug1-d2-framebuffer-zero.patch": (1847, "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792"),
    "silicbug1-d3-dram-unique.patch": (4033, "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f"),
    "silicbug1-d4-qtimer-skipdebug.patch": (3035, "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828"),
    "silicbug1-d5-sec-deadloop.patch": (1978, "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055"),
    "stage-drivers-audstack.patch": (2621, "c1a8b7d17104ee737655791463a34f4f08a22d04929c254f6ff58a42f2e105e3"),
    "stage-drivers-mcfgstack.patch": (2494, "2349a268c8a4d96a68d108439cdcea27c13aaba9352e77d8fb47f7169c69476c"),
    "stage-drivers-touchfix.patch": (548, "6e0382f98081c34cb1b34af22ad51d0a42118a849195541a17ae31a45ae5cd44"),
    "stage-drivers-ukefix.patch": (1191, "0b31c7be1f8f8874941b9f516e3093d9854ebd217e75fda1f17b005ee723f711"),
    "subsys-strategy.patch": (1005, "1b163c79126003c7f49e97283bd5275e93499663cf8eb0e7a23b32752f77749e"),
    "tas256x-adapt-draft.patch": (8997, "4c1e54b7b201a78cc695baf49b45f46c2eb0a5b907f2cdd180f20f3ed923d379"),
    "tas256x-defaults-fix.patch": (2675, "aa2c7bde87c1669f19faaa82fbc0c1a9782ed099bf721d86e5281b7f4ce7cf8c"),
    "tas256x-mono-fix.patch": (1479, "32a9cc48632e0b886590247586b8060c2b5f8e2708e35c0e9fae1b46f676091a"),
    "tas256x-ppc3-fix.patch": (3811, "af15ccf45881ba00a78b9d94ffc063abd9342ea1888bdd2e9af7002935fcc098"),
    "ufs-inf-fix.patch": (1030, "c0d725337860b2b5c554a0a5f3ea6741c8cf06f013ac489b2e6ff42b67cc1552"),
    "uke-buildfix.patch": (534, "9ba2b2af7ad794544f7bca0578bbe8a0d391d4e56730a7878b7496d42e96d400"),
    "uke-gccbcr-fix.patch": (6487, "a00b3b2152db9b757821b2784b178c7c364d45956b71887d1353e9d8637a8c71"),
    "uke-gccbcr-fix2.patch": (3143, "b989c7c60cd0a1faa92a5f8c5ab23f62f6a44963fdafc3f942d34abb92c78812"),
    "uke-ufs-sm7150-port.patch": (20441, "8a6fcc0df970e67d1c76afab9443f23d9c9c8fb904118167ec3a6b3cc7453513"),
    "uke-ufs-sm7150-port2.patch": (22277, "f3f7934ffdc74db200d8344faec2057418fb164c34f3ba0716c34d46cf034ffb"),
    "uke-wiring-fix.patch": (6238, "0381b237c60ca5381d541e6244c5230920c4f3a8899f6f055c4570c49844fad1"),
    "wim-stage-tasfix.patch": (1460, "da8ffd3f76afda695fc646eb55be86958d20d6147c0369d7f97c486378f65c4f"),
    "winpe-bootmgfw-synth.patch": (4449, "00853462a834eaf0f623d83f073ea6fae88a40180924eb3d18a9992423360ea0"),
}

# tag: (patch file, sha256, size B, target rels, hunk headers) -- steps 9/12 regen
PATCHES = {
    "windows-acpi": ("a71pkg-windows-acpi.patch", "ce60346abdc8709cf97e85901acb4e33d088b0cea3d5a58f5da63100e79949e2", 3205,
                     [DSC_REL, "Platforms/Samsung/a71Pkg/a71.fdf", INF_REL],
                     ["@@ -127,27 +127,19 @@", "@@ -83,8 +83,7 @@", "@@ -93,10 +92,10 @@", "@@ -0,0 +1,19 @@"]),
    "mu-sister-sync": ("a71pkg-mu-sister-sync.patch", "c128c0c7cbf8b3bc166d27769d16072257f52c65d46c95a944e718b1e4719088", 2070,
                      [DSC_REL], ["@@ -43,24 +43,23 @@"]),
    "fv-trim-fix": ("a71pkg-fv-trim-fix.patch", "700a42e7a4687d3f9927d5ab56055f4055562c46ea5a437799514a67e2466655", 1879,
                   ["Platforms/Samsung/a71Pkg/Include/DXE.inc", "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"],
                   ["@@ -65,6 +65,8 @@", "@@ -80,6 +80,8 @@"]),
    "moorea-fixed-acpi": ("a71pkg-moorea-fixed-acpi.patch", "25ba56211301223f7bff7a4057539c6db62152d6660b9925c2ca9505678432b9", 377,
                         [INF_REL], ["@@ -9,11 +9,9 @@"]),
    "memmap-msa": ("a71pkg-memmap-msa.patch", "2e08f24a0113d4b3f183e98ace2e413960dcd1137bde4e82b3f0432e1e9016ef", 1523,
                 [MM_REL], ["@@ -45,7 +45,14 @@"]),
    "memmap-fwregions": ("a71pkg-memmap-fwregions.patch", "f288505573cb79b05a948d78c46617f43ca21d975e408e97eff9a006e35bb16a", 2363,
                        [MM_REL], ["@@ -45,14 +45,19 @@"]),
    "memmap-reserved": ("a71pkg-memmap-reserved.patch", "8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd", 1715,
                       [MM_REL], ["@@ -63,7 +63,18 @@"]),
    "memmap-reserved2": ("a71pkg-memmap-reserved2.patch", "9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67", 3579,
                        [MM_REL], ["@@ -33,14 +33,40 @@"]),
    "gic-timer-fix-regen": ("a71pkg-gic-timer-fix.patch.fuzz0.patch", "d884a39680793468f8837f129bc9921e4910fa18435d571c00b9a3ff4c7a15f3", 721,
                            [DSC_REL], ["@@ -64,2 +64,14 @@"]),
    "memmap-modem": ("a71pkg-memmap-modem.patch", "b4226ed27318134ddcd1d597660526bcf5c6d68efb505b1baa902c1b44f34fcd", 1108,
                   [MM_REL], ["@@ -44,6 +44,12 @@"]),
    "memmap-heap-fix": ("memmap-heap-fix.patch", "aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975", 1282,
                      [MM_REL], ["@@ -94,7 +94,13 @@"]),
    "memmap-heap2-fix-regen": ("memmap-heap2-fix.patch.fuzz0.patch", "b321bd78363d700545e74161331345329b64b0bc848ca5ab750459536754fe35", 724,
                               [MM_REL], ["@@ -108,2 +108,8 @@"]),
    "el3-cnt-enable": ("el3-cnt-enable.patch", "408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2", 809,
                     [PH_REL], ["@@ -6,5 +6,20 @@"]),
    "xhci-input": ("a71pkg-xhci-input.patch", "4e8377851fad15b5beb689997bf2507141dfff8de13bbcf2a4513b91bb1acbdb", 5581,
                 ["Platforms/Samsung/a71Pkg/Include/DXE.inc",
                  "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"],
                 ["@@ -96,5 +96,17 @@", "@@ -506,5 +506,6 @@"]),
    "dwc3-host": ("a71pkg-dwc3-host.patch", "aeda9ee006456ee875fbc4f9579525a5384d14af2b78c119def3bb8514dfb6fb", 4448,
                ["Platforms/Samsung/a71Pkg/Include/DXE.inc", "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"],
                ["@@ -82,6 +82,8 @@", "@@ -67,6 +67,8 @@"]),
    "D1": ("sec-heap-lookup-fix.patch", "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df", 1777,
         ["Silicon/Silicium/SiliciumPkg/Sec/Sec.c"], ["@@ -55,19 +55,21 @@"]),
    "D2": ("silicbug1-d2-framebuffer-zero.patch", "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792", 1847,
         ["Silicon/Silicium/SiliciumPkg/Sec/Sec.c"], ["@@ -23,14 +23,17 @@"]),
    "D3": ("silicbug1-d3-dram-unique.patch", "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f", 4033,
         [MM_REL], ["@@ -45,14 +45,14 @@", "@@ -66,7 +66,7 @@"]),
    "D4": ("silicbug1-d4-qtimer-skipdebug.patch", "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828", 3035,
         ["Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c", MM_REL],
         ["@@ -63,6 +63,9 @@", "@@ -101,7 +101,7 @@"]),
    "D5": ("silicbug1-d5-sec-deadloop.patch", "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055", 1978,
         ["Silicon/Silicium/SiliciumPkg/Sec/Sec.c"],
        ["@@ -103,6 +103,7 @@", "@@ -117,6 +118,7 @@", "@@ -129,6 +131,7 @@", "@@ -145,6 +148,7 @@", "@@ -152,6 +156,7 @@"]),
    "gpu-v2": ("merged10-gpu0-crs-v2.patch", "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc", 1732,
             [DSL_REL], ["@@ -1036,6 +1036,14 @@"]),
}
CANONICAL = ["windows-acpi", "mu-sister-sync", "fv-trim-fix", "moorea-fixed-acpi",
             "memmap-msa", "memmap-fwregions", "memmap-reserved", "memmap-reserved2",
             "gic-timer-fix-regen", "memmap-modem", "memmap-heap-fix", "memmap-heap2-fix-regen",
             "el3-cnt-enable", "xhci-input", "dwc3-host"]
FD18_CONT = ["D1", "D2", "D3", "D4", "D5", "gpu-v2"]
SCRIPT_STEPS = [
    "16 moorea-fixed AML step (acpi/moorea-fixed/*.aml) -> Silicium-ACPI/Silicon/Qualcomm/Moorea/*.aml",
    "17 merged9 DSDT step (acpi/merged9/a71-merged9.dsl, iasl -vw 6035) -> Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml",
    "18 DWC3 vendor step (vendor/dwc3-host/Binaries/) -> uefi Binaries/a71 drivers",
]
SOURCE_PINS = {
    DSC_REL: (5712, "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"),
    "Platforms/Samsung/a71Pkg/a71.fdf": (4596, "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f"),
    INF_REL: None,
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (5078, "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3"),
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4526, "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a"),
    MM_REL: (9123, "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"),
    PH_REL: (212, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"),
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20259, "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"),
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c": (5158, "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"),
    "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c": (4891, "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"),
    DSL_REL: (161533, "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"),
}
# Final copies with regen pair: MM/DSC differ from LANE4 main; MM == LANE4 probe, DSC == LANE5 end
POST_SHA = {
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc": (4813, "aa1c1842ffc87d4005051d816e0d38de5d1dc78499b9d7a13af419f4af26d5a7"),
    "Platforms/Samsung/a71Pkg/Include/DXE.inc": (6169, "d8595cc10651b5496ffa541c7e877d889f2e6a93e166f23c68625db6c4c4f71d"),
    MM_REL: (13947, "0fec3c1dddaa59301ac6a8257fed835cda918979a527e48e9083c7bd96d68366"),
    DSC_REL: (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9"),
    "Platforms/Samsung/a71Pkg/a71.fdf": (4580, "ded3248ad1be533e263bee12992d8742a184221341505937eed83a48178b19eb"),
    INF_REL: (464, "ca6a0f430be9379c7237ff1a5aa7327d9b50df20b65efef20f5da0d7f48aef63"),
    PH_REL: (701, "2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441"),
    "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c": (5110, "6a225a3feb4cb50e5f6c4ceedbeffdb2b0ee8629fb34e1b047cbce0c3cdd845c"),
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c": (5469, "6c33400b7cc74595b11aadf79353fe12d27950ae2ba8e00c0d14bb7af39ad688"),
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc": (20302, "b1528cda16235f31b7550b86a54c5273267aa6a9ba614514b934cabd6399e29e"),
    DSL_REL: (162122, "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4"),
}
MM_PRE_FD18 = (13937, "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121")
DSC_PRE_FD18 = (6006, "c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9")


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def src_path(rel):
    return ROOT / rel if rel.startswith("acpi/") else UEFI / rel


def scope(tag, path, files, hunks):
    fails = []
    if not path.is_file():
        return [f"{tag}: patch missing {path}"]
    lines = path.read_bytes().decode(errors="replace").splitlines()
    if not any(l.startswith("--- a/") for l in lines):
        return [f"{tag}: no --- a/ header"]
    start = next(i for i, l in enumerate(lines) if l.startswith("--- a/"))
    want = []
    for rel in files:
        want += [f"--- a/{rel}", f"+++ b/{rel}"]
    got = [l for l in lines[start:] if l.startswith(("--- a/", "+++ b/"))]
    if got != want:
        fails.append(f"{tag}: headers {got} != {want}")
    if [l for l in lines if l.startswith("@@")] != hunks:
        fails.append(f"{tag}: hunks mismatch")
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


def build_tree(name):
    t = SCRATCH / name
    rels = sorted({rel for (_f, _s, _z, files, _h) in PATCHES.values() for rel in files})
    for rel in rels:
        dst = t / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        src = src_path(rel)
        if src.is_file():
            shutil.copyfile(src, dst)
        else:
            print(f"COPY {name} ABSENT-NEW {rel} (src {src} absent pristine)")
    return t


def apply_seq_stop(tree, patch_paths, seq, label, start_no):
    """Stop at first rc!=0; failure recorded verbatim by caller."""
    rcs, outs, failures = [], {}, []
    for i, tag in enumerate(seq):
        base = pathlib.Path(patch_paths[tag]).name
        rc, out = run_patch(tree, patch_paths[tag], f"{label}/{tag}")
        rcs.append(rc)
        outs[tag] = out
        print(f"REPLAY step={start_no + i} tag={tag} patch={base} rc={rc}")
        if rc != 0:
            failures.append(f"FAILURE step={start_no + i} tag={tag} patch={base} rc={rc} out={out.strip()!r}")
            break
    return rcs, outs, failures


def pin_of(p):
    return (p.stat().st_size, sha(p)) if p.is_file() else None


def main(argv):
    t0 = time.time()
    seed = "--seed" in argv
    fails = []
    print(f"SCRATCH {SCRATCH}")
    # --- prior-audit tokens on disk (read-only) ---
    audits = {}
    for name in ("BUGLESSLANE1-AUDIT.md", "BUGLESSLANE4-AUDIT.md", "BUGLESSLANE5-AUDIT.md"):
        ap = ROOT / name
        audits[name] = ap.read_text(errors="replace") if ap.is_file() else ""
        if not ap.is_file():
            fails.append(f"prior audit missing: {name}")
    for n, (_z, s) in LANE1.items():
        if s not in audits["BUGLESSLANE1-AUDIT.md"]:
            fails.append(f"LANE1 token sha absent in BUGLESSLANE1-AUDIT.md: {n}")
    for n, (_z, s) in REGEN.items():
        if s not in audits["BUGLESSLANE5-AUDIT.md"]:
            fails.append(f"LANE5 regen token sha absent in BUGLESSLANE5-AUDIT.md: {n}")
    for tok in (HEAP_RENAMED, QTIMER_NEW, GPU_MARKER, "cntfrq_el0",
                "succeeded at 168 (offset 67 lines)",
                "0fec3c1dddaa59301ac6a8257fed835cda918979a527e48e9083c7bd96d68366",
                '"DRAM Above Kernel 2",', '"DRAM Above Kernel 5",'):
        if tok not in audits["BUGLESSLANE4-AUDIT.md"]:
            fails.append(f"LANE4 marker token absent in BUGLESSLANE4-AUDIT.md: {tok!r}")
    for tok in ("c81bb8cb17b09c27bef11a920eeb1b2a0a1a52fc72aa1cc6157a9122d1c659b9",
                "8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121"):
        if tok not in audits["BUGLESSLANE5-AUDIT.md"]:
            fails.append(f"LANE5 end token absent in BUGLESSLANE5-AUDIT.md: {tok[:12]}")

    # --- Task 1: pin EVERY patches/ file ---
    live_files = sorted(p for p in PATCHDIR.rglob("*") if p.is_file())
    live_names = [str(p.relative_to(PATCHDIR)) for p in live_files]
    print(f"PATCHES-COUNT {len(live_files)}")
    print(f"ALL_PINS-COUNT {len(ALL_PINS)}")
    if sorted(live_names) != sorted(ALL_PINS):
        fails.append(f"patches/ file set drift: only-live={sorted(set(live_names)-set(ALL_PINS))} "
                     f"only-pinned={sorted(set(ALL_PINS)-set(live_names))}")
    new_since = []
    for name in sorted(set(live_names) | set(ALL_PINS)):
        p = PATCHDIR / name
        actual = pin_of(p)
        if name in LANE1:
            cls = "LANE1-MATCH" if actual == LANE1[name] else "LANE1-DRIFT"
        elif name in REGEN:
            cls = "LANE5-REGEN-MATCH" if actual == REGEN[name] else "LANE5-REGEN-DRIFT"
        else:
            cls = "NEW-SINCE-LANE1"
            new_since.append(name)
        print(f"PIN {name} size={actual[0] if actual else -1} sha={actual[1] if actual else 'ABSENT'} class={cls}")
        if actual is None or actual != ALL_PINS.get(name):
            fails.append(f"manifest-v2 pin mismatch: {name}")
        if cls.endswith("DRIFT"):
            fails.append(f"pin drift: {name} {cls}")
    print(f"LANE1-MATCH-COUNT {sum(1 for n in LANE1 if pin_of(PATCHDIR/n)==LANE1[n])}/8")
    print(f"LANE5-REGEN-MATCH-COUNT {sum(1 for n in REGEN if pin_of(PATCHDIR/n)==REGEN[n])}/2")
    print(f"NEW-SINCE-LANE1-COUNT {len(new_since)}")
    print(f"NEW-SINCE-LANE1 {','.join(new_since)}")

    # --- replay patch pins + headers (21 patch-files, regen substituted) ---
    patch_paths = {}
    for tag, (fname, pin, size, files, hunks) in PATCHES.items():
        p = ROOT / "patches" / fname
        patch_paths[tag] = p
        print(f"PATCH-SHA {tag} {fname} size={p.stat().st_size if p.is_file() else -1} "
              f"sha={sha(p) if p.is_file() else 'ABSENT'}")
        if pin_of(p) != (size, pin):
            fails.append(f"{tag}: replay patch pin mismatch")
        fails += scope(tag, p, files, hunks)
    # ORDER actuals (step#/basename from replay seq + script steps)
    for i, tag in enumerate(CANONICAL, 1):
        print(f"ORDER {i} {PATCHES[tag][0]}")
    for s in SCRIPT_STEPS:
        print(f"ORDER {s.split()[0]} NO-PATCH-FILE")
    for i, tag in enumerate(FD18_CONT, 1):
        print(f"ORDER FD18-C{i} {PATCHES[tag][0]}")

    # --- source pins (read-only before/after) ---
    src_before = {}
    for rel, pin in SOURCE_PINS.items():
        sp = src_path(rel)
        if pin is None:
            if sp.is_file():
                fails.append(f"source {rel} unexpectedly present pristine")
            print(f"SOURCE-SHA {rel} ABSENT pristine (new file, step 1 creates)")
            src_before[rel] = None
        else:
            ok = pin_of(sp) == pin
            print(f"SOURCE-SHA {rel} size={sp.stat().st_size if sp.is_file() else -1} "
                  f"sha={sha(sp) if sp.is_file() else 'ABSENT'}")
            if not ok:
                fails.append(f"source pin mismatch {rel}")
            src_before[rel] = sha(sp) if sp.is_file() else None

    shutil.rmtree(SCRATCH, ignore_errors=True)
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped = seed_dir / "merged10-gpu0-crs-v2.seed.patch"
        raw = patch_paths["gpu-v2"].read_bytes().replace(b"0x05060000", b"0x05060001")
        assert raw != patch_paths["gpu-v2"].read_bytes(), "seed flip had no effect"
        flipped.write_bytes(raw)
        print(f"SEED flipped gpu-v2 copy at {flipped} (must FAIL rc1)")
        patch_paths["gpu-v2"] = flipped

    all_failures = []
    try:
        tm = build_tree("main")
        rcs, outs, failures = apply_seq_stop(tm, patch_paths, CANONICAL, "canon", 1)
        all_failures += failures
        print(f"CANONICAL-RCS {rcs}")
        if rcs != [0] * 15:
            fails.append(f"canonical rcs {rcs} != all 0 (regen pair substituted)")
        for tag, tok in [("memmap-reserved", "succeeded at 57 (offset -6 lines)"),
                         ("memmap-modem", "succeeded at 70 (offset 26 lines)"),
                         ("memmap-heap-fix", "succeeded at 100 (offset 6 lines)"),
                         ("xhci-input", "succeeded at 98 (offset 2 lines)"),
                         ("dwc3-host", "succeeded at 84 (offset 2 lines)")]:
            if tag in outs and tok not in outs[tag]:
                fails.append(f"canon {tag}: expected {tok!r}")
        for tag in ("gic-timer-fix-regen", "memmap-heap2-fix-regen"):
            if tag in outs and ("FAILED" in outs[tag] or "fuzz" in outs[tag]):
                fails.append(f"canon {tag}: regen must be clean fuzz0, got {outs[tag].strip()!r}")
        for s in SCRIPT_STEPS:
            print(f"SKIP NO-PATCH-FILE {s}")
        if len(rcs) == 15 and all(r == 0 for r in rcs):
            mm_pre = tm / MM_REL
            dsc_pre = tm / DSC_REL
            print(f"PRE-FD18 MM size={mm_pre.stat().st_size} sha={sha(mm_pre)} "
                  f"DSC size={dsc_pre.stat().st_size} sha={sha(dsc_pre)}")
            if pin_of(mm_pre) != MM_PRE_FD18:
                fails.append("pre-FD18 MM != LANE5 end (13937/8e35e293...)")
            if pin_of(dsc_pre) != DSC_PRE_FD18:
                fails.append("pre-FD18 DSC != LANE5 end (6006/c81bb8cb...)")
            rcs18, outs18, failures18 = apply_seq_stop(tm, patch_paths, FD18_CONT, "fd18", 1)
            all_failures += failures18
            print(f"FD18CONT-RCS {rcs18}")
            if rcs18 != [0] * 6:
                fails.append(f"FD18 cont rcs {rcs18} != all 0")
            if "D4" in outs18 and "succeeded at 168 (offset 67 lines)" not in outs18["D4"]:
                fails.append("FD18 D4: expected QTIMER succeeded at 168 (offset 67 lines)")
            for tok in ["succeeded at 108 (offset 5 lines).", "succeeded at 123 (offset 5 lines).",
                        "succeeded at 136 (offset 5 lines).", "succeeded at 153 (offset 5 lines).",
                        "succeeded at 161 (offset 5 lines)."]:
                if "D5" in outs18 and tok not in outs18["D5"]:
                    fails.append(f"FD18 D5: expected {tok!r}")
        print(f"FAILURES-COUNT {len(all_failures)}")
        for f in all_failures:
            print(f"FAILURES {f}")
            fails.append(f"replay failure verbatim: {f}")

        # --- Task 3: end markers on final copies (vs BUGLESSLANE4 tokens) ---
        def read_rel(rel):
            p = tm / rel
            return p.read_text(errors="replace") if p.is_file() else ""

        mm_text = read_rel(MM_REL)
        heap_exact = mm_text.count('{"DXE Heap",')
        heap_upper = mm_text.count('{"DXE Heap Upper",')
        heap_lines = [l for l in mm_text.splitlines() if "DXE Heap" in l and l.strip().startswith("{")]
        print(f"MARKER DXE-Heap-exact count={heap_exact} lines={heap_lines}")
        print(f"MARKER DXE-Heap-Upper count={heap_upper}")
        if heap_exact != 1 or heap_lines != [HEAP_RENAMED] or heap_upper != 0:
            fails.append(f"final DXE Heap markers heap={heap_exact} upper={heap_upper} lines={heap_lines}")
        for name in ["DRAM Above Kernel", "DRAM Above Kernel 2", "DRAM Above Kernel 3",
                     "DRAM Above Kernel 4", "DRAM Above Kernel 5",
                     "DRAM Above Payload", "DRAM Above Payload 2"]:
            c = mm_text.count(f'"{name}",')
            print(f"MARKER DRAM {name!r} count={c}")
            if c != 1:
                fails.append(f"final DRAM name {name!r} count {c} != 1")
        qt = [l for l in mm_text.splitlines() if '"QTIMER"' in l]
        print(f"MARKER QTIMER lines={qt} literal-0x00100000-count={mm_text.count('0x00100000')}")
        if qt != [QTIMER_NEW]:
            fails.append("final QTIMER line mismatch (expect literal 0x00100000 x1)")
        print(f"MARKER heap2-comment GCD-AUDIT count={mm_text.count('GCD-AUDIT (heap2 NEGATIVE)')}")
        if mm_text.count("GCD-AUDIT (heap2 NEGATIVE)") != 1:
            fails.append("final heap2 regen comment != x1")
        ph_text = read_rel(PH_REL)
        cntfrq_lines = [l for l in ph_text.splitlines() if "cntfrq_el0" in l]
        print(f"MARKER cntfrq_el0 lines-count={len(cntfrq_lines)} occurrences={ph_text.count('cntfrq_el0')} lines={cntfrq_lines}")
        print(f"MARKER cnthctl_el2 occurrences={ph_text.count('cnthctl_el2')} 19200000={ph_text.count('19200000')}")
        if len(cntfrq_lines) != 2 or ph_text.count("cntfrq_el0") != 2 \
                or ph_text.count("cnthctl_el2") != 2 or ph_text.count("19200000") != 1:
            fails.append("final el3 cntfrq_el0/cnthctl markers mismatch (expect lines x2)")
        dsl_text = read_rel(DSL_REL)
        print(f"MARKER DSL gpu-v2 {GPU_MARKER!r} count={dsl_text.count(GPU_MARKER)} 0x0000014C count={dsl_text.count('0x0000014C')}")
        if dsl_text.count(GPU_MARKER) != 1 or dsl_text.count("0x0000014C") != 1:
            fails.append("final gpu-v2 DSL marker mismatch (expect x1)")
        if seed and "0x05060001" not in dsl_text:
            fails.append("seed: flipped gpu marker 0x05060001 missing in DSL (seed ineffective)")
        dsc_text = read_rel(DSC_REL)
        print(f"MARKER gic-regen PcdArmArchTimerVirtIntrNum|19={dsc_text.count('PcdArmArchTimerVirtIntrNum|19')} "
              f"PcdArmArchTimerHypIntrNum|16={dsc_text.count('PcdArmArchTimerHypIntrNum|16')}")
        if dsc_text.count("PcdArmArchTimerVirtIntrNum|19") != 1 or dsc_text.count("PcdArmArchTimerHypIntrNum|16") != 1:
            fails.append("final gic regen PCD markers != x1/x1")
        rej = sorted(str(p.relative_to(tm)) for p in tm.rglob("*.rej"))
        print(f"REJ {rej}")
        if rej != []:
            fails.append(f"final rej unexpected {rej}")
        for rel, pin in sorted(POST_SHA.items()):
            p = tm / rel
            got = pin_of(p)
            print(f"POST-SHA {rel} size={got[0] if got else -1} sha={got[1] if got else 'ABSENT'}")
            if not seed and got != pin:
                fails.append(f"final post sha/size mismatch {rel}")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SCRATCH-CLEANED present={SCRATCH.exists()}")

    if SCRATCH.exists():
        fails.append("scratch still present after cleanup")
    for rel, before in src_before.items():
        sp = src_path(rel)
        now = sha(sp) if sp.is_file() else None
        if now != before:
            fails.append(f"source changed by harness: {rel}")
    for name, pin in ALL_PINS.items():
        if pin_of(PATCHDIR / name) != pin:
            fails.append(f"patches/ file changed by harness: {name}")

    print("checks: pin every patches/ file vs LANE1-8 + LANE5-regen-2 + NEW-SINCE-LANE1, "
          "audit tokens LANE1/4/5, 21 replay patch pins+headers/hunks, 11 source pins, "
          "canonical-18 fuzz0 (15 patch + 16-18 NO-PATCH-FILE, steps 9/12 regen) + FD18-cont "
          "stop-at-failure rc table + verbatim failures, pre-FD18 LANE5 ends, final markers "
          "(DXE Heap x1/Upper x0, DRAM names x1, QTIMER literal, cntfrq_el0 lines x2, gpu-v2 x1), "
          "rej empty, 11 post shas, sources/patches re-hash, scratch clean")
    print(f"ELAPSED-S {time.time() - t0:.1f}")
    if fails:
        for f in fails:
            print(f"FAIL: {f}")
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
