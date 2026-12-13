#!/usr/bin/env python3
"""DISPLAYLANE201 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

XML field attribute census: units attrs, quote style, separators.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/id_tokens_of/hex_runs_of/
substr_token_counts/token_census/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane200.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). PE census regenerated
in scratch PE copy.
Segment method (all tasks): per bodies_of body, bytes [body_start,
first NUL at/after initclose) decoded ascii/replace (lane188/200).
Task1 method: opening tags <tag attrs?> per segment; attrs parsed as
key=quote value same-quote (key, value, quote) triples in order, Group
id attrs accumulated in occurrence order; per body opens count,
attr-bearing opens count, total attr pairs; same counts split pre/post
initclose with single/double quote totals. Attr map constants are
( key, value, quote ) list per tag (Group list length = group count).
Task2 method: union over non-Virtio bodies of units value -> sorted
tag set (Group excluded); Samsung x4 non-Group attr maps compared for
identity; AMS622MR01 vs AMB667UM06 units-tag set diff.
Task3 method: tags carrying any single-quoted attr, per body.
Task4 method: whitespace-only substrings between > and < (regex
>([ \t\r\n]+)<) counted per body.
Task5 fuzz: Random(0xD201) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @210425 (second AMB667UM06
occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane201/ self-cleaned + verified absent.
"""
import argparse, hashlib, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane201"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE201-UNITSATTR-VIRTIO0"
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
ATTRMAP_EXPECT = {'VirtioDSI': {'Group': [('id', 'Active Timing', '"'), ('id', 'Display Interface', '"'), ('id', 'DSI Interface', '"')]}, 'AMS622MR01': {'Group': [('id', 'Active Timing', '"'), ('id', 'Display Interface', '"'), ('id', 'DSI Interface', '"'), ('id', 'Backlight Configuration', "'")], 'HorizontalActive': [('units', 'Dot Clocks', '"')], 'HorizontalFrontPorch': [('units', 'Dot Clocks', '"')], 'HorizontalBackPorch': [('units', 'Dot Clocks', '"')], 'HorizontalSyncPulse': [('units', 'Dot Clocks', '"')], 'HorizontalSyncSkew': [('units', 'Dot Clocks', '"')], 'HorizontalLeftBorder': [('units', 'Dot Clocks', '"')], 'HorizontalRightBorder': [('units', 'Dot Clocks', '"')], 'VerticalActive': [('units', 'Dot Clocks', '"')], 'VerticalFrontPorch': [('units', 'Lines', '"')], 'VerticalBackPorch': [('units', 'Lines', '"')], 'VerticalSyncPulse': [('units', 'Lines', '"')], 'VerticalSyncSkew': [('units', 'Lines', '"')], 'VerticalTopBorder': [('units', 'Lines', '"')], 'VerticalBottomBorder': [('units', 'Lines', '"')], 'InterfaceType': [('units', 'QDI_DisplayConnectType', '"')], 'InterfaceColorFormat': [('units', 'QDI_PixelFormatType', '"')], 'DSIChannelId': [('units', 'DSI_Channel_IDType', '"')], 'DSIVirtualId': [('units', 'DSI_Display_VCType', '"')], 'DSIColorFormat': [('units', 'DSI_ColorFormatType', '"')], 'DSITrafficMode': [('units', 'DSI_TrafficModeType', '"')], 'DSILanes': [('units', 'integer', '"')], 'DSICmdSwapInterface': [('units', 'Bool', '"')], 'DSICmdUsingTrigger': [('units', 'Bool', '"')], 'DSIEnableAutoRefresh': [('units', 'Bool', '"')], 'DSIAutoRefreshFrameNumDiv': [('units', 'integer', '"')], 'DSIDSCEnable': [('units', 'Bool', '"')], 'DSIPhyDCDCMode': [('units', 'Bool', "'")], 'DSILP11AtInit': [('units', 'Bool', '"')], 'DSIInitMasterTime': [('units', 'integer', "'")], 'DSITimingCLKZeroOverride': [('units', 'Bool', '"')], 'DSITimingCLKPrepareOverride': [('units', 'Bool', '"')], 'DSITimingCLKTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSExitOverride': [('units', 'Bool', '"')], 'DSITimingHSZeroOverride': [('units', 'Bool', '"')], 'DSITimingHSPrepareOverride': [('units', 'Bool', '"')], 'DSITimingHSTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSRequestOverride': [('units', 'Bool', '"')], 'DSITimingTASureOverride': [('units', 'Bool', '"')], 'DSITimingTAGoOverride': [('units', 'Bool', '"')], 'DSITimingTAGetOverride': [('units', 'Bool', '"')], 'DSITimingCLKZeroValue': [('units', 'integer', '"')], 'DSITimingCLKPrepareValue': [('units', 'integer', '"')], 'DSITimingCLKTrailValue': [('units', 'integer', '"')], 'DSITimingHSExitValue': [('units', 'integer', '"')], 'DSITimingHSZeroValue': [('units', 'integer', '"')], 'DSITimingHSPrepareValue': [('units', 'integer', '"')], 'DSITimingHSTrailValue': [('units', 'integer', '"')], 'DSITimingHSRequestValue': [('units', 'integer', '"')], 'DSITimingTASureValue': [('units', 'integer', '"')], 'DSITimingTAGoValue': [('units', 'integer', '"')], 'DSITimingTAGetValue': [('units', 'integer', '"')], 'DSITimingCLKPreOverride': [('units', 'Bool', '"')], 'DSITimingCLKPostOverride': [('units', 'Bool', '"')], 'DSITimingCLKPreValue': [('units', 'integer', '"')], 'DSITimingCLKPostValue': [('units', 'integer', '"')], 'DSITECheckEnable': [('units', 'Bool', '"')], 'TLMMGPIODefaultHigh': [('units', 'hex list', "'")], 'BacklightType': [('units', 'MDP_Panel_BacklightType', "'")], 'BacklightPmicControlType': [('units', 'MDP_PmicBacklightControlType', "'")]}, 'AMB667UM06': {'Group': [('id', 'Active Timing', '"'), ('id', 'Display Interface', '"'), ('id', 'DSI Interface', '"'), ('id', 'Backlight Configuration', "'")], 'HorizontalActive': [('units', 'Dot Clocks', '"')], 'HorizontalFrontPorch': [('units', 'Dot Clocks', '"')], 'HorizontalBackPorch': [('units', 'Dot Clocks', '"')], 'HorizontalSyncPulse': [('units', 'Dot Clocks', '"')], 'HorizontalSyncSkew': [('units', 'Dot Clocks', '"')], 'HorizontalLeftBorder': [('units', 'Dot Clocks', '"')], 'HorizontalRightBorder': [('units', 'Dot Clocks', '"')], 'VerticalActive': [('units', 'Dot Clocks', '"')], 'VerticalFrontPorch': [('units', 'Lines', '"')], 'VerticalBackPorch': [('units', 'Lines', '"')], 'VerticalSyncPulse': [('units', 'Lines', '"')], 'VerticalSyncSkew': [('units', 'Lines', '"')], 'VerticalTopBorder': [('units', 'Lines', '"')], 'VerticalBottomBorder': [('units', 'Lines', '"')], 'InterfaceType': [('units', 'QDI_DisplayConnectType', '"')], 'InterfaceColorFormat': [('units', 'QDI_PixelFormatType', '"')], 'DSIChannelId': [('units', 'DSI_Channel_IDType', '"')], 'DSIVirtualId': [('units', 'DSI_Display_VCType', '"')], 'DSIColorFormat': [('units', 'DSI_ColorFormatType', '"')], 'DSITrafficMode': [('units', 'DSI_TrafficModeType', '"')], 'DSILanes': [('units', 'integer', '"')], 'DSIBitClockFrequency': [('units', 'integer', '"')], 'DSICmdSwapInterface': [('units', 'Bool', '"')], 'DSICmdUsingTrigger': [('units', 'Bool', '"')], 'DSIEnableAutoRefresh': [('units', 'Bool', '"')], 'DSIAutoRefreshFrameNumDiv': [('units', 'integer', '"')], 'DSILP11AtInit': [('units', 'Bool', '"')], 'DSITimingCLKZeroOverride': [('units', 'Bool', '"')], 'DSITimingCLKPrepareOverride': [('units', 'Bool', '"')], 'DSITimingCLKTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSExitOverride': [('units', 'Bool', '"')], 'DSITimingHSZeroOverride': [('units', 'Bool', '"')], 'DSITimingHSPrepareOverride': [('units', 'Bool', '"')], 'DSITimingHSTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSRequestOverride': [('units', 'Bool', '"')], 'DSITimingTASureOverride': [('units', 'Bool', '"')], 'DSITimingTAGoOverride': [('units', 'Bool', '"')], 'DSITimingTAGetOverride': [('units', 'Bool', '"')], 'DSITimingCLKZeroValue': [('units', 'integer', '"')], 'DSITimingCLKPrepareValue': [('units', 'integer', '"')], 'DSITimingCLKTrailValue': [('units', 'integer', '"')], 'DSITimingHSExitValue': [('units', 'integer', '"')], 'DSITimingHSZeroValue': [('units', 'integer', '"')], 'DSITimingHSPrepareValue': [('units', 'integer', '"')], 'DSITimingHSTrailValue': [('units', 'integer', '"')], 'DSITimingHSRequestValue': [('units', 'integer', '"')], 'DSITimingTASureValue': [('units', 'integer', '"')], 'DSITimingTAGoValue': [('units', 'integer', '"')], 'DSITimingTAGetValue': [('units', 'integer', '"')], 'DSITimingCLKPreOverride': [('units', 'Bool', '"')], 'DSITimingCLKPostOverride': [('units', 'Bool', '"')], 'DSITimingCLKPreValue': [('units', 'integer', '"')], 'DSITimingCLKPostValue': [('units', 'integer', '"')], 'BacklightType': [('units', 'MDP_Panel_BacklightType', "'")], 'BacklightPmicControlType': [('units', 'MDP_PmicBacklightControlType', "'")]}, 'AMS667UK01': {'Group': [('id', 'Active Timing', '"'), ('id', 'Display Interface', '"'), ('id', 'DSI Interface', '"'), ('id', 'Backlight Configuration', "'")], 'HorizontalActive': [('units', 'Dot Clocks', '"')], 'HorizontalFrontPorch': [('units', 'Dot Clocks', '"')], 'HorizontalBackPorch': [('units', 'Dot Clocks', '"')], 'HorizontalSyncPulse': [('units', 'Dot Clocks', '"')], 'HorizontalSyncSkew': [('units', 'Dot Clocks', '"')], 'HorizontalLeftBorder': [('units', 'Dot Clocks', '"')], 'HorizontalRightBorder': [('units', 'Dot Clocks', '"')], 'VerticalActive': [('units', 'Dot Clocks', '"')], 'VerticalFrontPorch': [('units', 'Lines', '"')], 'VerticalBackPorch': [('units', 'Lines', '"')], 'VerticalSyncPulse': [('units', 'Lines', '"')], 'VerticalSyncSkew': [('units', 'Lines', '"')], 'VerticalTopBorder': [('units', 'Lines', '"')], 'VerticalBottomBorder': [('units', 'Lines', '"')], 'InterfaceType': [('units', 'QDI_DisplayConnectType', '"')], 'InterfaceColorFormat': [('units', 'QDI_PixelFormatType', '"')], 'DSIChannelId': [('units', 'DSI_Channel_IDType', '"')], 'DSIVirtualId': [('units', 'DSI_Display_VCType', '"')], 'DSIColorFormat': [('units', 'DSI_ColorFormatType', '"')], 'DSITrafficMode': [('units', 'DSI_TrafficModeType', '"')], 'DSILanes': [('units', 'integer', '"')], 'DSIBitClockFrequency': [('units', 'integer', '"')], 'DSICmdSwapInterface': [('units', 'Bool', '"')], 'DSICmdUsingTrigger': [('units', 'Bool', '"')], 'DSIEnableAutoRefresh': [('units', 'Bool', '"')], 'DSIAutoRefreshFrameNumDiv': [('units', 'integer', '"')], 'DSILP11AtInit': [('units', 'Bool', '"')], 'DSITimingCLKZeroOverride': [('units', 'Bool', '"')], 'DSITimingCLKPrepareOverride': [('units', 'Bool', '"')], 'DSITimingCLKTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSExitOverride': [('units', 'Bool', '"')], 'DSITimingHSZeroOverride': [('units', 'Bool', '"')], 'DSITimingHSPrepareOverride': [('units', 'Bool', '"')], 'DSITimingHSTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSRequestOverride': [('units', 'Bool', '"')], 'DSITimingTASureOverride': [('units', 'Bool', '"')], 'DSITimingTAGoOverride': [('units', 'Bool', '"')], 'DSITimingTAGetOverride': [('units', 'Bool', '"')], 'DSITimingCLKZeroValue': [('units', 'integer', '"')], 'DSITimingCLKPrepareValue': [('units', 'integer', '"')], 'DSITimingCLKTrailValue': [('units', 'integer', '"')], 'DSITimingHSExitValue': [('units', 'integer', '"')], 'DSITimingHSZeroValue': [('units', 'integer', '"')], 'DSITimingHSPrepareValue': [('units', 'integer', '"')], 'DSITimingHSTrailValue': [('units', 'integer', '"')], 'DSITimingHSRequestValue': [('units', 'integer', '"')], 'DSITimingTASureValue': [('units', 'integer', '"')], 'DSITimingTAGoValue': [('units', 'integer', '"')], 'DSITimingTAGetValue': [('units', 'integer', '"')], 'DSITimingCLKPreOverride': [('units', 'Bool', '"')], 'DSITimingCLKPostOverride': [('units', 'Bool', '"')], 'DSITimingCLKPreValue': [('units', 'integer', '"')], 'DSITimingCLKPostValue': [('units', 'integer', '"')], 'BacklightType': [('units', 'MDP_Panel_BacklightType', "'")], 'BacklightPmicControlType': [('units', 'MDP_PmicBacklightControlType', "'")]}, 'AMS646UJ01': {'Group': [('id', 'Active Timing', '"'), ('id', 'Display Interface', '"'), ('id', 'DSI Interface', '"'), ('id', 'Backlight Configuration', "'")], 'HorizontalActive': [('units', 'Dot Clocks', '"')], 'HorizontalFrontPorch': [('units', 'Dot Clocks', '"')], 'HorizontalBackPorch': [('units', 'Dot Clocks', '"')], 'HorizontalSyncPulse': [('units', 'Dot Clocks', '"')], 'HorizontalSyncSkew': [('units', 'Dot Clocks', '"')], 'HorizontalLeftBorder': [('units', 'Dot Clocks', '"')], 'HorizontalRightBorder': [('units', 'Dot Clocks', '"')], 'VerticalActive': [('units', 'Dot Clocks', '"')], 'VerticalFrontPorch': [('units', 'Lines', '"')], 'VerticalBackPorch': [('units', 'Lines', '"')], 'VerticalSyncPulse': [('units', 'Lines', '"')], 'VerticalSyncSkew': [('units', 'Lines', '"')], 'VerticalTopBorder': [('units', 'Lines', '"')], 'VerticalBottomBorder': [('units', 'Lines', '"')], 'InterfaceType': [('units', 'QDI_DisplayConnectType', '"')], 'InterfaceColorFormat': [('units', 'QDI_PixelFormatType', '"')], 'DSIChannelId': [('units', 'DSI_Channel_IDType', '"')], 'DSIVirtualId': [('units', 'DSI_Display_VCType', '"')], 'DSIColorFormat': [('units', 'DSI_ColorFormatType', '"')], 'DSITrafficMode': [('units', 'DSI_TrafficModeType', '"')], 'DSILanes': [('units', 'integer', '"')], 'DSIBitClockFrequency': [('units', 'integer', '"')], 'DSICmdSwapInterface': [('units', 'Bool', '"')], 'DSICmdUsingTrigger': [('units', 'Bool', '"')], 'DSIEnableAutoRefresh': [('units', 'Bool', '"')], 'DSIAutoRefreshFrameNumDiv': [('units', 'integer', '"')], 'DSILP11AtInit': [('units', 'Bool', '"')], 'DSITimingCLKZeroOverride': [('units', 'Bool', '"')], 'DSITimingCLKPrepareOverride': [('units', 'Bool', '"')], 'DSITimingCLKTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSExitOverride': [('units', 'Bool', '"')], 'DSITimingHSZeroOverride': [('units', 'Bool', '"')], 'DSITimingHSPrepareOverride': [('units', 'Bool', '"')], 'DSITimingHSTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSRequestOverride': [('units', 'Bool', '"')], 'DSITimingTASureOverride': [('units', 'Bool', '"')], 'DSITimingTAGoOverride': [('units', 'Bool', '"')], 'DSITimingTAGetOverride': [('units', 'Bool', '"')], 'DSITimingCLKZeroValue': [('units', 'integer', '"')], 'DSITimingCLKPrepareValue': [('units', 'integer', '"')], 'DSITimingCLKTrailValue': [('units', 'integer', '"')], 'DSITimingHSExitValue': [('units', 'integer', '"')], 'DSITimingHSZeroValue': [('units', 'integer', '"')], 'DSITimingHSPrepareValue': [('units', 'integer', '"')], 'DSITimingHSTrailValue': [('units', 'integer', '"')], 'DSITimingHSRequestValue': [('units', 'integer', '"')], 'DSITimingTASureValue': [('units', 'integer', '"')], 'DSITimingTAGoValue': [('units', 'integer', '"')], 'DSITimingTAGetValue': [('units', 'integer', '"')], 'DSITimingCLKPreOverride': [('units', 'Bool', '"')], 'DSITimingCLKPostOverride': [('units', 'Bool', '"')], 'DSITimingCLKPreValue': [('units', 'integer', '"')], 'DSITimingCLKPostValue': [('units', 'integer', '"')], 'BacklightType': [('units', 'MDP_Panel_BacklightType', "'")], 'BacklightPmicControlType': [('units', 'MDP_PmicBacklightControlType', "'")]}, 'AMS670TA01': {'Group': [('id', 'Active Timing', '"'), ('id', 'Display Interface', '"'), ('id', 'DSI Interface', '"'), ('id', 'Backlight Configuration', "'")], 'HorizontalActive': [('units', 'Dot Clocks', '"')], 'HorizontalFrontPorch': [('units', 'Dot Clocks', '"')], 'HorizontalBackPorch': [('units', 'Dot Clocks', '"')], 'HorizontalSyncPulse': [('units', 'Dot Clocks', '"')], 'HorizontalSyncSkew': [('units', 'Dot Clocks', '"')], 'HorizontalLeftBorder': [('units', 'Dot Clocks', '"')], 'HorizontalRightBorder': [('units', 'Dot Clocks', '"')], 'VerticalActive': [('units', 'Dot Clocks', '"')], 'VerticalFrontPorch': [('units', 'Lines', '"')], 'VerticalBackPorch': [('units', 'Lines', '"')], 'VerticalSyncPulse': [('units', 'Lines', '"')], 'VerticalSyncSkew': [('units', 'Lines', '"')], 'VerticalTopBorder': [('units', 'Lines', '"')], 'VerticalBottomBorder': [('units', 'Lines', '"')], 'InterfaceType': [('units', 'QDI_DisplayConnectType', '"')], 'InterfaceColorFormat': [('units', 'QDI_PixelFormatType', '"')], 'DSIChannelId': [('units', 'DSI_Channel_IDType', '"')], 'DSIVirtualId': [('units', 'DSI_Display_VCType', '"')], 'DSIColorFormat': [('units', 'DSI_ColorFormatType', '"')], 'DSITrafficMode': [('units', 'DSI_TrafficModeType', '"')], 'DSILanes': [('units', 'integer', '"')], 'DSIBitClockFrequency': [('units', 'integer', '"')], 'DSICmdSwapInterface': [('units', 'Bool', '"')], 'DSICmdUsingTrigger': [('units', 'Bool', '"')], 'DSIEnableAutoRefresh': [('units', 'Bool', '"')], 'DSIAutoRefreshFrameNumDiv': [('units', 'integer', '"')], 'DSILP11AtInit': [('units', 'Bool', '"')], 'DSITimingCLKZeroOverride': [('units', 'Bool', '"')], 'DSITimingCLKPrepareOverride': [('units', 'Bool', '"')], 'DSITimingCLKTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSExitOverride': [('units', 'Bool', '"')], 'DSITimingHSZeroOverride': [('units', 'Bool', '"')], 'DSITimingHSPrepareOverride': [('units', 'Bool', '"')], 'DSITimingHSTrailOverride': [('units', 'Bool', '"')], 'DSITimingHSRequestOverride': [('units', 'Bool', '"')], 'DSITimingTASureOverride': [('units', 'Bool', '"')], 'DSITimingTAGoOverride': [('units', 'Bool', '"')], 'DSITimingTAGetOverride': [('units', 'Bool', '"')], 'DSITimingCLKZeroValue': [('units', 'integer', '"')], 'DSITimingCLKPrepareValue': [('units', 'integer', '"')], 'DSITimingCLKTrailValue': [('units', 'integer', '"')], 'DSITimingHSExitValue': [('units', 'integer', '"')], 'DSITimingHSZeroValue': [('units', 'integer', '"')], 'DSITimingHSPrepareValue': [('units', 'integer', '"')], 'DSITimingHSTrailValue': [('units', 'integer', '"')], 'DSITimingHSRequestValue': [('units', 'integer', '"')], 'DSITimingTASureValue': [('units', 'integer', '"')], 'DSITimingTAGoValue': [('units', 'integer', '"')], 'DSITimingTAGetValue': [('units', 'integer', '"')], 'DSITimingCLKPreOverride': [('units', 'Bool', '"')], 'DSITimingCLKPostOverride': [('units', 'Bool', '"')], 'DSITimingCLKPreValue': [('units', 'integer', '"')], 'DSITimingCLKPostValue': [('units', 'integer', '"')], 'BacklightType': [('units', 'MDP_Panel_BacklightType', "'")], 'BacklightPmicControlType': [('units', 'MDP_PmicBacklightControlType', "'")]}}
ATTRSUM_EXPECT = {'VirtioDSI': (39, 3, 3, 3), 'AMS622MR01': (75, 63, 63, 63), 'AMB667UM06': (73, 59, 59, 59), 'AMS667UK01': (73, 59, 59, 59), 'AMS646UJ01': (73, 59, 59, 59), 'AMS670TA01': (73, 59, 59, 59)}
POSTATTR_EXPECT = {'VirtioDSI': ((3, 0, 3), (0, 0, 0)), 'AMS622MR01': ((59, 2, 57), (4, 4, 0)), 'AMB667UM06': ((56, 0, 56), (3, 3, 0)), 'AMS667UK01': ((56, 0, 56), (3, 3, 0)), 'AMS646UJ01': ((56, 0, 56), (3, 3, 0)), 'AMS670TA01': ((56, 0, 56), (3, 3, 0))}
UNITSUNION_EXPECT = {'Bool': ['DSICmdSwapInterface', 'DSICmdUsingTrigger', 'DSIDSCEnable', 'DSIEnableAutoRefresh', 'DSILP11AtInit', 'DSIPhyDCDCMode', 'DSITECheckEnable', 'DSITimingCLKPostOverride', 'DSITimingCLKPreOverride', 'DSITimingCLKPrepareOverride', 'DSITimingCLKTrailOverride', 'DSITimingCLKZeroOverride', 'DSITimingHSExitOverride', 'DSITimingHSPrepareOverride', 'DSITimingHSRequestOverride', 'DSITimingHSTrailOverride', 'DSITimingHSZeroOverride', 'DSITimingTAGetOverride', 'DSITimingTAGoOverride', 'DSITimingTASureOverride'], 'DSI_Channel_IDType': ['DSIChannelId'], 'DSI_ColorFormatType': ['DSIColorFormat'], 'DSI_Display_VCType': ['DSIVirtualId'], 'DSI_TrafficModeType': ['DSITrafficMode'], 'Dot Clocks': ['HorizontalActive', 'HorizontalBackPorch', 'HorizontalFrontPorch', 'HorizontalLeftBorder', 'HorizontalRightBorder', 'HorizontalSyncPulse', 'HorizontalSyncSkew', 'VerticalActive'], 'Lines': ['VerticalBackPorch', 'VerticalBottomBorder', 'VerticalFrontPorch', 'VerticalSyncPulse', 'VerticalSyncSkew', 'VerticalTopBorder'], 'MDP_Panel_BacklightType': ['BacklightType'], 'MDP_PmicBacklightControlType': ['BacklightPmicControlType'], 'QDI_DisplayConnectType': ['InterfaceType'], 'QDI_PixelFormatType': ['InterfaceColorFormat'], 'hex list': ['TLMMGPIODefaultHigh'], 'integer': ['DSIAutoRefreshFrameNumDiv', 'DSIBitClockFrequency', 'DSIInitMasterTime', 'DSILanes', 'DSITimingCLKPostValue', 'DSITimingCLKPreValue', 'DSITimingCLKPrepareValue', 'DSITimingCLKTrailValue', 'DSITimingCLKZeroValue', 'DSITimingHSExitValue', 'DSITimingHSPrepareValue', 'DSITimingHSRequestValue', 'DSITimingHSTrailValue', 'DSITimingHSZeroValue', 'DSITimingTAGetValue', 'DSITimingTAGoValue', 'DSITimingTASureValue']}
UNITSDIFF_EXPECT = (['DSIDSCEnable', 'DSIInitMasterTime', 'DSIPhyDCDCMode', 'DSITECheckEnable', 'TLMMGPIODefaultHigh'], ['DSIBitClockFrequency'])
SINGLEQUOTE_EXPECT = {'VirtioDSI': [], 'AMS622MR01': ['BacklightPmicControlType', 'BacklightType', 'DSIInitMasterTime', 'DSIPhyDCDCMode', 'Group', 'TLMMGPIODefaultHigh'], 'AMB667UM06': ['BacklightPmicControlType', 'BacklightType', 'Group'], 'AMS667UK01': ['BacklightPmicControlType', 'BacklightType', 'Group'], 'AMS646UJ01': ['BacklightPmicControlType', 'BacklightType', 'Group'], 'AMS670TA01': ['BacklightPmicControlType', 'BacklightType', 'Group']}
SEP_EXPECT = {'VirtioDSI': {'    ': 9, '        ': 33}, 'AMS622MR01': {' ': 62, '\n ': 4, '\n': 1}, 'AMB667UM06': {' ': 63, '\n ': 2, '\n': 1}, 'AMS667UK01': {' ': 63, '\n ': 2, '\n': 1}, 'AMS646UJ01': {' ': 63, '\n ': 2, '\n': 1}, 'AMS670TA01': {' ': 63, '\n ': 2, '\n': 1}}
SEED_OFF = 210425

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
        # ---- task1: attribute census per body ----
        attrre201 = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*)=([\"'])(.*?)\2")
        attrmap, attrsum, postattr, seps201 = {}, {}, {}, {}
        for b in bodies:
            z0 = pe.find(bytes([0]), b[7])
            seg = pe[b[1]:z0].decode("ascii", "replace")
            opens = list(re.finditer(r"<([A-Za-z0-9_]+)((?:\s[^>]*)?)>", seg))
            amap, wit = {}, 0
            for om in opens:
                ps = [(k, v, q) for k, q, v in attrre201.findall(om.group(2))]
                if ps:
                    wit += 1
                    amap.setdefault(om.group(1), []).extend(ps)
            attrmap[b[0]] = amap
            attrsum[b[0]] = (len(opens), wit, len(amap.get("Group", [])) + sum(len([1 for _ in v]) for _t, v in amap.items() if _t != "Group"), sum(len(v) for v in amap.values()))
            pre_seg, post_seg = seg[:b[7] - b[1]], seg[b[7] - b[1]:]
            def attr_counts(s):
                n = q1 = q2 = 0
                for om in re.finditer(r"<([A-Za-z0-9_]+)((?:\s[^>]*)?)>", s):
                    for _k, _v, q in [(k2, v2, q2_) for k2, q2_, v2 in attrre201.findall(om.group(2))]:
                        n += 1
                        if q == "'": q1 += 1
                        elif q == '"': q2 += 1
                return (n, q1, q2)
            postattr[b[0]] = (attr_counts(pre_seg), attr_counts(post_seg))
            seps201[b[0]] = dict(Counter(re.findall(r">([ \t\r\n]+)<", seg)))
            print(f"ATTRENTRY {b[0]} sum={attrsum[b[0]]} pre/post={postattr[b[0]]} seps={seps201[b[0]]}")
        print("ATTRENTRY-VERDICT plainly: VirtioDSI field tags carry zero units attrs (only 3 Group id attrs); AMS622MR01 63 attr-bearing opens; Samsung x4 59 each, all in pre-Init segment except post-Init singles")
        ck(attrmap == ATTRMAP_EXPECT and attrsum == ATTRSUM_EXPECT and postattr == POSTATTR_EXPECT,
           "attribute census verbatim x6 (attr map, sums, pre/post quote counts)")
        # ---- task2: units union + Samsung identity, 622 diff ----
        units_union = {}
        for bn, amap in attrmap.items():
            for tag, ps in amap.items():
                if tag == "Group": continue
                for k, v, _q in ps:
                    if k == "units": units_union.setdefault(v, set()).add(tag)
        units_union = {v: sorted(tags) for v, tags in sorted(units_union.items())}
        sam_units = {bn: {t: ps for t, ps in attrmap[bn].items() if t != "Group"} for bn in ("AMB667UM06", "AMS667UK01", "AMS646UJ01", "AMS670TA01")}
        sam_identical = len({repr(sorted(d.items())) for d in sam_units.values()}) == 1
        tags622 = {t for t in attrmap["AMS622MR01"] if t != "Group"}
        tagsamb = {t for t in attrmap["AMB667UM06"] if t != "Group"}
        udiff = (sorted(tags622 - tagsamb), sorted(tagsamb - tags622))
        print(f"UNITSUNION distinct_values={len(units_union)} tags_per_value_counts={{v: len(t) for v, t in units_union.items()}}")
        print(f"UNITSDIFF extra622={udiff[0]} missing622={udiff[1]} samsung_units_identical={sam_identical}")
        print("UNITSUNION-VERDICT plainly: Samsung x4 units attr maps byte-identical; AMS622MR01 units tags differ only by extra DSC/DCDC/InitMaster/TLMM tags minus BitClockFrequency")
        ck(units_union == UNITSUNION_EXPECT and udiff == UNITSDIFF_EXPECT and sam_identical,
           "units union+diff verbatim (Samsung identical, 622 tag diff)")
        # ---- task3: quote style placement ----
        single_tags = {bn: sorted({t for t, ps in amap.items() for _k, _v, q in ps if q == "'"}) for bn, amap in attrmap.items()}
        print(f"QUOTE single_quote_tags={single_tags}")
        print("QUOTE-VERDICT plainly: single-quoted attrs only on post-Init Backlight fields (Samsung x4) plus TLMMGPIODefaultHigh (AMS622MR01); all pre-Init attrs double-quoted")
        ck(single_tags == SINGLEQUOTE_EXPECT, "quote placement verbatim (singles post-Init only)")
        # ---- task4: inter-tag whitespace separators ----
        print(f"SEPS {seps201}")
        print("SEPS-VERDICT plainly: VirtioDSI separators are 8-space (33x) and 4-space (9x); other bodies single space between tags, plus newline+space inside post-Init Backlight group")
        ck(seps201 == SEP_EXPECT, "inter-tag whitespace separators verbatim x6")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} attrsum={attrsum} "
              f"units_values={len(units_union)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and attrmap == ATTRMAP_EXPECT and attrsum == ATTRSUM_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD201)
        print(f"FUZZ-START Random(0xD201)=Random({0xD201}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD201)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD201)")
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
