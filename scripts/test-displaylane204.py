#!/usr/bin/env python3
"""DISPLAYLANE204 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Inner FV FFS census x97: types, section shapes, DisplayDxe neighborhood.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/id_tokens_of/hex_runs_of/
substr_token_counts/token_census/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane203.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). FFS census uses the
same walk(inner,8) rows parsed in main; PE census regenerated in
scratch PE copy (DisplayDxe PE as before).
Task1 method: per FFS row (index, offset, type byte, size, UI name,
GUID string, section-type tuple in file order); type distribution;
named/unnamed counts.
Task2 method: section-type-sequence pattern counts over all files;
files with/without a 0x10 PE32 section (names, in file order).
Task3 method: DisplayDxe row index, predecessor/successor (name,size);
rank of its 0x10 payload length among all 0x10 payloads descending;
display-adjacent file names by case-insensitive substring match on
display/graphics/console/logo/.bmp/tlmm/i2c/pmic (file order).
Task4 method: .bmp-named files: FFS size, first 2 payload bytes of the
first 0x19 section, payload length.
Task5 fuzz: Random(0xD204) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229518 (fifth AMB667UM06
occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane204/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane204"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE204-FFS97-DXEDISPLAYIDX50"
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
FFSALL_EXPECT = [(0, 128, 2, 1196, '', 'FC510EE7-FFDC-11D4-BD41-0080C73C8881', ('0x19',)), (1, 1328, 5, 216112, 'DxeCore', 'D6A2CB7F-6A18-4E2F-B43B-9920A733700A', ('0x10', '0x15')), (2, 217440, 7, 91426, 'PcdDxe', '80CF7257-87AB-47F9-A3FE-D50B76D89541', ('0x19', '0x13', '0x10', '0x15')), (3, 308872, 7, 97356, 'ArmCpuDxe', 'B8D9777E-D72A-451F-9BDB-BAFB52A68415', ('0x13', '0x10', '0x15')), (4, 406232, 7, 75854, 'RuntimeDxe', 'B601F8C4-43B7-4784-95B1-F4226CB40CEE', ('0x13', '0x10', '0x15')), (5, 482088, 7, 93272, 'SecurityStubDxe', 'F80697E9-7FD6-4665-8646-88E33EF71DFC', ('0x13', '0x10', '0x15')), (6, 575360, 7, 49222, 'ScmDxe', '2D7A83E3-E343-4FFB-9109-631F2EE11694', ('0x13', '0x10', '0x15')), (7, 624584, 7, 61508, 'TzDxe', '6925FAD3-E243-4B69-AD61-3F978C8ABC60', ('0x13', '0x10', '0x15')), (8, 686096, 7, 73316, 'WatchdogTimer', 'F099D67F-71AE-4C36-B2A3-DCEB0EB2B7D8', ('0x13', '0x10', '0x15')), (9, 759416, 7, 75372, 'CapsuleRuntimeDxe', '42857F0A-13F2-4B21-8A23-53D3F714B840', ('0x13', '0x10', '0x15')), (10, 834792, 7, 61562, 'ReportStatusCodeRouterRuntimeDxe', 'D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C', ('0x13', '0x10', '0x15')), (11, 896360, 7, 74880, 'StatusCodeHandlerRuntimeDxe', '6C2004EF-4E0E-4BE4-B14C-340EB4AA5891', ('0x13', '0x10', '0x15')), (12, 971240, 7, 117342, 'VariableRuntimeDxe', 'CBD2E4D5-7068-4FF5-B462-9822B4AD8D60', ('0x13', '0x10', '0x15')), (13, 1088584, 7, 72298, 'EmbeddedMonotonicCounter', 'FCABE6A7-7953-4A84-B7EC-D29E89B62E87', ('0x13', '0x10', '0x15')), (14, 1160888, 7, 75364, 'SimpleTextInOutSerial', '6696936D-3637-467C-87CB-14EA8248948C', ('0x13', '0x10', '0x15')), (15, 1236256, 7, 77924, 'ResetSystemRuntimeDxe', '4B28E4C7-FF36-4E10-93CF-A82159E777C5', ('0x13', '0x10', '0x15')), (16, 1314184, 7, 73828, 'RealTimeClock', 'B336F62D-4135-4A55-AE4E-4971BBF0885D', ('0x13', '0x10', '0x15')), (17, 1388016, 7, 72786, 'MetronomeDxe', '4C6E0267-C77D-410D-8100-1495911A989D', ('0x13', '0x10', '0x15')), (18, 1460808, 7, 77386, 'PrintDxe', '79E4A61C-ED73-4312-94FE-E3E7563362A9', ('0x13', '0x10', '0x15')), (19, 1538200, 7, 116308, 'DevicePathDxe', '9B680FCE-AD6B-4F3A-B60B-F59899003443', ('0x13', '0x10', '0x15')), (20, 1654512, 7, 84030, 'ConPlatformDxe', '51CCF399-4FDF-4E55-A45B-E123F84D456A', ('0x10', '0x15')), (21, 1738544, 7, 93758, 'ConSplitterDxe', '408EDCEC-CF6D-477C-A5A8-B4844E3DE281', ('0x10', '0x15')), (22, 1832304, 7, 88134, 'GraphicsConsoleDxe', 'CCCB0C28-4B24-11D5-9A5A-0090273FC14D', ('0x10', '0x15')), (23, 1920440, 7, 178256, 'HiiDatabase', '348C4D62-BFBD-4882-9ECE-C80BB1C4783B', ('0x13', '0x10', '0x15')), (24, 2098696, 7, 65590, 'EnvDxe', '90A49AFD-422F-08AE-9611-E788D3804845', ('0x13', '0x10', '0x15')), (25, 2164288, 7, 96860, 'ArmGicDxe', 'DE371F7C-DEC4-4D21-ADF1-593ABCC15882', ('0x13', '0x10', '0x15')), (26, 2261152, 7, 73824, 'ArmTimerDxe', '49EA041E-6752-42CA-B0B1-7344FE2546B7', ('0x13', '0x10', '0x15')), (27, 2334976, 7, 45152, 'ChipInfoDxe', '10E193DF-9966-44E7-B17C-59DD831E20FC', ('0x13', '0x10', '0x15')), (28, 2380128, 7, 36920, 'SmemDxe', 'F541D663-4A48-40AA-AABF-FF158CCAE34C', ('0x13', '0x10', '0x15')), (29, 2417048, 7, 77880, 'ULogDxe', 'E43128A8-8692-42B6-8AFA-676158578D18', ('0x13', '0x10', '0x15')), (30, 2494928, 7, 77878, 'NpaDxe', 'CB29F4D1-7F37-4692-A416-93E82E219711', ('0x13', '0x10', '0x15')), (31, 2572808, 7, 32826, 'CmdDbDxe', 'ABA01FF8-2CCB-4E12-8B2E-CD3F4A742993', ('0x13', '0x10', '0x15')), (32, 2605640, 7, 65608, 'RpmhDxe', 'CB29F4D1-7F37-4692-A416-93E82E219766', ('0x13', '0x10', '0x15')), (33, 2671248, 7, 36918, 'PdcDxe', 'B43C22DB-6333-490C-872D-0A73439059FD', ('0x13', '0x10', '0x15')), (34, 2708168, 7, 83508, 'DiskIoDxe', '6B38F7B4-AD98-40E9-9093-ACA2B5A253C4', ('0x10', '0x15')), (35, 2791680, 7, 90170, 'PartitionDxe', '1FA1F39E-FEFF-4AAE-BD7B-38A070A3B609', ('0x10', '0x15')), (36, 2881856, 7, 107048, 'Fat', '961578FE-B6B7-44C3-AF35-6BC705CD2B1F', ('0x10', '0x15')), (37, 2988904, 7, 73782, 'EnglishDxe', 'CD3BAFB6-50FB-4FE8-8E4E-AB74D2C1A600', ('0x10', '0x15')), (38, 3062688, 7, 270412, 'DALSYSDxe', '8E9BD160-B184-11DF-94E2-0800200C9A66', ('0x13', '0x10', '0x15')), (39, 3333104, 7, 278618, 'ClockDxe', '4DB5DEA6-5302-4D1A-8A82-677A683B0D29', ('0x13', '0x10', '0x15')), (40, 3611728, 7, 61510, 'CPRDxe', '1B52138D-3FA3-4E50-B958-20887353F809', ('0x13', '0x10', '0x15')), (41, 3673240, 7, 45332, 'HALIOMMUDxe', '9A00771F-36D4-4DD5-8916-C48ED9B16B86', ('0x13', '0x10', '0x15')), (42, 3718576, 7, 32840, 'HWIODxe', 'AF9763A2-033B-4109-8E17-56A98D380C92', ('0x13', '0x10', '0x15')), (43, 3751416, 7, 86282, 'GpiDxe', '569EA0DE-B557-4043-84CF-01103FE516E5', ('0x13', '0x10', '0x15')), (44, 3837704, 7, 36986, 'I2CDxe', '04DE8591-D2B3-4077-BBBE-B12070094EB6', ('0x13', '0x10', '0x15')), (45, 3874696, 7, 45112, 'SPMIDxe', '2A7B4BEF-80CD-49E1-B473-374BA4D673FC', ('0x13', '0x10', '0x15')), (46, 3919808, 7, 110680, 'SdccDxe', 'F10F76DB-42C1-533F-34A8-69BE24653110', ('0x13', '0x10', '0x15')), (47, 4030488, 7, 114758, 'UFSDxe', '0D35CD8E-97EA-4F9A-96AF-0F0D89F76567', ('0x13', '0x10', '0x15')), (48, 4145248, 7, 36936, 'TLMMDxe', '8681CC5A-0DF6-441E-B4B8-E915C538F067', ('0x13', '0x10', '0x15')), (49, 4182184, 7, 32848, 'Vib', 'AA2E776D-8C9C-4268-998A-8B0A13BF0501', ('0x13', '0x10', '0x15')), (50, 4215032, 7, 323770, 'DisplayDxe', '4138022F-06C7-4F79-9C94-7E33B511A4E7', ('0x13', '0x10', '0x15')), (51, 4538808, 7, 32856, 'PlatformInfoDxe', 'B105211B-BBBD-4ADD-A3B0-D1CF4A52154C', ('0x13', '0x10', '0x15')), (52, 4571664, 7, 41090, 'ButtonsDxe', '5BD181DB-0487-4F1A-AE73-820E165611B3', ('0x13', '0x10', '0x15')), (53, 4612760, 7, 143448, 'PmicDxe', '5776232E-082D-4B75-9A0E-FE1D13F7A5D9', ('0x13', '0x10', '0x15')), (54, 4756208, 7, 76366, 'A71KeysDxe', '6F2A4C11-9D3B-4E77-B0A5-2D6E8C41F3B7', ('0x13', '0x10', '0x15')), (55, 4832576, 7, 36930, 'ChargerExDxe', '2E3042F3-2BB9-463F-8866-56D75B7C4AB0', ('0x13', '0x10', '0x15')), (56, 4869512, 7, 32842, 'QcomChargerDxeLA', '4BCE7F36-428E-4393-99E3-7E0844404DBA', ('0x13', '0x10', '0x15')), (57, 4902360, 7, 36932, 'UsbPwrCtrlDxe', '11FAED4C-B21F-4D88-8E48-C4C28A1E50DF', ('0x13', '0x10', '0x15')), (58, 4939296, 7, 41046, 'AdcDxe', '5A5CB8CA-9382-4E0C-B383-77FB517CD9EB', ('0x13', '0x10', '0x15')), (59, 4980344, 7, 32842, 'TsensDxe', 'F09AD92E-485C-9CDB-3E05-3385C38F94CC', ('0x13', '0x10', '0x15')), (60, 5013192, 7, 49204, 'LimitsDxe', 'F09AD92E-4E91-490F-AB99-E69939B840B2', ('0x10', '0x15')), (61, 5062400, 7, 41022, 'DDRInfoDxe', '7DB0793A-4402-4BE1-906E-D0FABAD2707E', ('0x13', '0x10', '0x15')), (62, 5103424, 7, 110942, 'UsbfnDwc3Dxe', '94F8A6A7-DC34-4101-88C1-99179CCEAE83', ('0x13', '0x10', '0x15')), (63, 5214368, 7, 41266, 'XhciPciEmulation', 'BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1', ('0x13', '0x10', '0x15')), (64, 5255640, 7, 98352, 'XhciDxe', 'B7F50E91-A759-412C-ADE4-DCD03E7F7C28', ('0x10', '0x15')), (65, 5353992, 7, 106036, 'UsbBusDxe', '240612B7-A063-11D4-9A3A-0090273FC14D', ('0x10', '0x15')), (66, 5460032, 7, 89650, 'UsbKbDxe', '2D2E62CF-9ECF-43B7-8219-94E7FC713DFE', ('0x10', '0x15')), (67, 5549688, 7, 89156, 'UsbMassStorageDxe', '9FB4B4A7-42C0-4BCD-8540-9BCC6711F83E', ('0x10', '0x15')), (68, 5638848, 7, 53308, 'UsbMsdDxe', '5AF77F10-90DF-4E7E-8325-A17EC09D5443', ('0x13', '0x10', '0x15')), (69, 5692160, 7, 53314, 'UsbDeviceDxe', '3299A266-15F0-4346-8318-716336736D3E', ('0x13', '0x10', '0x15')), (70, 5745480, 7, 65654, 'UsbConfigDxe', 'CD823A4D-7DEC-4531-AE5D-4134FA4127B8', ('0x13', '0x10', '0x15')), (71, 5811136, 7, 57392, 'HashDxe', '3ADF8DDA-1850-44C5-8C63-BB991849BC6F', ('0x10', '0x15')), (72, 5868528, 7, 53300, 'CipherDxe', '5F0937CD-73F9-445E-B320-BB6FD5D3CBDE', ('0x10', '0x15')), (73, 5921832, 7, 32814, 'RngDxe', 'B0D3689E-11F8-43C6-8ECE-023A29CEC35B', ('0x10', '0x15')), (74, 5954648, 7, 437902, 'BdsDxe', '6D33944A-EC75-4855-A54D-809C75241F6C', ('0x13', '0x10', '0x15')), (75, 6392552, 9, 136288, 'UiApp', '462CAA21-7614-4503-836E-8AB6F4662331', ('0x15', '0x19', '0x10')), (76, 6528840, 7, 106566, 'PILDxe', '1D317734-4083-47C6-83EA-E3A42F2A6BFF', ('0x13', '0x10', '0x15')), (77, 6635408, 7, 41026, 'ShmBridgeDxe', '9C1EB71F-DD6C-4ED5-9F6A-5CC0CA789F16', ('0x13', '0x10', '0x15')), (78, 6676440, 2, 4728, 'SecParti.cfg', 'A1E235DE-E825-4591-9623-C43175811826', ('0x15', '0x19')), (79, 6681168, 2, 2627, 'uefipil.cfg', '21E9BDD9-6C3F-4F10-84A5-BBEC322741F1', ('0x15', '0x19')), (80, 6683800, 2, 12664, 'QcomChargerCfg.cfg', '45FE4B7C-150C-45DA-A021-4BEB2048EC6F', ('0x15', '0x19')), (81, 6696464, 7, 80468, 'RamManagerDxe', 'F4C010C0-96F1-4B49-BFDA-E982B807F44E', ('0x13', '0x10', '0x15')), (82, 6776936, 7, 84556, 'SmbiosDxe', 'F9D88642-0737-49BC-81B5-6889CD57D9EA', ('0x13', '0x10', '0x15')), (83, 6861496, 7, 80982, 'SmBiosTableDxe', '50A15B6F-E3A9-4192-9640-369CB367C4DE', ('0x13', '0x10', '0x15')), (84, 6942480, 7, 97362, 'AcpiTableDxe', '9622E42C-8E38-4A08-9E8F-54F784652F6B', ('0x13', '0x10', '0x15')), (85, 7039848, 7, 72802, 'AcpiPlatform', 'CB933912-DF8F-4305-B1F9-7B44FA11395C', ('0x13', '0x10', '0x15')), (86, 7112656, 2, 20386, 'AcpiTables', '7E374E25-8E01-4FEE-87F2-390C23C606CD', ('0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x15')), (87, 7133048, 7, 75866, 'BootGraphicsResourceTableDxe', 'B8E62775-BB0A-43F0-A843-5BE8B14F8CCD', ('0x10', '0x15')), (88, 7208920, 7, 162950, 'SetupBrowser', 'EBF342FE-B1D3-4EF8-957C-8048606FF671', ('0x13', '0x10', '0x15')), (89, 7371872, 9, 148580, 'BootManagerMenuApp', 'EEC25BDC-67F2-4D95-B1D5-F81B2039D11D', ('0x15', '0x19', '0x10')), (90, 7520456, 9, 408124, 'MsBootPolicy', '50670071-478F-4BE7-AD13-8754F379C62F', ('0x15', '0x10')), (91, 7928584, 9, 75316, 'UFPLoader', 'CC680C97-94CE-4C09-A377-4BED5E6E9CB9', ('0x15', '0x10')), (92, 8003904, 9, 443974, 'ufpdevicefw', '643D4788-63C8-40D2-BD7A-6842E66850D1', ('0x10', '0x15', '0x14')), (93, 8447880, 9, 349752, 'MassStorage', 'FB14ECD8-9432-48B8-A692-AE4BC19D568B', ('0x15', '0x10')), (94, 8797632, 2, 91138, 'BootLogo.bmp', '7BB28B99-61BB-11D5-9A5D-0090273FC14D', ('0x19', '0x15')), (95, 8888776, 2, 91138, 'NoBootOS.bmp', '1554FBBE-A3E6-7C40-97B3-9DAF603A0250', ('0x19', '0x15')), (96, 8979920, 2, 251144, 'MassStorage.bmp', '1201F964-E3D0-C840-AED1-C46C3391DC43', ('0x19', '0x15'))]
FFSTYPE_EXPECT = {2: 8, 5: 1, 7: 82, 9: 6}
SECSHAPE_EXPECT = ({('0x19',): 1, ('0x10', '0x15'): 17, ('0x19', '0x13', '0x10', '0x15'): 1, ('0x13', '0x10', '0x15'): 65, ('0x15', '0x19', '0x10'): 2, ('0x15', '0x19'): 3, ('0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x19', '0x15'): 1, ('0x15', '0x10'): 3, ('0x10', '0x15', '0x14'): 1, ('0x19', '0x15'): 3}, 89, ['', 'SecParti.cfg', 'uefipil.cfg', 'QcomChargerCfg.cfg', 'AcpiTables', 'BootLogo.bmp', 'NoBootOS.bmp', 'MassStorage.bmp'])
DISPLAYNB_EXPECT = (50, ('Vib', 32848), ('PlatformInfoDxe', 32856), 5, ['GraphicsConsoleDxe', 'I2CDxe', 'TLMMDxe', 'DisplayDxe', 'PmicDxe', 'BootGraphicsResourceTableDxe', 'BootLogo.bmp', 'NoBootOS.bmp', 'MassStorage.bmp'])
BMP_EXPECT = [('BootLogo.bmp', 91138, b'BM', 91078), ('NoBootOS.bmp', 91138, b'BM', 91078), ('MassStorage.bmp', 251144, b'BM', 251078)]
SEED_OFF = 229518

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
        # ---- task1: inner FV FFS census x97 ----
        ffsall204 = [(i, r204["off"], r204["type"], r204["size"], r204["name"], r204["guid"],
                      tuple(hex(s204) for s204, _o204, _d204 in r204["secs"])) for i, r204 in enumerate(rows)]
        typedist204 = dict(Counter(r204["type"] for r204 in rows))
        named204 = sum(1 for r204 in rows if r204["name"])
        print(f"FFSCENSUS n={len(rows)} types={typedist204} named={named204} unnamed={len(rows)-named204} first={ffsall204[0]}")
        print("FFSCENSUS-VERDICT plainly: 97 FFS files, types dxe-driver7 x82, freeform2 x8, application9 x6, dxe-core5 x1; 96 named, sole unnamed is first file at off128 type2")
        ck(ffsall204 == FFSALL_EXPECT and typedist204 == FFSTYPE_EXPECT and named204 == 96,
           "FFS census verbatim x97 (offset/type/size/name/guid/sections)")
        # ---- task2: section shapes ----
        shape204 = dict(Counter(tuple(hex(s204) for s204, _o, _d in r204["secs"]) for r204 in rows))
        pe32names204 = [r204["name"] for r204 in rows if any(s204 == 0x10 for s204, _o, _d in r204["secs"])]
        nope32names204 = [r204["name"] for r204 in rows if not any(s204 == 0x10 for s204, _o, _d in r204["secs"])]
        secshape204 = (shape204, len(pe32names204), nope32names204)
        print(f"FFSSHAPE shapes={shape204} pe32_files={len(pe32names204)} nope32={nope32names204}")
        print("FFSSHAPE-VERDICT plainly: 89 files carry a PE32 (0x10) section; the 8 without are all type2 freeform (incl. unnamed first file and 3 bmp assets)")
        ck(secshape204 == SECSHAPE_EXPECT, "FFS section shapes verbatim (patterns + PE32/no-PE32 split)")
        # ---- task3: DisplayDxe neighborhood + display-adjacent names ----
        didx204 = next(i for i, r204 in enumerate(rows) if r204["name"] == "DisplayDxe")
        pe32sizes204 = sorted(((len(d204), r204["name"]) for r204 in rows for s204, _o, d204 in r204["secs"] if s204 == 0x10), reverse=True)
        drank204 = [n for _sz, n in pe32sizes204].index("DisplayDxe") + 1
        kw204 = ("display", "graphics", "console", "logo", ".bmp", "tlmm", "i2c", "pmic")
        adj204 = [r204["name"] for r204 in rows if any(k in r204["name"].lower() for k in kw204)]
        displaynb204 = (didx204, (rows[didx204 - 1]["name"], rows[didx204 - 1]["size"]),
                        (rows[didx204 + 1]["name"], rows[didx204 + 1]["size"]), drank204, adj204)
        print(f"DISPLAYNB idx={didx204} prev={displaynb204[1]} next={displaynb204[2]} pe32_size_rank={drank204}/88 adjacent={adj204}")
        print("DISPLAYNB-VERDICT plainly: DisplayDxe FFS index 50 of 97 between Vib (prev) and PlatformInfoDxe (next); PE32 payload 323584 ranks 5th largest of 89 PE32 files")
        ck(displaynb204 == DISPLAYNB_EXPECT, "DisplayDxe neighborhood verbatim (idx50, Vib/PlatformInfoDxe, rank, adjacent names)")
        # ---- task4: bmp asset files ----
        bmp204 = []
        for r204 in rows:
            if r204["name"].endswith(".bmp"):
                pay204 = next(d204 for s204, _o, d204 in r204["secs"] if s204 == 0x19)
                bmp204.append((r204["name"], r204["size"], pay204[:2], len(pay204)))
        print(f"BMPASSETS {bmp204}")
        print("BMPASSETS-VERDICT plainly: 3 bmp FFS assets (BootLogo/NoBootOS 91078B payloads, MassStorage 251078B), payloads start 'BM'")
        ck(bmp204 == BMP_EXPECT, "bmp assets verbatim x3 (sizes + BM payloads)")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} ffs_n={len(rows)} "
              f"display_idx={didx204} pe32_rank={drank204}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and ffsall204 == FFSALL_EXPECT and displaynb204 == DISPLAYNB_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD204)
        print(f"FUZZ-START Random(0xD204)=Random({0xD204}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD204)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD204)")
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
