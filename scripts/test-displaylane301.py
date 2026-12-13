#!/usr/bin/env python3
"""DISPLAYLANE301 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Upstream sde_rscc node + mdss_mdp flag-aware recount vs FD17 DTB.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane300.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). Kernel DTB from
embedded() unused_data (lane300 walk generalized); upstream sde.dtsi
single-file git show HEAD on local promisor clone tmp/srcdiff/a71-kernel;
DisplayDxe PE census regenerated in scratch copy. No edit this lane.
Task1 method: upstream sde_rscc direct props + bus kids verbatim.
Task2 method: DTB rscc direct+kid (name,len,hex) tuples verbatim.
Task3 method: rscc cells/strs/flag agreement (refs excluded plainly).
Task4 method: mdss_mdp flag-aware direct recount
(statement-joined, flags len-checked) superseding lane293 parser.
Task5 fuzz: Random(0xD301) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229334 (fourth
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane301/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane301"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE301-KRSC1"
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
KRSC1_EXPECT = ((('cell-index', ('cells', (0,))), ('compatible', ('strs', ('qcom,sde-rsc',))), ('reg', ('cells', (183631872, 7236, 183697408, 16340))), ('reg-names', ('strs', ('drv', 'wrapper'))), ('qcom,sde-rsc-version', ('cells', (2,))), ('vdd-supply', ('refs', ('&mdss_core_gdsc',))), ('clocks', ('refs', ('&clock_dispcc', 'DISP_CC_MDSS_RSCC_VSYNC_CLK>,', '<&clock_dispcc', 'DISP_CC_MDSS_NON_GDSC_AHB_CLK>,', '<&clock_dispcc', 'DISP_CC_MDSS_RSCC_AHB_CLK'))), ('clock-names', ('strs', ('vsync_clk', 'gdsc_clk', 'iface_clk'))), ('clock-rate', ('cells', (0, 0, 0))), ('qcom,sde-dram-channels', ('cells', (2,))), ('mboxes', ('refs', ('&disp_rsc', '0'))), ('mbox-names', ('strs', ('disp_rsc',)))), ('qcom,sde-data-bus', 'qcom,sde-llcc-bus', 'qcom,sde-ebi-bus'), (('qcom,sde-data-bus', (('qcom,msm-bus,name', ('strs', ('disp_rsc_mnoc',))), ('qcom,msm-bus,active-only', ('flag', ())), ('qcom,msm-bus,num-cases', ('cells', (3,))), ('qcom,msm-bus,num-paths', ('cells', (2,))), ('qcom,msm-bus,vectors-KBps', ('cells', (20003, 20515, 0, 0, 20004, 20515, 0, 0, 20003, 20515, 0, 6400000, 20004, 20515, 0, 6400000, 20003, 20515, 0, 6400000, 20004, 20515, 0, 6400000))))), ('qcom,sde-llcc-bus', (('qcom,msm-bus,name', ('strs', ('disp_rsc_llcc',))), ('qcom,msm-bus,active-only', ('flag', ())), ('qcom,msm-bus,num-cases', ('cells', (3,))), ('qcom,msm-bus,num-paths', ('cells', (1,))), ('qcom,msm-bus,vectors-KBps', ('cells', (20001, 20513, 0, 0, 20001, 20513, 0, 6400000, 20001, 20513, 0, 6400000))))), ('qcom,sde-ebi-bus', (('qcom,msm-bus,name', ('strs', ('disp_rsc_ebi',))), ('qcom,msm-bus,active-only', ('flag', ())), ('qcom,msm-bus,num-cases', ('cells', (3,))), ('qcom,msm-bus,num-paths', ('cells', (1,))), ('qcom,msm-bus,vectors-KBps', ('cells', (20000, 20512, 0, 0, 20000, 20512, 0, 6400000, 20000, 20512, 0, 6400000)))))))
KRSC2_EXPECT = ((('cell-index', 4, '00000000'), ('compatible', 13, '71636f6d2c7364652d72736300'), ('reg', 16, '0af2000000001c440af3000000003fd4'), ('reg-names', 12, '647276007772617070657200'), ('qcom,sde-rsc-version', 4, '00000002'), ('vdd-supply', 4, '000000c3'), ('clocks', 24, '0000002a000000250000002a0000001d0000002a00000024'), ('clock-names', 29, '7673796e635f636c6b00676473635f636c6b0069666163655f636c6b00'), ('clock-rate', 12, '000000000000000000000000'), ('qcom,sde-dram-channels', 4, '00000002'), ('mboxes', 8, '000000c700000000'), ('mbox-names', 9, '646973705f72736300'), ('phandle', 4, '00000360')), (('qcom,sde-data-bus', (('qcom,msm-bus,name', 14, '646973705f7273635f6d6e6f6300'), ('qcom,msm-bus,active-only', 0, ''), ('qcom,msm-bus,num-cases', 4, '00000003'), ('qcom,msm-bus,num-paths', 4, '00000002'), ('qcom,msm-bus,vectors-KBps', 96, '00004e2300005023000000000000000000004e2400005023000000000000000000004e2300005023000000000061a80000004e2400005023000000000061a80000004e2300005023000000000061a80000004e2400005023000000000061a800'))), ('qcom,sde-llcc-bus', (('qcom,msm-bus,name', 14, '646973705f7273635f6c6c636300'), ('qcom,msm-bus,active-only', 0, ''), ('qcom,msm-bus,num-cases', 4, '00000003'), ('qcom,msm-bus,num-paths', 4, '00000001'), ('qcom,msm-bus,vectors-KBps', 48, '00004e2100005021000000000000000000004e2100005021000000000061a80000004e2100005021000000000061a800'))), ('qcom,sde-ebi-bus', (('qcom,msm-bus,name', 13, '646973705f7273635f65626900'), ('qcom,msm-bus,active-only', 0, ''), ('qcom,msm-bus,num-cases', 4, '00000003'), ('qcom,msm-bus,num-paths', 4, '00000001'), ('qcom,msm-bus,vectors-KBps', 48, '00004e2000005020000000000000000000004e2000005020000000000061a80000004e2000005020000000000061a800')))))
KRSC3_EXPECT = ((('cell-index',), ('compatible',), ('reg',), ('reg-names',), ('qcom,sde-rsc-version',), ('clock-names',), ('clock-rate',), ('qcom,sde-dram-channels',), ('mbox-names',), ('qcom,sde-data-bus', 'qcom,msm-bus,name'), ('qcom,sde-data-bus', 'qcom,msm-bus,active-only'), ('qcom,sde-data-bus', 'qcom,msm-bus,num-cases'), ('qcom,sde-data-bus', 'qcom,msm-bus,num-paths'), ('qcom,sde-data-bus', 'qcom,msm-bus,vectors-KBps'), ('qcom,sde-llcc-bus', 'qcom,msm-bus,name'), ('qcom,sde-llcc-bus', 'qcom,msm-bus,active-only'), ('qcom,sde-llcc-bus', 'qcom,msm-bus,num-cases'), ('qcom,sde-llcc-bus', 'qcom,msm-bus,num-paths'), ('qcom,sde-llcc-bus', 'qcom,msm-bus,vectors-KBps'), ('qcom,sde-ebi-bus', 'qcom,msm-bus,name'), ('qcom,sde-ebi-bus', 'qcom,msm-bus,active-only'), ('qcom,sde-ebi-bus', 'qcom,msm-bus,num-cases'), ('qcom,sde-ebi-bus', 'qcom,msm-bus,num-paths'), ('qcom,sde-ebi-bus', 'qcom,msm-bus,vectors-KBps')), ())
KRSC4_EXPECT = (118, 119, (), ('phandle',), (('interrupt-controller', 0), ('qcom,sde-panic-per-pipe', 0), ('qcom,sde-has-cdp', 0), ('qcom,sde-has-src-split', 0), ('qcom,sde-has-dim-layer', 0), ('qcom,sde-has-idle-pc', 0), ('qcom,sde-has-dest-scaler', 0)))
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
        # ---- task1: upstream rscc nodeall verbatim ----
        import subprocess as sp301
        raw301 = sp301.run(["git", "-C", "tmp/srcdiff/a71-kernel", "show", "HEAD:arch/arm64/boot/dts/qcom/sdmmagpie-sde.dtsi"], capture_output=True, check=True).stdout
        txt301 = raw301.decode("ascii", "replace")
        def nodeall301(txt301, label301):
            start301 = txt301.index(label301 + ":")
            ob301 = txt301.index("{", start301)
            depth301 = 0
            opened301 = False
            buf301 = ""
            direct301, kids301, order301 = [], {}, []
            cur301 = None
            for line301 in txt301[ob301:].splitlines():
                s301 = line301.strip()
                if depth301 >= 1 and s301 and not s301.startswith("//"):
                    if s301.startswith("}") or s301.startswith("/*") or s301.startswith("*"):
                        buf301 = ""
                        depth301 += line301.count("{") - line301.count("}")
                        if opened301 and depth301 == 0:
                            break
                        continue
                    if "{" in s301 and "=" not in s301.split("{")[0] and not buf301 and depth301 == 1:
                        m301 = re.search(r'([A-Za-z0-9,_\-\.@]+)\s*\{\s*$', s301)
                        if m301:
                            cur301 = m301.group(1)
                            kids301[cur301] = []
                            order301.append(cur301)
                        depth301 += line301.count("{") - line301.count("}")
                        if "{" in line301:
                            opened301 = True
                        if opened301 and depth301 == 0:
                            break
                        continue
                    buf301 = (buf301 + " " + s301).strip() if buf301 else s301
                    if buf301.endswith(";"):
                        stmt301 = buf301[:-1].strip()
                        if "=" in stmt301:
                            n301, v301 = stmt301.split("=", 1)
                            n301, v301 = n301.strip(), v301.strip()
                            if v301.startswith("<"):
                                if "&" in v301:
                                    rec301 = (n301, ("refs", tuple(v301[1:-1].split())))
                                else:
                                    rec301 = (n301, ("cells", tuple(int(t301, 0) for t301 in re.findall(r'0x[0-9a-fA-F]+|\d+', v301))))
                            elif v301.startswith('"'):
                                rec301 = (n301, ("strs", tuple(re.findall(r'"([^"]*)"', v301))))
                            else:
                                rec301 = (n301, ("raw", v301))
                        else:
                            rec301 = (stmt301, ("flag", ()))
                        if depth301 == 1:
                            direct301.append(rec301)
                        elif depth301 == 2 and cur301:
                            kids301[cur301].append(rec301)
                        buf301 = ""
                depth301 += line301.count("{") - line301.count("}")
                if "{" in line301:
                    opened301 = True
                if opened301 and depth301 == 0:
                    break
            return tuple(direct301), tuple(order301), kids301
        rsd301, rso301, rsk301 = nodeall301(txt301, "sde_rscc")
        krsc1_301 = (rsd301, rso301, tuple((k301, tuple(rsk301[k301])) for k301 in rso301))
        print(f"KRSC1 direct={len(rsd301)} kids={rso301}")
        print("KRSC1-VERDICT plainly: upstream sde_rscc direct props + 3 bus-kid blocks verbatim as generated (12 direct props, kids data/llcc/ebi buses 5 props each incl active-only flag) - statement-joined multi-line values, bare flags captured as flag kind")
        ck(krsc1_301 == KRSC1_EXPECT, "upstream rscc verbatim")
        # ---- task2: DTB rscc direct+kids verbatim ----
        dtb301 = dec.unused_data
        fh301 = struct.unpack_from(">10I", dtb301, 0)
        sb301 = dtb301[fh301[2]:fh301[2] + fh301[9]]
        strb301 = dtb301[fh301[3]:fh301[3] + fh301[8]]
        def sname301(off301):
            end301 = strb301.find(bytes([0]), off301)
            return strb301[off301:end301].decode("ascii", "replace")
        RSC301 = "/soc/qcom,sde_rscc@af20000"
        MDP301 = "/soc/qcom,mdss_mdp@ae00000"
        pos301, stack301 = 0, []
        rscprops301, rsckids301, mdpprops301 = {}, {}, {}
        while pos301 + 4 <= len(sb301):
            tk301, = struct.unpack_from(">I", sb301, pos301)
            pos301 += 4
            if tk301 == 1:
                end301 = sb301.find(bytes([0]), pos301)
                nm301 = sb301[pos301:end301].decode("ascii", "replace")
                par301 = "/".join(stack301)
                if par301 == RSC301:
                    rsckids301[nm301] = {}
                stack301.append(nm301)
                pos301 = (end301 + 4) & ~3
            elif tk301 == 2:
                stack301.pop()
            elif tk301 == 3:
                ln301, noff301 = struct.unpack_from(">II", sb301, pos301)
                pos301 += 8
                p301 = "/".join(stack301)
                parts301 = p301.split("/")
                if p301 == RSC301:
                    rscprops301[sname301(noff301)] = sb301[pos301:pos301 + ln301]
                elif p301 == MDP301:
                    mdpprops301[sname301(noff301)] = sb301[pos301:pos301 + ln301]
                elif len(parts301) == 4 and parts301[:3] == ["", "soc", "qcom,sde_rscc@af20000"]:
                    rsckids301[parts301[3]][sname301(noff301)] = sb301[pos301:pos301 + ln301]
                pos301 += (ln301 + 3) & ~3
            elif tk301 == 9:
                break
            else:
                break
        krsc2_301 = (tuple((n301, len(v301), v301.hex()) for n301, v301 in rscprops301.items()), tuple((k301, tuple((n301, len(v301), v301.hex()) for n301, v301 in rsckids301[k301].items())) for k301 in rso301))
        print(f"KRSC2 direct={len(rscprops301)} kids={[len(rsckids301[k301]) for k301 in rso301]}")
        print("KRSC2-VERDICT plainly: DTB sde_rscc direct (name,len,hex) tuples + bus-kid tuples verbatim as generated (13 direct incl phandle, 5 per kid, active-only flags len-0)")
        ck(krsc2_301 == KRSC2_EXPECT, "DTB rscc verbatim")
        # ---- task3: rscc agreement cells/strs/flag ----
        def cellt301(v301):
            return tuple(struct.unpack_from(">I", v301, i301)[0] for i301 in range(0, len(v301) - 3, 4)) if len(v301) % 4 == 0 else None
        def strt301(v301):
            return tuple(s301.decode("ascii", "replace") for s301 in v301.split(bytes([0])) if s301)
        agree301, disagree301 = [], []
        def cmp301(key301, kind301, uval301, dtbval301):
            if dtbval301 is None:
                disagree301.append(key301 + ("absent-dtb",))
            elif kind301 == "cells":
                ok301 = cellt301(dtbval301) == uval301
                (agree301 if ok301 else disagree301).append(key301 if ok301 else key301 + ("cells",))
            elif kind301 == "strs":
                ok301 = strt301(dtbval301) == uval301
                (agree301 if ok301 else disagree301).append(key301 if ok301 else key301 + ("strs",))
            elif kind301 == "flag":
                ok301 = len(dtbval301) == 0
                (agree301 if ok301 else disagree301).append(key301 if ok301 else key301 + ("flag",))
        for n301, (kind301, uval301) in rsd301:
            cmp301((n301,), kind301, uval301, rscprops301.get(n301))
        for k301 in rso301:
            for n301, (kind301, uval301) in rsk301[k301]:
                cmp301((k301, n301), kind301, uval301, rsckids301.get(k301, {}).get(n301))
        krsc3_301 = (tuple(agree301), tuple(disagree301))
        print(f"KRSC3 agree={len(agree301)} disagree={disagree301}")
        print("KRSC3-VERDICT plainly: upstream-vs-DTB rscc agreement as generated (cells incl reg/clock-rate/vectors value-exact, strs exact, active-only flags len-0; vdd-supply/clocks/mboxes label refs excluded from value compare plainly)")
        ck(krsc3_301 == KRSC3_EXPECT, "rscc agreement verbatim")
        # ---- task4: mdss_mdp flag-aware direct recount ----
        mdpup301, _, _ = nodeall301(txt301, "mdss_mdp")
        upnames301 = {n301 for n301, _ in mdpup301}
        flaglens301 = tuple((n301, len(mdpprops301[n301]) if n301 in mdpprops301 else -1) for n301, (kind301, _) in mdpup301 if kind301 == "flag")
        krsc4_301 = (len(mdpup301), len(mdpprops301), tuple(sorted(upnames301 - set(mdpprops301))), tuple(sorted(set(mdpprops301) - upnames301)), flaglens301)
        print(f"KRSC4 up={len(mdpup301)} dtb={len(mdpprops301)} up_only={krsc4_301[2]} dtb_only={krsc4_301[3]} flags={flaglens301}")
        print("KRSC4-VERDICT plainly: flag-aware statement-joined mdss_mdp direct-prop recount as generated (upstream 118 incl 7 bare flags all len-0 in DTB, DTB 119) SUPERSEDES lane293 counts (89/119/30-DTB-only was single-line-parser artifact missing multi-line values and flags); sole DTB-only direct prop is compiler phandle")
        ck(krsc4_301 == KRSC4_EXPECT, "mdss_mdp flag recount verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} rscc_agree={len(agree301)} "
              f"mdp_recount={krsc4_301[:4]}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and krsc1_301 == KRSC1_EXPECT and krsc4_301 == KRSC4_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD301)
        print(f"FUZZ-START Random(0xD301)=Random({0xD301}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD301)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD301)")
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
