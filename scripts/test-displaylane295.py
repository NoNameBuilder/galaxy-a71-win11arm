#!/usr/bin/env python3
"""DISPLAYLANE295 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Upstream rotator/dp direct props vs FD17 kernel DTB.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane294.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). Kernel DTB from
embedded() unused_data (lane294 walk generalized); upstream sde.dtsi
single-file git show HEAD on local promisor clone tmp/srcdiff/a71-kernel;
DisplayDxe PE census regenerated in scratch copy. No edit this lane.
Task1 method: upstream rotator/dp direct props + child names verbatim.
Task2 method: DTB rot/dp inventories + kids + ref phandle hex pins.
Task3 method: cells/strs/rawbyte agreement (refs excluded plainly).
Task4 method: upstream-vs-DTB child-name census + equality flags.
Task5 fuzz: Random(0xD295) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229334 (fourth
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane295/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane295"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE295-KROT1"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

ARE4 = re.compile(rb"[\x20-\x7e]{4,}")
ARE2 = re.compile(rb"[\x20-\x7e]{2,}")
PANELRE = re.compile(r"<PanelName>([^<]*)</PanelName>")
BODIES_EXPECT = [
    ("VirtioDSI", 211892, 213851, "640", "480", "DSI Model (640x480 24bpp)", 213822, 213874),
    ("AMS622MR01", 224460, 226558, "1080", "1920", "LSI Single DSI Vidoe Mode Panel (1080x1920 24bpp)", 228737, 228802),
    ("AMB667UM06", 230033, 232374, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 234218, 234535),
    ("AMS667UK01", 235034, 237375, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 239219, 239479),
    ("AMS646UJ01", 239958, 242299, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 244143, 244397),
    ("AMS670TA01", 244854, 247193, "1080", "2400", "LSI Single DSI Command Mode Panel (1080x2400 24bpp)", 249037, 249207),
]
SP_TOKENS_EXPECT = {"samsung_panel_power_up": [196089], "samsung_panel_reset": [195554],
                    "samsung_panel_select_xml_data": [196532]}
PANELID_OFF = 255742
DDI_RUNS_EXPECT = [
    (196302, 196314, "ddi_id: 0x%x"),
    (197656, 197684, "read_ddi_id ++: num_panel=%d"),
    (197686, 197767, "read_ddi_id[%d]: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x type: 0x%02x color: 0x%02x"),
    (197769, 197783, "read_ddi_id --"),
    (197785, 197818, "read_ddi_id_cont ++: num_panel=%d"),
    (197820, 197875, "read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x"),
    (197877, 197896, "read_ddi_id_cont --"),
    (198148, 198169, "update_cmdline_ddi_id"),
    (252863, 252923, "Invalid padding data size:%d, size_item:%d smem_type:0x%04X."),
]
DDI_BYTE_OFFS = [196302, 197661, 197691, 197774, 197790, 197825, 197882, 198163, 252873]
READ_DDI_BYTE_OFFS = [197656, 197686, 197769, 197785, 197820, 197877]
DDI_TOKENS_EXPECT = {"read_ddi_id": 3, "read_ddi_id_cont": 3, "ddi_id": 1,
                     "update_cmdline_ddi_id": 1, "padding": 1}
NUM1_OFF, NUM2_OFF = 197672, 197806
NUM1_WIN512_STARTS = [197159, 197193, 197220, 197248, 197273, 197314, 197334, 197342, 197359, 197404,
    197427, 197470, 197478, 197506, 197542, 197568, 197576, 197604, 197616, 197634, 197656, 197686,
    197769, 197785, 197820, 197877, 197898, 197921, 197952, 197979, 198008, 198047, 198062, 198117, 198148]
NUM2_WIN512_STARTS = [197273, 197314, 197334, 197342, 197359, 197404, 197427, 197470, 197478, 197506,
    197542, 197568, 197576, 197604, 197616, 197634, 197656, 197686, 197769, 197785, 197820, 197877,
    197898, 197921, 197952, 197979, 198008, 198047, 198062, 198117, 198148, 198248, 198268, 198300]
REG_RUNS_IN_NUMWIN = [(197273, "%a [R%02xh] SIZE : %d START_ADDR : 0x%x"),
    (197314, "debug_read_register"), (197342, "%a [R%02xh] END"),
    (197576, "[R%02xh] response_size: %d")]
NAMETBL_PM10_EXPECT = [
    (255282, "VerticalSyncPulse"), (255328, "HorizontalLeftBorder"), (255374, "HorizontalRightBorder"),
    (255420, "VerticalTopBorder"), (255466, "VerticalBottomBorder"), (255512, "BorderColor"),
    (255558, "UnderflowColor"), (255604, "InvertDataPolarity"), (255650, "InvertVsyncPolairty"),
    (255696, "InvertHsyncPolarity"), (255742, "PanelId"), (255788, "DSIRefreshRate"),
    (255834, "DSIDynamicRefreshRates"), (255880, "DSIBitClockFrequency"), (255926, "DSILanes"),
    (255972, "DSICPhyMode"), (256018, "DSIChannelId"), (256064, "DSIVirtualId"),
    (256110, "DSIColorFormat"), (256156, "DSIPacketTransferHS"), (256202, "DSIClockHSForceRequest")]
LISTMAX_OFF = 196179
LISTMAX_WIN512_STARTS = [195639, 195686, 195732, 195780, 195809, 195849, 195902, 195947, 195989, 196020,
    196061, 196079, 196089, 196112, 196143, 196176, 196204, 196232, 196263, 196302, 196316, 196361,
    196393, 196414, 196445, 196491, 196517, 196525, 196532, 196562, 196593, 196606, 196628, 196672, 196685]
LISTMAX_KW_EXPECT = {"max": (1, 1), "index": (0, 0), "count": (0, 0), "list": (1, 1),
    "loop": (0, 0), "idx": (0, 0), "num": (4, 4), "next": (1, 1), "found": (1, 1),
    "matched": (1, 1), "choose": (1, 1), "last": (1, 1)}
LISTMAX_ITER_RUNS_EXPECT = [
    (196361, 196391, "%a: panel is matched : num(%d)"),
    (196414, 196443, "%a: found supported panel: %d"),
    (196445, 196489, "%a: can not find supported panel, NEXT..: %d"),
    (196491, 196515, "%a: choose last panel %d")]
CONT_RUNS_EXPECT = [
    (197785, 197818, "read_ddi_id_cont ++: num_panel=%d"),
    (197820, 197875, "read_ddi_id_cont: id1: 0x%02x, id2: 0x%02x, id3: 0x%02x"),
    (197877, 197896, "read_ddi_id_cont --")]
CONT_WIN256_STARTS = {
    197785: [197506, 197542, 197568, 197576, 197604, 197616, 197634, 197656, 197686, 197769,
             197785, 197820, 197877, 197898, 197921, 197952, 197979, 198008],
    197820: [197542, 197568, 197576, 197604, 197616, 197634, 197656, 197686, 197769, 197785,
             197820, 197877, 197898, 197921, 197952, 197979, 198008, 198047, 198062],
    197877: [197616, 197634, 197656, 197686, 197769, 197785, 197820, 197877, 197898, 197921,
             197952, 197979, 198008, 198047, 198062, 198117]}
UPD_RUN = (198148, 198169, "update_cmdline_ddi_id")
UPD_WIN384_STARTS = [197686, 197769, 197785, 197820, 197877, 197898, 197921, 197952, 197979, 198008,
    198047, 198062, 198117, 198148, 198248, 198268, 198300, 198322, 198349, 198370, 198441, 198462,
    198473, 198513]
UPD_KW_EXPECT = {"bootarg": (0, 0), "cmdline": (2, 2), "kernel": (0, 0), "boot": (2, 2),
                 "arg": (0, 0), "lcd_id": (3, 3)}
I2C_CENSUS_EXPECT = {
    "DSII2CFrequency": (1, 259836), "DSII2CGSBIPort": (1, 259882), "DSII2CI2CNumOfSlaves": (1, 259790),
    "DSII2COffsetLength": (1, 259928), "DSII2CSlaveAddressList": (1, 259744),
    "DynamicEDIDI2CFrequency": (1, 260158), "DynamicEDIDI2CGSBIPort": (1, 260204),
    "DynamicEDIDI2CSlaveAddress": (1, 260112), "I2C": (5, 215649), "I2CDriver_Init": (5, 215253),
    "I2CInitSequence": (2, 183052), "I2CPanelSendCommandSequence": (1, 249751),
    "I2CTermSequence": (2, 183068), "eI2cStatus": (1, 249862), "gQcomI2CProtocolGuid": (1, 249651),
    "i2c": (2, 206216), "i2c_write": (1, 249824)}
I2C_CLASS_COUNTS_EXPECT = {"address/config-field": 8, "sequence": 3, "driver/protocol/status": 3,
                           "read-write": 1, "bus-standalone/other": 2}
REG_CENSUS_EXPECT = {"Register": (1, 215558), "Unregister": (2, 173968),
                     "debug_read_register": (1, 197314), "register": (1, 174138)}
ENTRY_HEX_EXPECT = {
    255696: "496e766572744873796e63506f6c6172697479000000000000000000130004000000448604000000000004000000",
    255742: "50616e656c4964000000000000000000000000000000000000000000070002000000c48b04000000000004000000",
    255788: "445349526566726573685261746500000000000000000000000000000e0002000000908704000000000004000000"}
ENTRY_NAME_EXPECT = {255696: "InvertHsyncPolarity", 255742: "PanelId", 255788: "DSIRefreshRate"}
LCD_RUNS_EXPECT = [
    (196393, 196412, "%a: lcd_id : 0x%06x"),
    (198117, 198146, "%a: ndx=%d, Append lcd_id :%a"),
    (198248, 198258, " lcd_id=0x"),
    (198268, 198279, " lcd_id2=0x")]
UPD256_STARTS = [197877, 197898, 197921, 197952, 197979, 198008, 198047, 198062, 198117, 198148,
                 198248, 198268, 198300, 198322, 198349, 198370]
BODY_I2C_EXPECT = {
    "VirtioDSI": [], "AMS622MR01": [],
    "AMB667UM06": [("DSIBitClockFrequency", "1176500000")],
    "AMS667UK01": [("DSIBitClockFrequency", "1200000000")],
    "AMS646UJ01": [("DSIBitClockFrequency", "1200000000")],
    "AMS670TA01": [("DSIBitClockFrequency", "1200000000")]}
SAL_RUN = (259744, 259766, "DSII2CSlaveAddressList")
SAL_WIN192_STARTS = [259560, 259606, 259652, 259698, 259744, 259790, 259836, 259882, 259928]
DSII2C_TOK_OFFS = {"DSII2CSlaveAddressList": 259744, "DSII2CI2CNumOfSlaves": 259790,
    "DSII2CFrequency": 259836, "DSII2CGSBIPort": 259882, "DSII2COffsetLength": 259928,
    "DynamicEDIDI2CSlaveAddress": 260112, "DynamicEDIDI2CFrequency": 260158,
    "DynamicEDIDI2CGSBIPort": 260204}
BITCLOCK_OFFS = [231784, 231833, 236785, 236834, 241709, 241758, 246603, 246652, 255880]
BITCLOCK_CLOSE_OFFS = [231831, 236832, 241756, 246650]
BITCLOCK_NT_RUN = (255880, 255900, "DSIBitClockFrequency")
BODY_BITCLOCK_EXPECT = {"VirtioDSI": None, "AMS622MR01": None, "AMB667UM06": 1176500000,
    "AMS667UK01": 1200000000, "AMS646UJ01": 1200000000, "AMS670TA01": 1200000000}
BITCLOCK_VALUES_EXPECT = {"1176500000": 1, "1200000000": 3}
LCD2_RUN = (198268, 198279, " lcd_id2=0x")
LCD1FRAG_RUN = (198248, 198258, " lcd_id=0x")
LCD2_WIN384_STARTS = [197877, 197898, 197921, 197952, 197979, 198008, 198047, 198062, 198117, 198148,
    198248, 198268, 198300, 198322, 198349, 198370, 198441, 198462, 198473, 198513, 198552]
UPD512_STARTS = [197634, 197656, 197686, 197769, 197785, 197820, 197877, 197898, 197921, 197952,
    197979, 198008, 198047, 198062, 198117, 198148, 198248, 198268, 198300, 198322, 198349, 198370,
    198441, 198462, 198473, 198513, 198552]
SAL_PM5_EXPECT = [(259514, "DSIDataStrengthLP"), (259560, "DSIDataStrengthHS"),
    (259606, "DSIClockStrengthHS"), (259652, "DSIInitSequence"), (259698, "DSITermSequence"),
    (259744, "DSII2CSlaveAddressList"), (259790, "DSII2CI2CNumOfSlaves"),
    (259836, "DSII2CFrequency"), (259882, "DSII2CGSBIPort"), (259928, "DSII2COffsetLength"),
    (259974, "I2CInitSequence")]
AP_INNER_EXPECT = [
    ("AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5", 7367731322),
    ("_FirmwareInfo_Samfw.com.txt", 719)]
AP_TAR_EXPECT = [("boot.img.lz4", 17972985), ("recovery.img.lz4", 31707720), ("dtbo.img.lz4", 870998),
    ("userdata.img.lz4", 1568179110), ("persist.img.lz4", 1651), ("misc.bin.lz4", 2530),
    ("vbmeta.img.lz4", 3339), ("vbmeta_samsung.img.lz4", 2588), ("metadata.img.lz4", 1287),
    ("super.img.lz4", 4963065115), ("meta-data/fota.zip", 785908564)]
VENDOR_MATCHES_EXPECT = [
    "/etc/VslMesDetector", "/etc/qdcm_calib_data_ss_dsi_panel_S6E3FA9_AMB667UM06_FHD.xml",
    "/lib/libOmxAmrwbplusDec.so", "/lib64/libOmxAmrwbplusDec.so",
    "/bin/hw/vendor.display.color@1.0-service", "/bin/hw/vendor.qti.hardware.display.allocator-service",
    "/etc/VslMesDetector/MesDetectorBlur.tflite", "/etc/VslMesDetector/MesDetectorLowlight.tflite",
    "/etc/VslMesDetector/MesDetectorNoise.tflite", "/etc/data/dsi_config.xml",
    "/etc/init/vendor.display.color@1.0-service.rc",
    "/etc/init/vendor.qti.hardware.display.allocator-service.rc",
    "/lib/hw/android.hardware.graphics.mapper@3.0-impl-qti-display.so",
    "/lib/hw/android.hardware.graphics.mapper@4.0-impl-qti-display.so",
    "/lib64/hw/android.hardware.graphics.mapper@3.0-impl-qti-display.so",
    "/lib64/hw/android.hardware.graphics.mapper@4.0-impl-qti-display.so",
    "/etc/init/hw/init.samsung.display.rc",
    "/etc/vintf/manifest/android.hardware.graphics.composer-qti-display.xml",
    "/etc/vintf/manifest/android.hardware.graphics.mapper-impl-qti-display.xml",
    "/etc/vintf/manifest/vendor.qti.hardware.display.allocator-service.xml"]
MODEL_PATHS_EXPECT = ["/etc/qdcm_calib_data_ss_dsi_panel_S6E3FA9_AMB667UM06_FHD.xml"]
TARGETS_EXPECT = {
    "/etc/data/dsi_config.xml": (689, 56533, 14, 26833),
    "/etc/qdcm_calib_data_ss_dsi_panel_S6E3FA9_AMB667UM06_FHD.xml": (945, 3592504, 878, 36427)}
DT_ENTRIES_EXPECT = [(288, 282518), (282806, 280829), (563635, 299663), (863298, 299827),
    (1163125, 303235), (1466360, 288485), (1754845, 289105), (2043950, 303403)]
KROT1_EXPECT = (('rot', (('compatible', ('strs', ('qcom,sde_rotator',))), ('qcom,mdss-rot-mode', ('cells', (1,))), ('qcom,mdss-highest-bank-bit', ('cells', (1,))), ('qcom,msm-bus,name', ('strs', ('mdss_rotator',))), ('qcom,msm-bus,num-cases', ('cells', (3,))), ('qcom,msm-bus,num-paths', ('cells', (1,))), ('rot-vdd-supply', ('refs', ('&mdss_core_gdsc',))), ('qcom,supply-names', ('strs', ('rot-vdd',))), ('interrupt-parent', ('refs', ('&mdss_mdp',))), ('interrupts', ('cells', (2, 0))), ('power-domains', ('refs', ('&mdss_mdp',))), ('qcom,mdss-rot-vbif-qos-setting', ('cells', (3, 3, 3, 3, 3, 3, 3, 3))), ('qcom,mdss-rot-vbif-memtype', ('cells', (3, 3))), ('qcom,mdss-rot-cdp-setting', ('cells', (1, 1))), ('qcom,mdss-rot-qos-lut', ('cells', (0, 0, 0, 0))), ('qcom,mdss-rot-danger-lut', ('cells', (0, 0))), ('qcom,mdss-rot-safe-lut', ('cells', (65535, 65535))), ('qcom,mdss-rot-qos-cpu-mask', ('cells', (15,))), ('qcom,mdss-rot-qos-cpu-dma-latency', ('cells', (75,))), ('qcom,mdss-default-ot-rd-limit', ('cells', (32,))), ('qcom,mdss-default-ot-wr-limit', ('cells', (32,))), ('qcom,mdss-sbuf-headroom', ('cells', (20,))), ('cache-slice-names', ('strs', ('rotator',))), ('cache-slices', ('refs', ('&llcc', '4')))), ()), ('dp', (('cell-index', ('cells', (0,))), ('compatible', ('strs', ('qcom,dp-display',))), ('vdda-1p2-supply', ('refs', ('&pm6150l_l3',))), ('vdda-0p9-supply', ('refs', ('&pm6150_l4',))), ('interrupt-parent', ('refs', ('&mdss_mdp',))), ('interrupts', ('cells', (12, 0))), ('qcom,aux-cfg0-settings', ('raw', '[20 00]')), ('qcom,aux-cfg1-settings', ('raw', '[24 13 23 1d]')), ('qcom,aux-cfg2-settings', ('raw', '[28 24]')), ('qcom,aux-cfg3-settings', ('raw', '[2c 00]')), ('qcom,aux-cfg4-settings', ('raw', '[30 0a]')), ('qcom,aux-cfg5-settings', ('raw', '[34 26]')), ('qcom,aux-cfg6-settings', ('raw', '[38 0a]')), ('qcom,aux-cfg7-settings', ('raw', '[3c 03]')), ('qcom,aux-cfg8-settings', ('raw', '[40 bb]')), ('qcom,aux-cfg9-settings', ('raw', '[44 03]')), ('qcom,max-pclk-frequency-khz', ('cells', (675000,))), ('qcom,ext-disp', ('refs', ('&ext_disp',))), ('qcom,usbplug-cc-gpio', ('refs', ('&tlmm', '104', '0'))), ('pinctrl-names', ('strs', ('mdss_dp_active', 'mdss_dp_sleep'))), ('pinctrl-0', ('refs', ('&sde_dp_usbplug_cc_active',))), ('pinctrl-1', ('refs', ('&sde_dp_usbplug_cc_suspend',)))), ('qcom,ctrl-supply-entries', 'qcom,phy-supply-entries', 'qcom,core-supply-entries')))
KROT2_EXPECT = (('rot', ('#list-cells', 'cache-slice-names', 'cache-slices', 'clock-names', 'clocks', 'compatible', 'interrupt-parent', 'interrupts', 'phandle', 'power-domains', 'qcom,mdss-default-ot-rd-limit', 'qcom,mdss-default-ot-wr-limit', 'qcom,mdss-highest-bank-bit', 'qcom,mdss-rot-cdp-setting', 'qcom,mdss-rot-danger-lut', 'qcom,mdss-rot-mode', 'qcom,mdss-rot-qos-cpu-dma-latency', 'qcom,mdss-rot-qos-cpu-mask', 'qcom,mdss-rot-qos-lut', 'qcom,mdss-rot-safe-lut', 'qcom,mdss-rot-vbif-memtype', 'qcom,mdss-rot-vbif-qos-setting', 'qcom,mdss-sbuf-headroom', 'qcom,msm-bus,name', 'qcom,msm-bus,num-cases', 'qcom,msm-bus,num-paths', 'qcom,msm-bus,vectors-KBps', 'qcom,supply-names', 'reg', 'reg-names', 'rot-vdd-supply'), ('qcom,rot-reg-bus', 'qcom,smmu_rot_unsec_cb', 'qcom,smmu_rot_sec_cb'), (('interrupt-parent', '0000019e'), ('power-domains', '0000019e'), ('rot-vdd-supply', '000000c3'))), ('dp', ('cell-index', 'clock-names', 'clocks', 'compatible', 'interrupt-parent', 'interrupts', 'phandle', 'pinctrl-0', 'pinctrl-1', 'pinctrl-names', 'qcom,aux-cfg0-settings', 'qcom,aux-cfg1-settings', 'qcom,aux-cfg2-settings', 'qcom,aux-cfg3-settings', 'qcom,aux-cfg4-settings', 'qcom,aux-cfg5-settings', 'qcom,aux-cfg6-settings', 'qcom,aux-cfg7-settings', 'qcom,aux-cfg8-settings', 'qcom,aux-cfg9-settings', 'qcom,ext-disp', 'qcom,max-pclk-frequency-khz', 'qcom,usbplug-cc-gpio', 'reg', 'reg-names', 'vdda-0p9-supply', 'vdda-1p2-supply'), ('qcom,ctrl-supply-entries', 'qcom,phy-supply-entries', 'qcom,core-supply-entries'), (('interrupt-parent', '0000019e'), ('pinctrl-0', '000001a4'), ('pinctrl-1', '000001a5'), ('qcom,ext-disp', '000001a3'), ('vdda-0p9-supply', '000001a1'), ('vdda-1p2-supply', '000001a0'))))
KROT3_EXPECT = ((('rot', 'compatible'), ('rot', 'qcom,mdss-rot-mode'), ('rot', 'qcom,mdss-highest-bank-bit'), ('rot', 'qcom,msm-bus,name'), ('rot', 'qcom,msm-bus,num-cases'), ('rot', 'qcom,msm-bus,num-paths'), ('rot', 'qcom,supply-names'), ('rot', 'interrupts'), ('rot', 'qcom,mdss-rot-vbif-qos-setting'), ('rot', 'qcom,mdss-rot-vbif-memtype'), ('rot', 'qcom,mdss-rot-cdp-setting'), ('rot', 'qcom,mdss-rot-qos-lut'), ('rot', 'qcom,mdss-rot-danger-lut'), ('rot', 'qcom,mdss-rot-safe-lut'), ('rot', 'qcom,mdss-rot-qos-cpu-mask'), ('rot', 'qcom,mdss-rot-qos-cpu-dma-latency'), ('rot', 'qcom,mdss-default-ot-rd-limit'), ('rot', 'qcom,mdss-default-ot-wr-limit'), ('rot', 'qcom,mdss-sbuf-headroom'), ('rot', 'cache-slice-names'), ('dp', 'cell-index'), ('dp', 'compatible'), ('dp', 'interrupts'), ('dp', 'qcom,aux-cfg0-settings'), ('dp', 'qcom,aux-cfg1-settings'), ('dp', 'qcom,aux-cfg2-settings'), ('dp', 'qcom,aux-cfg3-settings'), ('dp', 'qcom,aux-cfg4-settings'), ('dp', 'qcom,aux-cfg5-settings'), ('dp', 'qcom,aux-cfg6-settings'), ('dp', 'qcom,aux-cfg7-settings'), ('dp', 'qcom,aux-cfg8-settings'), ('dp', 'qcom,aux-cfg9-settings'), ('dp', 'qcom,max-pclk-frequency-khz'), ('dp', 'pinctrl-names')), ())
KROT4_EXPECT = (('rot', (), ('qcom,rot-reg-bus', 'qcom,smmu_rot_unsec_cb', 'qcom,smmu_rot_sec_cb'), False), ('dp', ('qcom,ctrl-supply-entries', 'qcom,phy-supply-entries', 'qcom,core-supply-entries'), ('qcom,ctrl-supply-entries', 'qcom,phy-supply-entries', 'qcom,core-supply-entries'), True))
SEED_OFF = 229334

class CaseTimeout(Exception):
    pass

def _alarm(signum, frame): raise CaseTimeout()

def sha(b): return hashlib.sha256(b).hexdigest()
def ck(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
    return cond
def a8(x): return (x + 7) & ~7
def find_all(b, pat):
    out, i = [], 0
    while True:
        j = b.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1
def embedded(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d
def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext: return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)
def walk(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end: break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pl = blob[q + 4:q + ss]; secs.append((st, q + 4, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(),
                         type=blob[p + 0x12], size=size, name=name, secs=secs,
                         raw=blob[p:p + size]))
        p = a8(p + size)
    return rows
def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def pe_of(row):
    for s, o, d in row["secs"]:
        if s == 0x10: return d, o
    return None, None
def a_runs(blob):
    return [(mm.start(), mm.end(), mm.group().decode("ascii")) for mm in ARE4.finditer(blob)]
def xml_runs_of(blob):
    out = []
    for s, e, t in a_runs(blob):
        if e - s >= 500 and "<?xml" in t:
            pm = PANELRE.search(t)
            out.append((s, e, pm.group(1) if pm else None))
    return sorted(out)
def are2_runs(blob):
    return [(mm.start(), mm.end(), mm.group().decode("ascii", "replace")) for mm in ARE2.finditer(blob)]
def u32(blob, o): return struct.unpack_from("<I", blob, o)[0]
def aligned_pairs(blob, lo=240, hi=8192):
    return [(o, u32(blob, o), u32(blob, o + 4)) for o in range(0, len(blob) - 7, 4)
            if lo <= u32(blob, o) <= hi and lo <= u32(blob, o + 4) <= hi]
def bodies_of(blob):
    out = []
    for s, e, name in xml_runs_of(blob):
        txt = blob.find(b"</DSIInitSequence>", s)
        seg = blob[s:(txt + 18) if txt >= 0 else e].decode("ascii", "replace")
        dm = re.search(r"<PanelDescription>([^<]*)", seg)
        hm = re.search(r"<HorizontalActive[^>]*>([^<]*)", seg)
        vm = re.search(r"<VerticalActive[^>]*>([^<]*)", seg)
        op = blob.find(b"<DSIInitSequence>", s)
        out.append((name, s, e, hm.group(1) if hm else None, vm.group(1) if vm else None,
                    dm.group(1) if dm else None, op, (txt + 18) if txt >= 0 else None))
    return out
def run_at(runs, o):
    for s, e, t in runs:
        if s <= o < e: return (s, e, t)
    return None
def win_runs(runs, centre, half):
    lo, hi = centre - half, centre + half
    return lo, hi, [(s, e, t) for s, e, t in runs if e > lo and s < hi]
def sp_tokens(blob):
    runs = a_runs(blob); out = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if "samsung_panel" in w.lower():
                out.setdefault(w, []).append(s + mm.start())
    return {k: sorted(v) for k, v in sorted(out.items())}
def panel_tokens(blob):
    runs = a_runs(blob); cnt = Counter(); first = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if "panel" in w.lower():
                cnt[w] += 1; first.setdefault(w, s + mm.start())
    return {w: (cnt[w], first[w]) for w in cnt}
def id_tokens_of(wruns):
    return sorted({w for s, e, t in wruns for w in re.findall(r"[A-Za-z0-9_]+", t) if "id" in w.lower()})
def hex_runs_of(wruns):
    return [(s, re.findall(r"0[xX][0-9a-fA-F]+", t)) for s, e, t in wruns
            if re.search(r"0[xX][0-9a-fA-F]+", t)]
def substr_token_counts(runs, sub):
    cnt = Counter()
    for s, e, t in runs:
        for w in re.findall(r"[A-Za-z0-9_]+", t):
            if sub in w.lower(): cnt[w] += 1
    return dict(cnt)
def token_census(runs, sub):
    cnt = Counter(); first = {}
    for s, e, t in runs:
        for mm in re.finditer(r"[A-Za-z0-9_]+", t):
            w = mm.group()
            if sub in w.lower(): cnt[w] += 1; first.setdefault(w, s + mm.start())
    return {w: (cnt[w], first[w]) for w in sorted(cnt)}
def i2c_classify(tok):
    if any(k in tok for k in ("SlaveAddress", "Frequency", "GSBIPort", "OffsetLength", "NumOfSlaves")):
        return "address/config-field"
    if any(k in tok for k in ("InitSequence", "TermSequence", "SendCommandSequence")):
        return "sequence"
    if tok in ("I2CDriver_Init", "gQcomI2CProtocolGuid", "eI2cStatus"):
        return "driver/protocol/status"
    if tok == "i2c_write": return "read-write"
    return "bus-standalone/other"
XML_I2C_RE = re.compile(r"<([A-Za-z0-9_]*?(?:I2C|Slave|Address|Frequency|GSBI)[A-Za-z0-9_]*)[^>]*>([^<]*)", re.I)
def xml_i2c_fields(seg_bytes):
    return XML_I2C_RE.findall(seg_bytes.decode("ascii", "replace"))
def vendor_path_class(p):
    low = p.lower()
    if "qdcm_calib" in low or low.endswith("dsi_config.xml"): return "panel-xml(filename)"
    if "mesdetector" in low or "amrwbplusdec" in low: return "false-lexical(sde-substring)"
    return "driver/service(filename)"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        signal.signal(signal.SIGALRM, _alarm)
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        r = next(x for x in rows if x["name"] == "DisplayDxe")
        pe0, pe_off = pe_of(r)
        SCRATCH.mkdir(parents=True, exist_ok=True)
        base_path = SCRATCH / "DisplayDxePE-baseline.bin"; base_path.write_bytes(pe0)
        pe = base_path.read_bytes()
        match = (r["guid"] == DD_GUID and r["type"] == DD_TYPE and r["size"] == DD_FFS
                 and pe == pe0 and len(pe) == DD_PE_LEN and sha(pe) == DD_PE_SHA)
        print(f"PE-EXTRACT DisplayDxe guid={r['guid']} type={hex(r['type'])} FFS={r['size']} PElen={len(pe)} PEsha={sha(pe)} scratch={base_path} MATCH={match}")
        ck(match, f"DisplayDxe PE(from scratch copy) len=323584 sha={DD_PE_SHA} MATCH={match}")
        if EXT_EFI.exists():
            ck(EXT_EFI.read_bytes() == pe, "tree DisplayDxe.efi byte-identical to FD17 PE")
        runs4 = a_runs(pe)
        bodies = bodies_of(pe)
        ck(bodies == BODIES_EXPECT, f"6 bodies anchor n={len(bodies)}")
        # ---- task1: upstream rotator/dp direct props verbatim ----
        import subprocess as sp295
        raw295 = sp295.run(["git", "-C", "tmp/srcdiff/a71-kernel", "show", "HEAD:arch/arm64/boot/dts/qcom/sdmmagpie-sde.dtsi"], capture_output=True, check=True).stdout
        txt295 = raw295.decode("ascii", "replace")
        def nodeprops295(txt295, label295):
            start295 = txt295.index(label295 + ":")
            ob295 = txt295.index("{", start295)
            depth295 = 0
            opened295 = False
            out295, kids295 = [], []
            for line295 in txt295[ob295:].splitlines():
                s295 = line295.strip()
                if depth295 == 1 and s295 and not s295.startswith("//"):
                    m295 = re.match(r'^([A-Za-z0-9,_\-\.]+)\s*=\s*(<[^>]*>|"[^"]*"|[^;]+);', s295)
                    if m295:
                        n295, v295 = m295.group(1), m295.group(2).strip()
                        if v295.startswith("<"):
                            toks295 = v295[1:-1].split()
                            try:
                                out295.append((n295, ("cells", tuple(int(t295, 0) for t295 in toks295))))
                            except ValueError:
                                out295.append((n295, ("refs", tuple(toks295))))
                        elif v295.startswith('"'):
                            out295.append((n295, ("strs", tuple(re.findall(r'"([^"]*)"', v295)))))
                        else:
                            out295.append((n295, ("raw", v295)))
                    else:
                        km295 = re.match(r'^([A-Za-z0-9,_\-\.@]+)\s*\{', s295)
                        if km295:
                            kids295.append(km295.group(1))
                depth295 += line295.count("{") - line295.count("}")
                if "{" in line295:
                    opened295 = True
                if opened295 and depth295 == 0:
                    break
            return tuple(out295), tuple(kids295)
        LAB295 = (("rot", "mdss_rotator"), ("dp", "sde_dp"))
        up295 = tuple((k295,) + nodeprops295(txt295, l295) for k295, l295 in LAB295)
        krot1_295 = up295
        print(f"KROT1 {[(k295, len(p295), len(kd295)) for k295, p295, kd295 in up295]}")
        print("KROT1-VERDICT plainly: upstream sde.dtsi direct-prop tuples + child-block names for mdss_rotator (24 props, 0 inline kids as generated) and sde_dp (22 props, 3 supply-entry kids as generated) pinned verbatim - rotator children/reg live outside sde.dtsi, dp aux-cfg byte arrays present as raw-kind props")
        ck(krot1_295 == KROT1_EXPECT, "upstream rot/dp props verbatim")
        # ---- task2: DTB rot/dp inventories + kids + ref hex ----
        dtb295 = dec.unused_data
        fh295 = struct.unpack_from(">10I", dtb295, 0)
        sb295 = dtb295[fh295[2]:fh295[2] + fh295[9]]
        strb295 = dtb295[fh295[3]:fh295[3] + fh295[8]]
        def sname295(off295):
            end295 = strb295.find(bytes([0]), off295)
            return strb295[off295:end295].decode("ascii", "replace")
        PATHS295 = (("rot", "/soc/qcom,mdss_rotator@ae00000"), ("dp", "/soc/qcom,dp_display@0"))
        want295 = {p295 for _, p295 in PATHS295}
        dtbmap295 = {p295: {} for p295 in want295}
        dtkids295 = {p295: [] for p295 in want295}
        pos295, stack295 = 0, []
        while pos295 + 4 <= len(sb295):
            tk295, = struct.unpack_from(">I", sb295, pos295)
            pos295 += 4
            if tk295 == 1:
                end295 = sb295.find(bytes([0]), pos295)
                nm295 = sb295[pos295:end295].decode("ascii", "replace")
                par295 = "/".join(stack295)
                if par295 in want295:
                    dtkids295[par295].append(nm295)
                stack295.append(nm295)
                pos295 = (end295 + 4) & ~3
            elif tk295 == 2:
                stack295.pop()
            elif tk295 == 3:
                ln295, noff295 = struct.unpack_from(">II", sb295, pos295)
                pos295 += 8
                p295 = "/".join(stack295)
                if p295 in want295:
                    dtbmap295[p295][sname295(noff295)] = sb295[pos295:pos295 + ln295]
                pos295 += (ln295 + 3) & ~3
            elif tk295 == 9:
                break
            else:
                break
        krot2_295 = tuple((k295, tuple(sorted(dtbmap295[p295].keys())), tuple(dtkids295[p295]), tuple(sorted((n295, dtbmap295[p295][n295].hex()) for n295 in dtbmap295[p295] if n295.endswith("-supply") or n295 in ("interrupt-parent", "power-domains", "qcom,ext-disp", "pinctrl-0", "pinctrl-1")))) for k295, p295 in PATHS295)
        print(f"KROT2 {[(k295, len(n295), kd295) for k295, n295, kd295, _ in krot2_295]}")
        print("KROT2-VERDICT plainly: DTB rotator/dp_display prop inventories (31/27 as generated, lanes257/258 counts) + direct-kid lists + supply/parent/pinctrl/ext phandle hex pins verbatim (rot-vdd 0xc3 gdsc lane257, mdss_mdp-parent 0x19e both nodes, dp ext-disp 0x1a3 lane259, pinctrl 0x1a4/0x1a5)")
        ck(krot2_295 == KROT2_EXPECT, "DTB rot/dp inventories verbatim")
        # ---- task3: agreement cells/strs/rawbyte ----
        def cellt295(v295):
            return tuple(struct.unpack_from(">I", v295, i295)[0] for i295 in range(0, len(v295) - 3, 4)) if len(v295) % 4 == 0 else None
        def strt295(v295):
            return tuple(s295.decode("ascii", "replace") for s295 in v295.split(bytes([0])) if s295)
        agree295, disagree295 = [], []
        for (k295, p295), (_, uprops295, _) in zip(PATHS295, up295):
            for n295, (kind295, uval295) in uprops295:
                if n295 not in dtbmap295[p295]:
                    disagree295.append((k295, n295, "absent-dtb"))
                elif kind295 == "cells":
                    ok295 = cellt295(dtbmap295[p295][n295]) == uval295
                    (agree295 if ok295 else disagree295).append((k295, n295) if ok295 else (k295, n295, "cells"))
                elif kind295 == "strs":
                    ok295 = strt295(dtbmap295[p295][n295]) == uval295
                    (agree295 if ok295 else disagree295).append((k295, n295) if ok295 else (k295, n295, "strs"))
                elif kind295 == "raw":
                    try:
                        ub295 = bytes(int(t295, 16) for t295 in uval295.strip("[]").split())
                        ok295 = dtbmap295[p295][n295] == ub295
                    except ValueError:
                        ok295 = False
                    (agree295 if ok295 else disagree295).append((k295, n295) if ok295 else (k295, n295, "raw"))
        krot3_295 = (tuple(agree295), tuple(disagree295))
        print(f"KROT3 agree={len(agree295)} disagree={disagree295}")
        print("KROT3-VERDICT plainly: upstream-vs-DTB agreement for rotator/dp direct props as generated (cells/strs value-exact incl. rot QoS LUT cells lane257, dp aux-cfg0..9 byte arrays compared as bytes; label-ref props excluded from value compare plainly, pinned as hex in task2); any disagree row pinned with node+prop+kind")
        ck(krot3_295 == KROT3_EXPECT, "rot/dp agreement verbatim")
        # ---- task4: kid census upstream vs DTB ----
        krot4_295 = tuple((k295, tuple(kd295), tuple(dtkids295[p295]), tuple(kd295) == tuple(dtkids295[p295])) for (k295, _, kd295), (_, p295) in zip(up295, PATHS295))
        print(f"KROT4 {krot4_295}")
        print("KROT4-VERDICT plainly: child-block census upstream-vs-DTB as generated (dp supply-entry kids identical both sides expected from task1/2 lists; rotator kids DTB-only since upstream sde.dtsi rotator block carries no inline children - rot-reg-bus/smmu_rot_*_cb come from other dtsi files) - kid equality flags pinned verbatim")
        ck(krot4_295 == KROT4_EXPECT, "rot/dp kid census verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} up_nodes={[(k295, len(p295)) for k295, p295, kd295 in up295]} "
              f"agree={len(agree295)} disagree={disagree295}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and krot1_295 == KROT1_EXPECT and krot3_295 == KROT3_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD295)
        print(f"FUZZ-START Random(0xD295)=Random({0xD295}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
        violations, ok_cases, t0 = [], 0, time.monotonic()
        for idxc in range(12):
            case_seed = master.getrandbits(32); crng = random.Random(case_seed)
            kind = ["flip1", "flipN", "trunc", "flip1"][idxc % 4]
            mut = bytearray(pe); offsets, trunc_to = [], None
            if kind == "trunc":
                trunc_to = crng.randrange(173701, 220601); mut = mut[:trunc_to]; offsets = [trunc_to]
            else:
                nflip = 1 if kind == "flip1" else crng.randrange(2, 9)
                offsets = sorted(crng.sample(range(173700, 250000), nflip))
                for o in offsets: mut[o] = (mut[o] + crng.randrange(1, 256)) & 0xFF
            mut = bytes(mut)
            sp = SCRATCH / f"fuzz-{idxc:02d}-DisplayDxePE.bin"; sp.write_bytes(mut)
            signal.setitimer(signal.ITIMER_REAL, 2.0)
            try:
                back = sp.read_bytes()
                r1, r2 = are2_runs(back), are2_runs(back)
                b1, b2 = bodies_of(back), bodies_of(back)
                p1, p2 = panel_tokens(back), panel_tokens(back)
                a1 = aligned_pairs(back)
                nonov = all(r1[i][1] <= r1[i + 1][0] for i in range(len(r1) - 1))
                checks = {
                    "scratch_sha_stable": back == mut and sha(back) == sha(mut),
                    "rescan_stable": r1 == r2 and b1 == b2 and p1 == p2,
                    "runs_nonoverlap_sorted": nonov and all(r1[i][0] < r1[i + 1][0] for i in range(len(r1) - 1)),
                    "runs_within_len_ge2": all(0 <= s < e <= len(back) and e - s >= 2 for s, e, t in r1),
                    "bodies_within_len": all(0 <= b[1] < b[2] <= len(back) for b in b1),
                    "panel_tokens_bounded": all(0 <= f < len(back) and 1 <= c for c, f in p1.values()),
                    "aligned_bounded": len(a1) <= max(1, len(back) // 8) and all(o % 4 == 0 and o + 8 <= len(back) for o, x, y in a1),
                }
                bad = [k for k, v in checks.items() if not v]
                if bad: violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"invariant:{bad}"))
                else: ok_cases += 1
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} mut_len={len(mut)} sha={sha(mut)} checks={checks} runs={len(r1)} bodies={len(b1)} panel_toks={len(p1)} aligned={len(a1)} status={'VIOLATION:' + str(bad) if bad else 'ok'}")
            except CaseTimeout:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error="HANG>2s FINDING"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=HANG-FINDING")
            except Exception as e:
                violations.append(dict(case=idxc, kind=kind, seed=case_seed, offsets=offsets, trunc_to=trunc_to, error=f"EXCEPTION {type(e).__name__}: {e}"))
                print(f"FUZZ-CASE idx={idxc} kind={kind} seed={case_seed} offsets={offsets} trunc_to={trunc_to} status=EXCEPTION-FINDING {type(e).__name__}: {e}")
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
        elapsed = time.monotonic() - t0
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD295)")
        ck(elapsed <= 45.0, f"fuzz wall elapsed={elapsed:.3f}s <=45s")
        ck(violations == [], f"fuzz extractor invariants no-crash/no-hang/bounded violations={violations}")
        ck(ok_cases == 12, f"fuzz ok cases={ok_cases}/12")
        ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by fuzz")
        # ---- seed ----
        if args.seed:
            orig = bytes(pe[SEED_OFF:SEED_OFF + 1])
            seeded = bytearray(pe); seeded[SEED_OFF:SEED_OFF + 1] = b"x"
            sp = SCRATCH / "seed-DisplayDxePE.bin"; sp.write_bytes(bytes(seeded))
            scount = sp.read_bytes().count(b"AMB667UM06")
            print(f"SEED expectation-flip patched 'A' @{SEED_OFF} orig={orig!r}->b'x' in {sp}; seeded b'AMB667UM06' count={scount} baseline=7")
            ck(orig == b"A" and scount == 7, "seeded AMB667UM06 count==baseline(7) expectation-flip (must FAIL; orig-anchor also asserted)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD295)")
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        absent = not SCRATCH.exists()
        print(f"scratch {SCRATCH} absent={absent}")
        if not absent: fails.append("scratch not absent")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
