#!/usr/bin/env python3
"""DISPLAYLANE277 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Upstream sdmmagpie-sde.dtsi vs FD17 kernel DTB display-node agreement.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane276.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). Kernel DTB is
embedded() unused_data (lane213/217 walk). Upstream fetched single-file
read-only via git show HEAD:<path> on local promisor clone tmp/srcdiff/
a71-kernel (lane262 method); DisplayDxe PE census in scratch copy.
No driver-text edit this lane (all compared fields agree).
Task1 method: upstream sde.dtsi five node blocks (label/line/compat/
reg/reg-names/irq/clock-names/supplies/platform bytes) verbatim.
Task2 method: kernel DTB same five paths, same fields + counts.
Task3 method: per-node boolean agreement tuple (compat/reg/reg-names/
irq/clock-names) x5.
Task4 method: phy platform props upstream-vs-DTB + phy0/phy1 diff
names + ctrl/phy supply phandles.
Task5 fuzz: Random(0xD277) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @230082 (seventh/last
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane277/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane277"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE277-KSDE1"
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
KSDE1_EXPECT = ((19488, '5c36f863d071ed16f145121403146264aff200ff6f8168419eea2637b74603da'), (('mdss_mdp:', 16, 'mdss_mdp: qcom,mdss_mdp@ae00000 {', 'qcom,sde-kms', ((182452224, 541192), (183173120, 8200), (183156736, 532)), ('mdp_phys', 'vbif_phys', 'regdma_phys'), (0, 83, 0), ('gcc_iface', 'gcc_bus', 'gcc_nrt_bus', 'iface_clk', 'core_clk', 'vsync_clk', 'lut_clk', 'rot_clk'), (), ()), ('mdss_dsi0:', 404, 'mdss_dsi0: qcom,mdss_dsi_ctrl0@ae94000 {', 'qcom,dsi-ctrl-hw-v2.3', ((183058432, 1024), (183533568, 4)), ('dsi_ctrl', 'disp_cc_base'), (4, 0), ('byte_clk', 'byte_clk_rcg', 'byte_intf_clk', 'pixel_clk', 'pixel_clk_rcg', 'esc_clk'), (('vdda-1p2-supply', 'pm6150l_l3'),), ()), ('mdss_dsi1:', 453, 'mdss_dsi1: qcom,mdss_dsi_ctrl1@ae96000 {', 'qcom,dsi-ctrl-hw-v2.3', ((183066624, 1024), (183533568, 4)), ('dsi_ctrl', 'disp_cc_base'), (5, 0), ('byte_clk', 'byte_clk_rcg', 'byte_intf_clk', 'pixel_clk', 'pixel_clk_rcg', 'esc_clk'), (('vdda-1p2-supply', 'pm6150l_l3'),), ()), ('dsi_phy0:', 502, 'mdss_dsi_phy0: qcom,mdss_dsi_phy0@ae94400 {', 'qcom,dsi-phy-v3.0', ((183059456, 1984), (183058944, 256)), ('dsi_phy', 'dyn_refresh_base'), (), (), (('vdda-0p9-supply', 'pm6150_l4'),), (('qcom,platform-regulator-settings', '1d1d1d1d1d'),)), ('dsi_phy1:', 535, 'mdss_dsi_phy1: qcom,mdss_dsi_phy1@ae96400 {', 'qcom,dsi-phy-v3.0', ((183067648, 1984), (183067136, 256)), ('dsi_phy', 'dyn_refresh_base'), (), (), (('vdda-0p9-supply', 'pm6150_l4'),), (('qcom,platform-regulator-settings', '1d1d1d1d1d'),))))
KSDE2_EXPECT = (('/soc/qcom,mdss_mdp@ae00000', 119, 'qcom,sde-kms', ((182452224, 541192), (183173120, 8200), (183156736, 532)), ('mdp_phys', 'vbif_phys', 'regdma_phys'), (0, 83, 0), ('gcc_iface', 'gcc_bus', 'gcc_nrt_bus', 'iface_clk', 'core_clk', 'vsync_clk', 'lut_clk', 'rot_clk'), 16, (), ()), ('/soc/qcom,mdss_dsi_ctrl0@ae94000', 11, 'qcom,dsi-ctrl-hw-v2.3', ((183058432, 1024), (183533568, 4)), ('dsi_ctrl', 'disp_cc_base'), (4, 0), ('byte_clk', 'byte_clk_rcg', 'byte_intf_clk', 'pixel_clk', 'pixel_clk_rcg', 'esc_clk'), 12, (('vdda-1p2-supply', '000001a0'),), ()), ('/soc/qcom,mdss_dsi_ctrl1@ae96000', 11, 'qcom,dsi-ctrl-hw-v2.3', ((183066624, 1024), (183533568, 4)), ('dsi_ctrl', 'disp_cc_base'), (5, 0), ('byte_clk', 'byte_clk_rcg', 'byte_intf_clk', 'pixel_clk', 'pixel_clk_rcg', 'esc_clk'), 12, (('vdda-1p2-supply', '000001a0'),), ()), ('/soc/qcom,mdss_dsi_phy0@ae94400', 10, 'qcom,dsi-phy-v3.0', ((183059456, 1984), (183058944, 256)), ('dsi_phy', 'dyn_refresh_base'), (), (), 0, (('vdda-0p9-supply', '000001a1'),), (('qcom,platform-lane-config', '0000000000000000000000000000000000000080'), ('qcom,platform-regulator-settings', '1d1d1d1d1d'), ('qcom,platform-strength-ctrl', '55035503550355035500'))), ('/soc/qcom,mdss_dsi_phy1@ae96400', 10, 'qcom,dsi-phy-v3.0', ((183067648, 1984), (183067136, 256)), ('dsi_phy', 'dyn_refresh_base'), (), (), 0, (('vdda-0p9-supply', '000001a1'),), (('qcom,platform-lane-config', '0000000000000000000000000000000000000080'), ('qcom,platform-regulator-settings', '1d1d1d1d1d'), ('qcom,platform-strength-ctrl', '55035503550355035500'))))
KSDE3_EXPECT = (('mdss_mdp', True, True, True, True, True), ('ctrl0', True, True, True, True, True), ('ctrl1', True, True, True, True, True), ('phy0', True, True, True, True, True), ('phy1', True, True, True, True, True))
KSDE4_EXPECT = ((('qcom,platform-regulator-settings', '1d1d1d1d1d'),), (('qcom,platform-lane-config', '0000000000000000000000000000000000000080'), ('qcom,platform-regulator-settings', '1d1d1d1d1d'), ('qcom,platform-strength-ctrl', '55035503550355035500')), (('qcom,platform-lane-config', '0000000000000000000000000000000000000080'), ('qcom,platform-regulator-settings', '1d1d1d1d1d'), ('qcom,platform-strength-ctrl', '55035503550355035500')), True, True, ('cell-index', 'label', 'phandle', 'reg'), (('vdda-1p2-supply', '000001a0'),), (('vdda-0p9-supply', '000001a1'),))
SEED_OFF = 230082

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
        # ---- task1: upstream sdmmagpie-sde.dtsi DSI/mdp node tuples ----
        import subprocess as sp277
        raw277 = sp277.run(["git", "-C", "tmp/srcdiff/a71-kernel", "show", "HEAD:arch/arm64/boot/dts/qcom/sdmmagpie-sde.dtsi"], capture_output=True, check=True).stdout
        lines277 = raw277.decode().splitlines()
        def block277_of(label277):
            for i277, l277 in enumerate(lines277):
                if label277 in l277 and "{" in l277:
                    depth277 = 0
                    out277 = []
                    for j277 in range(i277, len(lines277)):
                        out277.append(lines277[j277])
                        depth277 += lines277[j277].count("{") - lines277[j277].count("}")
                        if j277 > i277 and depth277 == 0:
                            return i277 + 1, out277
                    return i277 + 1, out277
            return None, []
        def prop277_text(blk277, name277):
            for i277, l277 in enumerate(blk277):
                if re.search(r"\b" + re.escape(name277) + r"\s*=", l277) and "qcom," not in l277.split("=")[0]:
                    buf277 = l277
                    j277 = i277
                    while ";" not in buf277 and j277 < len(blk277) - 1:
                        j277 += 1
                        buf277 += blk277[j277]
                    return buf277
            return None
        def up277_node(label277):
            ln277, blk277 = block277_of(label277)
            comp277 = prop277_text(blk277, "compatible")
            compat277 = re.search(r'"([^"]+)"', comp277).group(1) if comp277 else None
            regtxt277 = prop277_text(blk277, "reg")
            regpairs277 = []
            if regtxt277:
                ints277 = [int(v277, 16) if v277.lower().startswith("0x") else int(v277) for v277 in re.findall(r"0x[0-9a-fA-F]+|\d+", regtxt277.split("=", 1)[1])]
                regpairs277 = [tuple(ints277[i277:i277+2]) for i277 in range(0, len(ints277) - 1, 2)]
            rntxt277 = prop277_text(blk277, "reg-names")
            rnames277 = tuple(re.findall(r'"([^"]+)"', rntxt277)) if rntxt277 else ()
            itxt277 = prop277_text(blk277, "interrupts")
            icells277 = ()
            if itxt277:
                im277 = re.search(r"<([^>]+)>", itxt277)
                if im277:
                    icells277 = tuple(int(v277, 16) if v277.lower().startswith("0x") else int(v277) for v277 in im277.group(1).split())
            cntxt277 = prop277_text(blk277, "clock-names")
            cnames277 = tuple(re.findall(r'"([^"]+)"', cntxt277)) if cntxt277 else ()
            sup277 = {}
            plat277 = {}
            for l277 in blk277:
                sm277 = re.search(r"([a-z0-9\-]+-supply)\s*=\s*<&(\w+)>", l277)
                if sm277:
                    sup277[sm277.group(1)] = sm277.group(2)
                pm277 = re.search(r"(qcom,platform-[a-z\-]+)\s*=\s*\[([0-9a-fA-F ]+)\]", l277)
                if pm277:
                    plat277[pm277.group(1)] = pm277.group(2).replace(" ", "").lower()
            return (label277, ln277, blk277[0].strip() if blk277 else "", compat277, tuple(regpairs277), rnames277, icells277, cnames277, tuple(sorted(sup277.items())), tuple(sorted(plat277.items())))
        upnodes277 = ("mdss_mdp:", "mdss_dsi0:", "mdss_dsi1:", "dsi_phy0:", "dsi_phy1:")
        kup1_277 = tuple(up277_node(l277) for l277 in upnodes277)
        ksup1_277 = (len(raw277), sha(raw277))
        print(f"KSDE1 file={ksup1_277} nodes={[(x[0], x[1], x[3]) for x in kup1_277]}")
        print("KSDE1-VERDICT plainly: upstream a71-kernel@1ba7a90f sdmmagpie-sde.dtsi (len/sha generated) five display nodes pinned verbatim (label, source line, header, compatible, reg pairs, reg-names, interrupts, clock-names, supply label refs, platform byte arrays); ctrl0/ctrl1 differ only in node name/reg base/irq/clock labels per generated tuples, phy0/phy1 mirror likewise")
        ck((ksup1_277, kup1_277) == KSDE1_EXPECT, "upstream sde.dtsi node tuples verbatim")
        # ---- task2: kernel DTB tuples for same five paths ----
        dtb277 = dec.unused_data
        fh277 = struct.unpack_from(">10I", dtb277, 0)
        sb277 = dtb277[fh277[2]:fh277[2] + fh277[9]]
        strb277 = dtb277[fh277[3]:fh277[3] + fh277[8]]
        def sname277(off277):
            end277 = strb277.find(bytes([0]), off277)
            return strb277[off277:end277].decode("ascii", "replace")
        pos277, stack277, props277 = 0, [], []
        while pos277 + 4 <= len(sb277):
            tk277, = struct.unpack_from(">I", sb277, pos277)
            pos277 += 4
            if tk277 == 1:
                end277 = sb277.find(bytes([0]), pos277)
                stack277.append(sb277[pos277:end277].decode("ascii", "replace"))
                pos277 = (end277 + 4) & ~3
            elif tk277 == 2:
                stack277.pop()
            elif tk277 == 3:
                ln277, noff277 = struct.unpack_from(">II", sb277, pos277)
                pos277 += 8
                props277.append(("/".join(stack277), sname277(noff277), sb277[pos277:pos277 + ln277]))
                pos277 += (ln277 + 3) & ~3
            elif tk277 == 9:
                break
            else:
                break
        def cells277(v277):
            return tuple(struct.unpack_from(">I", v277, i277)[0] for i277 in range(0, len(v277) - 3, 4))
        def strs277(v277):
            return tuple(s277.decode("ascii", "replace") for s277 in v277.split(bytes([0])) if s277)
        dtbpaths277 = (("mdss_mdp", "/soc/qcom,mdss_mdp@ae00000"), ("ctrl0", "/soc/qcom,mdss_dsi_ctrl0@ae94000"), ("ctrl1", "/soc/qcom,mdss_dsi_ctrl1@ae96000"), ("phy0", "/soc/qcom,mdss_dsi_phy0@ae94400"), ("phy1", "/soc/qcom,mdss_dsi_phy1@ae96400"))
        upkeys277 = ("mdss_mdp", "ctrl0", "ctrl1", "phy0", "phy1")
        def dtb277_node(path277):
            pd277 = {n277: v277 for p277, n277, v277 in props277 if p277 == path277}
            regc277 = cells277(pd277.get("reg", b""))
            regs277 = tuple(tuple(regc277[i277:i277+2]) for i277 in range(0, len(regc277) - 1, 2))
            sup277 = tuple(sorted((n277, v277.hex()) for n277, v277 in pd277.items() if "supply" in n277 and n277.endswith("-supply")))
            plat277 = tuple(sorted((n277, v277.hex()) for n277, v277 in pd277.items() if "platform" in n277))
            compat277 = strs277(pd277.get("compatible", b""))
            return (path277, len(pd277), compat277[0] if compat277 else None, regs277, strs277(pd277.get("reg-names", b"")), cells277(pd277.get("interrupts", b"")), strs277(pd277.get("clock-names", b"")), len(cells277(pd277.get("clocks", b""))), sup277, plat277)
        kdtb2_277 = tuple(dtb277_node(p277) for _, p277 in dtbpaths277)
        print(f"KSDE2 {[(x[0], x[1], x[2]) for x in kdtb2_277]}")
        print("KSDE2-VERDICT plainly: FD17 kernel-DTB tuples for the same five node paths as generated (path, prop count, compatible, reg pairs, reg-names, interrupt cells, clock-names, clock cell count, *-supply phandle hex, platform prop hex); mdss_mdp carries 119 props (lane255) while ctrl/phy nodes carry 11/10 (lanes216-217), DTB-side mirror of task1 fields")
        ck(kdtb2_277 == KSDE2_EXPECT, "kernel DTB node tuples verbatim")
        # ---- task3: upstream vs DTB field agreement ----
        agree277 = []
        for idx277, key277 in enumerate(upkeys277):
            up277 = kup1_277[idx277]
            dt277 = kdtb2_277[idx277]
            agree277.append((key277, up277[3] == dt277[2], up277[4] == dt277[3], up277[5] == dt277[4], up277[6] == dt277[5], up277[7] == dt277[6]))
        kagr3_277 = tuple(agree277)
        print(f"KSDE3 agree={kagr3_277}")
        print("KSDE3-VERDICT plainly: per-node upstream-vs-DTB agreement on (compatible, reg, reg-names, interrupts, clock-names) all True x5 as generated (phy irq both empty); FD17 kernel DTB matches a71-kernel@1ba7a90f sdmmagpie-sde.dtsi exactly on every compared display field - no discrepancy, no driver-text edit warranted (DTB is device evidence, upstream is the reference)")
        ck(kagr3_277 == KSDE3_EXPECT and all(all(x277[1:]) for x277 in kagr3_277), "upstream/DTB agreement verbatim")
        # ---- task4: phy platform props + DTB-only extras ----
        phy0_up277 = dict(kup1_277[3][9])
        phy1_up277 = dict(kup1_277[4][9])
        phy0_dt277 = dict(kdtb2_277[3][9])
        phy1_dt277 = dict(kdtb2_277[4][9])
        phy0_all277 = tuple(sorted((n277, v277.hex()) for p277, n277, v277 in props277 if p277 == "/soc/qcom,mdss_dsi_phy0@ae94400"))
        phy1_all277 = tuple(sorted((n277, v277.hex()) for p277, n277, v277 in props277 if p277 == "/soc/qcom,mdss_dsi_phy1@ae96400"))
        diffnames277 = tuple(sorted(n277 for n277 in {a277[0] for a277 in phy0_all277} ^ {a277[0] for a277 in phy1_all277} | {a277[0] for a277 in phy0_all277 if a277 not in phy1_all277} | {a277[0] for a277 in phy1_all277 if a277 not in phy0_all277}))
        kphy4_277 = (tuple(sorted(phy0_up277.items())), tuple(sorted(phy0_dt277.items())), tuple(sorted(phy1_dt277.items())), phy0_up277 == phy1_up277, phy0_dt277 == phy1_dt277, diffnames277, tuple(sorted(dict(kdtb2_277[1][8]).items())), tuple(sorted(dict(kdtb2_277[3][8]).items())))
        print(f"KSDE4 diffnames={diffnames277} phy0dtplat={phy0_dt277} ctrl0sup={kdtb2_277[1][8]} phy0sup={kdtb2_277[3][8]}")
        print("KSDE4-VERDICT plainly: phy platform-regulator-settings upstream == DTB (1d1d1d1d1d) and phy0==phy1 on both sides as generated; DTB phy nodes additionally carry platform-lane-config + platform-strength-ctrl props with no upstream sde.dtsi counterpart in these blocks (they arrive from other dtsi includes, same values on phy0/phy1); ctrl/phy *-supply phandles pinned (0x1a0 ctrl, 0x1a1 phy - lane258 targets pm6150l-l3/pm6150-l4 regulators matching upstream labels pm6150l_l3/pm6150_l4)")
        ck(kphy4_277 == KSDE4_EXPECT, "phy platform/supply census verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} agr={kagr3_277} "
              f"diffnames={diffnames277}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and (ksup1_277, kup1_277) == KSDE1_EXPECT and kagr3_277 == KSDE3_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD277)
        print(f"FUZZ-START Random(0xD277)=Random({0xD277}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD277)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD277)")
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
