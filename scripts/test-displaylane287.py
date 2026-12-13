#!/usr/bin/env python3
"""DISPLAYLANE287 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

PE optional-header data-directory census (29 driver PEs).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane286.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). PE binaries read-only
evidence; DisplayDxe PE census regenerated in scratch copy.
No INF/binary edit this lane (binary-internal directory census).
Task1 method: per-PE (machine,nsec,magic,ndirs,nonzero dirs) verbatim.
Task2 method: nonzero-index shape groups with member lists.
Task3 method: index-4 sizes per PE + Counter.
Task4 method: (machine,has3,has9) presence census.
Task5 fuzz: Random(0xD287) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229256 (third
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane287/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane287"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE287-KDIR1"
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
KDIR1_EXPECT = (('qcdx11arm32um7150.dll', (452, 6, 267, 16, ((0, 1916000, 116), (1, 1916116, 80), (2, 1982464, 5424), (3, 1953792, 25632), (4, 1965568, 37712), (5, 1990656, 17452), (6, 1896272, 56), (9, 1896576, 24), (10, 1896328, 188), (12, 831488, 392)))), ('qcdx11arm64xum7150.dll', (43620, 8, 523, 16, ((0, 6389840, 124), (1, 6389964, 80), (2, 6635520, 5424), (3, 6533120, 97696), (4, 6523392, 77864), (5, 6643712, 15600), (6, 6223832, 84), (9, 6224792, 40), (10, 6224240, 312), (12, 3981312, 4096)))), ('qcdx11chpeum7150.dll', (332, 13, 267, 16, ((0, 3527376, 116), (1, 3527492, 100), (2, 3665920, 5424), (3, 3592192, 70632), (4, 3596800, 52288), (5, 3674112, 10648), (6, 3395216, 84), (9, 3395528, 24), (10, 3395312, 188), (12, 2269184, 4096)))), ('qcdx11x86um7150.dll', (332, 5, 267, 16, ((0, 2648432, 112), (1, 2648544, 80), (2, 2695168, 5416), (4, 2715136, 44296), (5, 2703360, 55180), (6, 2629128, 84), (9, 2629448, 24), (10, 2629216, 64), (12, 1515520, 472)))), ('qcdx12arm32um7185.dll', (452, 6, 267, 16, ((0, 2704576, 88), (1, 2704664, 60), (2, 2768896, 6160), (3, 2740224, 27384), (4, 2766336, 44696), (5, 2777088, 24644), (6, 2685112, 56), (9, 2685376, 24), (10, 2685168, 188), (12, 819200, 376)))), ('qcdx12arm64xum7150.dll', (43620, 8, 523, 16, ((0, 8229936, 92), (1, 8230028, 60), (2, 8474624, 6160), (3, 8364032, 102472), (4, 8378368, 94144), (5, 8482816, 30320), (6, 8050696, 84), (9, 8051608, 40), (10, 8051104, 312), (12, 4083712, 4096)))), ('qcdx12chpeum7150.dll', (332, 14, 267, 16, ((0, 4394192, 88), (1, 4394280, 80), (2, 4534272, 6136), (3, 4460544, 73432), (4, 4472320, 59960), (5, 4542464, 18200), (6, 4259152, 84), (9, 4259464, 24), (10, 4259248, 188), (12, 2314240, 4096)))), ('qcdx12x86um7150.dll', (332, 5, 267, 16, ((0, 3570560, 84), (1, 3570644, 60), (2, 3616768, 6200), (4, 3651072, 52472), (5, 3624960, 69016), (6, 3551312, 84), (9, 3551624, 24), (10, 3551400, 64), (12, 1622016, 468)))), ('qcdxarm32compiler7150.dll', (452, 6, 267, 16, ((0, 7653264, 104), (1, 7653368, 60), (2, 7921664, 1560), (3, 7749632, 169440), (4, 8031232, 91016), (5, 7925760, 163468), (6, 7456284, 56), (9, 7456576, 24), (10, 7456344, 188), (12, 6725632, 456)))), ('qcdxarm64xcompiler7150.dll', (43620, 8, 523, 16, ((0, 22362032, 112), (1, 22362144, 60), (2, 22884352, 1560), (3, 22634496, 243360), (4, 22824960, 221120), (5, 22888448, 77852), (6, 22035696, 84), (9, 22036480, 40), (10, 22036112, 312), (12, 20750336, 4096)))), ('qcdxchpecompiler7150.dll', (332, 15, 267, 16, ((0, 13029760, 104), (1, 13029864, 100), (2, 13406208, 1552), (3, 13176832, 227248), (4, 13379584, 138320), (5, 13410304, 60508), (6, 12224376, 84), (9, 12224656, 24), (10, 12224464, 188), (12, 11214848, 4096)))), ('qcdxkm7150.sys', (43620, 10, 523, 16, ((1, 3448888, 100), (2, 3457024, 1288), (3, 2412544, 24112), (4, 2855424, 20080), (5, 3461120, 4144), (6, 1631712, 56), (10, 1631776, 312), (12, 1318912, 1424)))), ('qcdxsdarm32.dll', (452, 6, 267, 16, ((0, 607808, 104), (1, 607912, 60), (2, 802816, 1696), (3, 782336, 18016), (4, 884224, 28208), (5, 806912, 95068), (6, 585872, 56), (9, 586176, 24), (10, 585928, 188), (12, 413696, 372)))), ('qcdxsdarm64x.dll', (43620, 8, 523, 16, ((0, 3956320, 112), (1, 3956432, 60), (2, 4796416, 1696), (3, 4653056, 135648), (4, 4952576, 64024), (5, 4800512, 191624), (6, 3589640, 84), (9, 3590680, 40), (10, 3590048, 312), (12, 3162112, 4096)))), ('qcdxsdchpe.dll', (332, 11, 267, 16, ((0, 2473728, 104), (1, 2473832, 80), (2, 2805760, 1672), (3, 2699264, 103072), (4, 2874368, 45848), (5, 2809856, 103920), (6, 2206764, 84), (9, 2207048, 24), (10, 2206848, 188), (12, 2015232, 4096)))), ('qcdxsdx86.dll', (332, 5, 267, 16, ((0, 941728, 104), (1, 941832, 60), (2, 1138688, 1728), (4, 1247232, 31376), (5, 1142784, 121176), (6, 877344, 84), (9, 877640, 24), (10, 877432, 64), (12, 749568, 440)))), ('qcdxx86compiler7150.dll', (332, 5, 267, 16, ((0, 9597568, 100), (1, 9597668, 80), (2, 9736192, 1552), (4, 9975808, 108080), (5, 9740288, 298024), (6, 9219584, 84), (9, 9219904, 24), (10, 9219672, 64), (12, 8470528, 464)))), ('qchdcpumd7150.dll', (43620, 6, 523, 16, ((0, 49936, 96), (1, 50032, 140), (2, 61440, 1624), (3, 57344, 1112), (4, 52736, 20184), (5, 65536, 284), (6, 47152, 56), (10, 47216, 264), (12, 40960, 552)))), ('qcvidencarm64xmfth2647150.dll', (43620, 8, 523, 16, ((0, 974320, 200), (1, 974520, 240), (2, 1015808, 1512), (3, 995328, 15112), (4, 998400, 20184), (5, 1019904, 3536), (6, 956144, 84), (10, 956560, 312), (12, 888832, 4096)))), ('qcvidencarm64xmfthevc7150.dll', (43620, 8, 523, 16, ((0, 974320, 200), (1, 974520, 240), (2, 1015808, 1512), (3, 995328, 15112), (4, 998400, 20184), (5, 1019904, 3536), (6, 956144, 84), (10, 956560, 312), (12, 888832, 4096)))), ('qcvidencarm64xum7150.dll', (43620, 8, 523, 16, ((0, 179904, 104), (1, 180008, 100), (2, 200704, 1520), (3, 192512, 3432), (4, 182272, 20080), (5, 204800, 664), (6, 174048, 84), (10, 174464, 312), (12, 159744, 4096)))), ('qcvidencmfth2647150.dll', (452, 6, 267, 16, ((0, 361600, 176), (1, 361776, 240), (2, 380928, 1488), (3, 372736, 6312), (4, 384512, 20184), (5, 385024, 15148), (6, 352940, 56), (10, 353000, 188), (12, 311296, 452)))), ('qcvidencmfthevc7150.dll', (452, 6, 267, 16, ((0, 361600, 176), (1, 361776, 240), (2, 380928, 1488), (3, 372736, 6312), (4, 384512, 20184), (5, 385024, 15160), (6, 352940, 56), (10, 353000, 188), (12, 311296, 452)))), ('qcvidencum7150.dll', (452, 6, 267, 16, ((0, 67632, 96), (1, 67728, 120), (2, 77824, 1504), (3, 73728, 1376), (4, 69632, 20184), (5, 81920, 2156), (6, 65244, 56), (10, 65304, 188), (12, 57344, 212)))), ('qcvidencx86mfth2647150.dll', (332, 5, 267, 16, ((0, 399728, 180), (1, 399908, 240), (2, 409600, 1504), (4, 429568, 20184), (5, 413696, 25660), (6, 393624, 112), (10, 393736, 64), (12, 352256, 452)))), ('qcvidencx86mfthevc7150.dll', (332, 5, 267, 16, ((0, 399728, 180), (1, 399908, 240), (2, 409600, 1504), (4, 429568, 20184), (5, 413696, 25636), (6, 393624, 112), (10, 393736, 64), (12, 352256, 452)))), ('qcvidencx86um7150.dll', (332, 5, 267, 16, ((0, 75248, 96), (1, 75344, 100), (2, 81920, 1512), (4, 77824, 20184), (5, 86016, 4436), (6, 73476, 112), (10, 73592, 64), (12, 65536, 224)))), ('qcsmmu7150.sys', (43620, 8, 523, 16, ((1, 487480, 100), (2, 491520, 1032), (3, 475136, 4152), (4, 474112, 20184), (5, 495616, 296), (6, 451504, 56), (10, 451568, 280), (12, 442368, 568)))), ('qcsmmuti7150.sys', (43620, 8, 523, 16, ((1, 487480, 100), (2, 491520, 1032), (3, 475136, 4144), (4, 472576, 18240), (5, 495616, 296), (6, 451520, 56), (10, 451584, 264), (12, 442368, 576)))))
KDIR2_EXPECT = (((0, 1, 2, 3, 4, 5, 6, 9, 10, 12), ('qcdx11arm32um7150.dll', 'qcdx11arm64xum7150.dll', 'qcdx11chpeum7150.dll', 'qcdx12arm32um7185.dll', 'qcdx12arm64xum7150.dll', 'qcdx12chpeum7150.dll', 'qcdxarm32compiler7150.dll', 'qcdxarm64xcompiler7150.dll', 'qcdxchpecompiler7150.dll', 'qcdxsdarm32.dll', 'qcdxsdarm64x.dll', 'qcdxsdchpe.dll')), ((0, 1, 2, 3, 4, 5, 6, 10, 12), ('qchdcpumd7150.dll', 'qcvidencarm64xmfth2647150.dll', 'qcvidencarm64xmfthevc7150.dll', 'qcvidencarm64xum7150.dll', 'qcvidencmfth2647150.dll', 'qcvidencmfthevc7150.dll', 'qcvidencum7150.dll')), ((0, 1, 2, 4, 5, 6, 9, 10, 12), ('qcdx11x86um7150.dll', 'qcdx12x86um7150.dll', 'qcdxsdx86.dll', 'qcdxx86compiler7150.dll')), ((0, 1, 2, 4, 5, 6, 10, 12), ('qcvidencx86mfth2647150.dll', 'qcvidencx86mfthevc7150.dll', 'qcvidencx86um7150.dll')), ((1, 2, 3, 4, 5, 6, 10, 12), ('qcdxkm7150.sys', 'qcsmmu7150.sys', 'qcsmmuti7150.sys')))
KDIR3_EXPECT = ((('qcdx11arm32um7150.dll', 37712), ('qcdx11arm64xum7150.dll', 77864), ('qcdx11chpeum7150.dll', 52288), ('qcdx11x86um7150.dll', 44296), ('qcdx12arm32um7185.dll', 44696), ('qcdx12arm64xum7150.dll', 94144), ('qcdx12chpeum7150.dll', 59960), ('qcdx12x86um7150.dll', 52472), ('qcdxarm32compiler7150.dll', 91016), ('qcdxarm64xcompiler7150.dll', 221120), ('qcdxchpecompiler7150.dll', 138320), ('qcdxkm7150.sys', 20080), ('qcdxsdarm32.dll', 28208), ('qcdxsdarm64x.dll', 64024), ('qcdxsdchpe.dll', 45848), ('qcdxsdx86.dll', 31376), ('qcdxx86compiler7150.dll', 108080), ('qchdcpumd7150.dll', 20184), ('qcvidencarm64xmfth2647150.dll', 20184), ('qcvidencarm64xmfthevc7150.dll', 20184), ('qcvidencarm64xum7150.dll', 20080), ('qcvidencmfth2647150.dll', 20184), ('qcvidencmfthevc7150.dll', 20184), ('qcvidencum7150.dll', 20184), ('qcvidencx86mfth2647150.dll', 20184), ('qcvidencx86mfthevc7150.dll', 20184), ('qcvidencx86um7150.dll', 20184), ('qcsmmu7150.sys', 20184), ('qcsmmuti7150.sys', 18240)), ((18240, 1), (20080, 2), (20184, 10), (28208, 1), (31376, 1), (37712, 1), (44296, 1), (44696, 1), (45848, 1), (52288, 1), (52472, 1), (59960, 1), (64024, 1), (77864, 1), (91016, 1), (94144, 1), (108080, 1), (138320, 1), (221120, 1)))
KDIR4_EXPECT = (((332, False, False), 3), ((332, False, True), 4), ((332, True, True), 4), ((452, True, False), 3), ((452, True, True), 4), ((43620, True, False), 7), ((43620, True, True), 4))
SEED_OFF = 229256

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
        # ---- task1: PE data-directory census all 29 PEs ----
        def pe287(b287):
            e287 = struct.unpack_from("<I", b287, 0x3C)[0]
            machine287, nsec287 = struct.unpack_from("<HH", b287, e287 + 4)
            opt287 = e287 + 24
            magic287 = struct.unpack_from("<H", b287, opt287)[0]
            if magic287 == 0x20B:
                ndirs287 = struct.unpack_from("<I", b287, opt287 + 108)[0]
                dd287 = opt287 + 112
            else:
                ndirs287 = struct.unpack_from("<I", b287, opt287 + 92)[0]
                dd287 = opt287 + 96
            nz287 = tuple((i287,) + struct.unpack_from("<II", b287, dd287 + 8 * i287) for i287 in range(min(ndirs287, 16)) if any(struct.unpack_from("<II", b287, dd287 + 8 * i287)))
            return (machine287, nsec287, magic287, ndirs287, nz287)
        DXDIR287 = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
        SDIR287 = ROOT / "vendor/drivers/Drivers/SOC/SMMU"
        pefiles287 = tuple(sorted((DXDIR287 / n287) for n287 in [p287.name for p287 in DXDIR287.iterdir() if p287.suffix.lower() in (".sys", ".dll")])) + tuple(sorted((SDIR287 / n287) for n287 in [p287.name for p287 in SDIR287.iterdir() if p287.suffix.lower() == ".sys"]))
        rows287 = tuple((p287.name, pe287(p287.read_bytes())) for p287 in pefiles287)
        kdir1_287 = rows287
        print(f"KDIR1 n={len(rows287)} ndirs_set={sorted({r287[1][3] for r287 in rows287})} machines={Counter(r287[1][0] for r287 in rows287)}")
        print("KDIR1-VERDICT plainly: data-directory census for all 29 driver PEs (27 DXKM + 2 SMMU .sys) pinned verbatim (name, machine, nsec, optmagic, ndirs, nonzero (idx,rva,size) tuples as generated); NumberOfRvaAndSizes is 16 for every PE as generated - full 16-slot tables throughout, lane281 section census extended to directories")
        ck(kdir1_287 == KDIR1_EXPECT, "PE data-dir census verbatim")
        # ---- task2: nonzero-index shape groups ----
        shapes287 = {}
        for n287, (_, _, _, _, nz287) in rows287:
            shapes287.setdefault(tuple(x287[0] for x287 in nz287), []).append(n287)
        kdir2_287 = tuple(sorted(((k287, tuple(v287)) for k287, v287 in shapes287.items()), key=lambda kv287: (-len(kv287[1]), kv287[0])))
        print(f"KDIR2 shapes={[(s287, len(v287)) for s287, v287 in kdir2_287]}")
        print("KDIR2-VERDICT plainly: nonzero-directory index shapes grouped verbatim (sys shape lacks export-0/TLS-9; 7 x86 DLLs lack exception-3 (idx-shapes x4+x3); 7 DLLs lack TLS-9 (videnc/hdcp class); full arm DLLs carry all ten) - shape split is by file role/arch as generated, no PE with anomalous/extra directories")
        ck(kdir2_287 == KDIR2_EXPECT, "PE dir shapes verbatim")
        # ---- task3: directory-4 (security/cert) census ----
        cert287 = tuple((n287, next(((r287, s287) for i287, r287, s287 in nz287 if i287 == 4), (None, None))[1]) for n287, (_, _, _, _, nz287) in rows287)
        kdir3_287 = (cert287, tuple(sorted(Counter(s287 for _, s287 in cert287).items(), key=lambda kv287: (kv287[0] or 0))))
        print(f"KDIR3 certsizes={kdir3_287[1]}")
        print("KDIR3-VERDICT plainly: index-4 directory sizes per PE pinned verbatim with Counter as generated (20184-class cert blobs dominate the DLL set; KMD and both SMMU .sys carry their own sizes from the table) - every one of the 29 PEs has a nonzero index-4 entry, consistent with all files being signed (matches .cat cataloging lane282; index named security directory by PE convention, plainly stated)")
        ck(kdir3_287 == KDIR3_EXPECT and all(s287 for _, s287 in cert287), "PE cert-dir census verbatim")
        # ---- task4: idx3/idx9 presence by machine ----
        pres287 = tuple(sorted(Counter((r287[1][0], 3 in [x287[0] for x287 in r287[1][4]], 9 in [x287[0] for x287 in r287[1][4]]) for r287 in rows287).items(), key=lambda kv287: (kv287[0][0], kv287[0][1], kv287[0][2])))
        kdir4_287 = pres287
        print(f"KDIR4 {pres287}")
        print("KDIR4-VERDICT plainly: (machine, has-idx3, has-idx9) census as generated (0x14c idx3 split: 7 x86 absent vs 4 CHPE present; 0x1c4 idx3 present x7 with TLS-9 split; 0xaa64 TLS-9 split by role) - directory presence follows toolchain/arch conventions per file family, recorded plainly with no driver-text consequence (binaries read-only)")
        ck(kdir4_287 == KDIR4_EXPECT, "PE idx3/9 presence verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} pes={len(rows287)} "
              f"shapes={[(s287, len(v287)) for s287, v287 in kdir2_287]}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and kdir1_287 == KDIR1_EXPECT and kdir2_287 == KDIR2_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD287)
        print(f"FUZZ-START Random(0xD287)=Random({0xD287}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD287)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD287)")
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
