#!/usr/bin/env python3
"""DISPLAYLANE297 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

PE section-header scalar census (29 DXKM/SMMU PEs).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane296.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). PE files read-only
by path (lane287 file order: DXKM .dll/.sys sorted + SMMU .sys);
DisplayDxe PE census regenerated in scratch copy. No edit this lane.
Task1 method: per-PE (name, chars, vsize, vaddr, rawsize, rawptr) rows.
Task2 method: section-name -> characteristics Counter census.
Task3 method: distinct (name,chars) layout shapes + member files.
Task4 method: empty-raw + rawptr512 + vaddr4096 alignment booleans.
Task5 fuzz: Random(0xD297) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229707 (sixth
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane297/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane297"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE297-KSEC1"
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
KSEC1_EXPECT = (('qcdx11arm32um7150.dll', (('.text', 1610612768, 823748, 4096, 823808, 1024), ('.rdata', 1073741888, 1086972, 831488, 1086976, 824832), ('.data', 3221225536, 32604, 1921024, 4096, 1911808), ('.pdata', 1073741888, 25632, 1953792, 26112, 1915904), ('.rsrc', 1073741888, 5424, 1982464, 5632, 1942016), ('.reloc', 1107296320, 17452, 1990656, 17920, 1947648))), ('qcdx11arm64xum7150.dll', (('.text', 1610612768, 3969970, 4096, 3970048, 1024), ('.hexpthk', 1610612768, 48, 3977216, 512, 3971072), ('.rdata', 1073741888, 2417592, 3981312, 2417664, 3971584), ('.data', 3221225536, 127816, 6402048, 12800, 6389248), ('.pdata', 1073741888, 97708, 6533120, 97792, 6402048), ('.a64xrm', 1073741888, 32, 6631424, 512, 6499840), ('.rsrc', 1073741888, 5424, 6635520, 5632, 6500352), ('.reloc', 1107296320, 17104, 6643712, 17408, 6505984))), ('qcdx11chpeum7150.dll', (('.text', 1610612768, 2233729, 4096, 2233856, 1536), ('__os_wow', 1610612768, 136, 2240512, 512, 2235392), ('uuuuu', 1610612768, 152, 2244608, 512, 2235904), ('r', 1610612768, 140, 2248704, 512, 2236416), ('uu', 1610612768, 288, 2252800, 512, 2236928), ('uuu', 1610612768, 140, 2256896, 512, 2237440), ('uuuu', 1610612768, 152, 2260992, 512, 2237952), ('.hexpthk', 1610612768, 32, 2265088, 512, 2238464), ('.rdata', 1073741888, 1262032, 2269184, 1262080, 2238976), ('.data', 3221225536, 55112, 3534848, 8704, 3501056), ('.pdata', 1073741888, 70632, 3592192, 70656, 3509760), ('.rsrc', 1073741888, 5424, 3665920, 5632, 3580416), ('.reloc', 1107296320, 10648, 3674112, 10752, 3586048))), ('qcdx11x86um7150.dll', (('.text', 1610612768, 1507866, 4096, 1508352, 1024), ('.rdata', 1073741888, 1135824, 1515520, 1136128, 1509376), ('.data', 3221225536, 39512, 2654208, 8704, 2645504), ('.rsrc', 1073741888, 5416, 2695168, 5632, 2654208), ('.reloc', 1107296320, 55180, 2703360, 55296, 2659840))), ('qcdx12arm32um7185.dll', (('.text', 1610612768, 815068, 4096, 815104, 1024), ('.rdata', 1073741888, 1887698, 819200, 1887744, 816128), ('.data', 3221225536, 31520, 2707456, 3072, 2703872), ('.pdata', 1073741888, 27384, 2740224, 27648, 2706944), ('.rsrc', 1073741888, 6160, 2768896, 6656, 2734592), ('.reloc', 1107296320, 24644, 2777088, 25088, 2741248))), ('qcdx12arm64xum7150.dll', (('.text', 1610612768, 4072370, 4096, 4072448, 1024), ('.hexpthk', 1610612768, 32, 4079616, 512, 4073472), ('.rdata', 1073741888, 4154288, 4083712, 4154368, 4073984), ('.data', 3221225536, 122784, 8241152, 7680, 8228352), ('.pdata', 1073741888, 102484, 8364032, 102912, 8236032), ('.a64xrm', 1073741888, 24, 8470528, 512, 8338944), ('.rsrc', 1073741888, 6160, 8474624, 6656, 8339456), ('.reloc', 1107296320, 31804, 8482816, 32256, 8346112))), ('qcdx12chpeum7150.dll', (('.text', 1610612768, 2274689, 4096, 2274816, 1536), ('__os_wow', 1610612768, 136, 2281472, 512, 2276352), ('uuuuu', 1610612768, 152, 2285568, 512, 2276864), ('r', 1610612768, 140, 2289664, 512, 2277376), ('uu', 1610612768, 288, 2293760, 512, 2277888), ('uuu', 1610612768, 140, 2297856, 512, 2278400), ('uuuu', 1610612768, 152, 2301952, 512, 2278912), ('u8u', 1610612768, 152, 2306048, 512, 2279424), ('.hexpthk', 1610612768, 16, 2310144, 512, 2279936), ('.rdata', 1073741888, 2085324, 2314240, 2085376, 2280448), ('.data', 3221225536, 54532, 4403200, 8192, 4365824), ('.pdata', 1073741888, 73432, 4460544, 73728, 4374016), ('.rsrc', 1073741888, 6136, 4534272, 6144, 4447744), ('.reloc', 1107296320, 18200, 4542464, 18432, 4453888))), ('qcdx12x86um7150.dll', (('.text', 1610612768, 1614475, 4096, 1614848, 1024), ('.rdata', 1073741888, 1951382, 1622016, 1951744, 1615872), ('.data', 3221225536, 38892, 3575808, 7680, 3567616), ('.rsrc', 1073741888, 6200, 3616768, 6656, 3575296), ('.reloc', 1107296320, 69016, 3624960, 69120, 3581952))), ('qcdxarm32compiler7150.dll', (('.text', 1610612768, 6719364, 4096, 6719488, 1024), ('.rdata', 1073741888, 930418, 6725632, 930816, 6720512), ('.data', 3221225536, 86704, 7659520, 44544, 7651328), ('.pdata', 1073741888, 169440, 7749632, 169472, 7695872), ('.rsrc', 1073741888, 1560, 7921664, 2048, 7865344), ('.reloc', 1107296320, 163468, 7925760, 163840, 7867392))), ('qcdxarm64xcompiler7150.dll', (('.text', 1610612768, 20738226, 4096, 20738560, 1024), ('.hexpthk', 1610612768, 48, 20746240, 512, 20739584), ('.rdata', 1073741888, 1619016, 20750336, 1619456, 20740096), ('.data', 3221225536, 260616, 22372352, 139264, 22359552), ('.pdata', 1073741888, 243372, 22634496, 243712, 22498816), ('.a64xrm', 1073741888, 32, 22880256, 512, 22742528), ('.rsrc', 1073741888, 1560, 22884352, 2048, 22743040), ('.reloc', 1107296320, 79564, 22888448, 79872, 22745088))), ('qcdxchpecompiler7150.dll', (('.text', 1610612768, 11171283, 4096, 11171328, 1536), ('', 1610612768, 144, 11177984, 512, 11172864), ('_os_wowa', 1610612768, 272, 11182080, 512, 11173376), ('__os_wow', 1610612768, 280, 11186176, 512, 11173888), ('u', 1610612768, 144, 11190272, 512, 11174400), ('uu', 1610612768, 288, 11194368, 512, 11174912), ('uuuu', 1610612768, 152, 11198464, 512, 11175424), ('uuu', 1610612768, 284, 11202560, 512, 11175936), ('uuuuu', 1610612768, 152, 11206656, 512, 11176448), ('.hexpthk', 1610612768, 32, 11210752, 512, 11176960), ('.rdata', 1073741888, 1819112, 11214848, 1819136, 11177472), ('.data', 3221225536, 136512, 13037568, 92672, 12996608), ('.pdata', 1073741888, 227248, 13176832, 227328, 13089280), ('.rsrc', 1073741888, 1552, 13406208, 2048, 13316608), ('.reloc', 1107296320, 60508, 13410304, 60928, 13318656))), ('qcdxkm7150.sys', (('DxKmdAto', 1744830496, 204, 4096, 512, 1024), ('.text', 1744830496, 1307776, 8192, 1308160, 1536), ('.rdata', 1207959616, 334740, 1318912, 334848, 1309696), ('.data', 3355443264, 753736, 1654784, 163840, 1644544), ('.pdata', 1207959616, 24112, 2412544, 24576, 1808384), ('PAGE', 1610612768, 1006412, 2437120, 1006592, 1832960), ('PAGEDATA', 1073741888, 3628, 3444736, 4096, 2839552), ('INIT', 1644167200, 5438, 3448832, 5632, 2843648), ('.rsrc', 1207959616, 1288, 3457024, 1536, 2849280), ('.reloc', 1107296320, 4144, 3461120, 4608, 2850816))), ('qcdxsdarm32.dll', (('.text', 1610612768, 405940, 4096, 406016, 1024), ('.rdata', 1073741888, 196376, 413696, 196608, 407040), ('.data', 3221225536, 168036, 610304, 164864, 603648), ('.pdata', 1073741888, 18016, 782336, 18432, 768512), ('.rsrc', 1073741888, 1696, 802816, 2048, 786944), ('.reloc', 1107296320, 95068, 806912, 95232, 788992))), ('qcdxsdarm64x.dll', (('.text', 1610612768, 3150882, 4096, 3151360, 1024), ('.hexpthk', 1610612768, 48, 3158016, 512, 3152384), ('.rdata', 1073741888, 803872, 3162112, 804352, 3152896), ('.data', 3221225536, 680220, 3969024, 663552, 3957248), ('.pdata', 1073741888, 135660, 4653056, 135680, 4620800), ('.a64xrm', 1073741888, 32, 4792320, 512, 4756480), ('.rsrc', 1073741888, 1696, 4796416, 2048, 4756992), ('.reloc', 1107296320, 193036, 4800512, 193536, 4759040))), ('qcdxsdchpe.dll', (('.text', 1610612768, 1988933, 4096, 1989120, 1024), ('uuuuuuu', 1610612768, 160, 1994752, 512, 1990144), ('uuu', 1610612768, 140, 1998848, 512, 1990656), ('uuuuu', 1610612768, 152, 2002944, 512, 1991168), ('uu', 1610612768, 144, 2007040, 512, 1991680), ('.hexpthk', 1610612768, 32, 2011136, 512, 1992192), ('.rdata', 1073741888, 463284, 2015232, 463360, 1992704), ('.data', 3221225536, 215516, 2482176, 208896, 2456064), ('.pdata', 1073741888, 103072, 2699264, 103424, 2664960), ('.rsrc', 1073741888, 1672, 2805760, 2048, 2768384), ('.reloc', 1107296320, 103920, 2809856, 103936, 2770432))), ('qcdxsdx86.dll', (('.text', 1610612768, 742442, 4096, 742912, 1024), ('.rdata', 1073741888, 194818, 749568, 195072, 743936), ('.data', 3221225536, 190660, 946176, 184832, 939008), ('.rsrc', 1073741888, 1728, 1138688, 2048, 1123840), ('.reloc', 1107296320, 121176, 1142784, 121344, 1125888))), ('qcdxx86compiler7150.dll', (('.text', 1610612768, 8464234, 4096, 8464384, 1024), ('.rdata', 1073741888, 1129864, 8470528, 1129984, 8465408), ('.data', 3221225536, 132800, 9601024, 79872, 9595392), ('.rsrc', 1073741888, 1552, 9736192, 2048, 9675264), ('.reloc', 1107296320, 298024, 9740288, 298496, 9677312))), ('qchdcpumd7150.dll', (('.text', 1610612768, 33804, 4096, 34304, 1024), ('.rdata', 1073741888, 11106, 40960, 11264, 35328), ('.data', 3221225536, 3368, 53248, 2048, 46592), ('.pdata', 1073741888, 1112, 57344, 1536, 48640), ('.rsrc', 1073741888, 1624, 61440, 2048, 50176), ('.reloc', 1107296320, 284, 65536, 512, 52224))), ('qcvidencarm64xmfth2647150.dll', (('.text', 1610612768, 876562, 4096, 877056, 1024), ('.hexpthk', 1610612768, 80, 884736, 512, 878080), ('.rdata', 1073741888, 95160, 888832, 95232, 878592), ('.data', 3221225536, 5648, 987136, 2048, 973824), ('.pdata', 1073741888, 15124, 995328, 15360, 975872), ('.a64xrm', 1073741888, 48, 1011712, 512, 991232), ('.rsrc', 1073741888, 1512, 1015808, 1536, 991744), ('.reloc', 1107296320, 4888, 1019904, 5120, 993280))), ('qcvidencarm64xmfthevc7150.dll', (('.text', 1610612768, 876562, 4096, 877056, 1024), ('.hexpthk', 1610612768, 80, 884736, 512, 878080), ('.rdata', 1073741888, 95160, 888832, 95232, 878592), ('.data', 3221225536, 5648, 987136, 2048, 973824), ('.pdata', 1073741888, 15124, 995328, 15360, 975872), ('.a64xrm', 1073741888, 48, 1011712, 512, 991232), ('.rsrc', 1073741888, 1512, 1015808, 1536, 991744), ('.reloc', 1107296320, 4888, 1019904, 5120, 993280))), ('qcvidencarm64xum7150.dll', (('.text', 1610612768, 147474, 4096, 147968, 1024), ('.hexpthk', 1610612768, 32, 155648, 512, 148992), ('.rdata', 1073741888, 25056, 159744, 25088, 149504), ('.data', 3221225536, 3496, 188416, 512, 174592), ('.pdata', 1073741888, 3444, 192512, 3584, 175104), ('.a64xrm', 1073741888, 24, 196608, 512, 178688), ('.rsrc', 1073741888, 1520, 200704, 1536, 179200), ('.reloc', 1107296320, 1380, 204800, 1536, 180736))), ('qcvidencmfth2647150.dll', (('.text', 1610612768, 305012, 4096, 305152, 1024), ('.rdata', 1073741888, 53300, 311296, 53760, 306176), ('.data', 3221225536, 1800, 368640, 1024, 359936), ('.pdata', 1073741888, 6312, 372736, 6656, 360960), ('.rsrc', 1073741888, 1488, 380928, 1536, 367616), ('.reloc', 1107296320, 15148, 385024, 15360, 369152))), ('qcvidencmfthevc7150.dll', (('.text', 1610612768, 305076, 4096, 305152, 1024), ('.rdata', 1073741888, 53300, 311296, 53760, 306176), ('.data', 3221225536, 1800, 368640, 1024, 359936), ('.pdata', 1073741888, 6312, 372736, 6656, 360960), ('.rsrc', 1073741888, 1488, 380928, 1536, 367616), ('.reloc', 1107296320, 15160, 385024, 15360, 369152))), ('qcvidencum7150.dll', (('.text', 1610612768, 50604, 4096, 50688, 1024), ('.rdata', 1073741888, 11760, 57344, 11776, 51712), ('.data', 3221225536, 828, 69632, 512, 63488), ('.pdata', 1073741888, 1376, 73728, 1536, 64000), ('.rsrc', 1073741888, 1504, 77824, 1536, 65536), ('.reloc', 1107296320, 2156, 81920, 2560, 67072))), ('qcvidencx86mfth2647150.dll', (('.text', 1610612768, 347504, 4096, 347648, 1024), ('.rdata', 1073741888, 50498, 352256, 50688, 348672), ('.data', 3221225536, 3656, 405504, 2560, 399360), ('.rsrc', 1073741888, 1504, 409600, 1536, 401920), ('.reloc', 1107296320, 25660, 413696, 26112, 403456))), ('qcvidencx86mfthevc7150.dll', (('.text', 1610612768, 347632, 4096, 347648, 1024), ('.rdata', 1073741888, 50498, 352256, 50688, 348672), ('.data', 3221225536, 3656, 405504, 2560, 399360), ('.rsrc', 1073741888, 1504, 409600, 1536, 401920), ('.reloc', 1107296320, 25636, 413696, 26112, 403456))), ('qcvidencx86um7150.dll', (('.text', 1610612768, 58622, 4096, 58880, 1024), ('.rdata', 1073741888, 11238, 65536, 11264, 59904), ('.data', 3221225536, 1372, 77824, 512, 71168), ('.rsrc', 1073741888, 1512, 81920, 1536, 71680), ('.reloc', 1107296320, 4436, 86016, 4608, 73216))), ('qcsmmu7150.sys', (('.text', 1744830496, 435580, 4096, 435712, 1024), ('.rdata', 1207959616, 12808, 442368, 13312, 436736), ('.data', 3355443264, 12584, 458752, 11776, 450048), ('.pdata', 1207959616, 4152, 475136, 4608, 461824), ('PAGE', 1610612768, 2764, 483328, 3072, 466432), ('INIT', 1644167200, 2326, 487424, 2560, 469504), ('.rsrc', 1107296320, 1032, 491520, 1536, 472064), ('.reloc', 1107296320, 296, 495616, 512, 473600))), ('qcsmmuti7150.sys', (('.text', 1744830496, 434292, 4096, 434688, 1024), ('.rdata', 1207959616, 12796, 442368, 12800, 435712), ('.data', 3355443264, 12584, 458752, 11776, 448512), ('.pdata', 1207959616, 4144, 475136, 4608, 460288), ('PAGE', 1610612768, 2764, 483328, 3072, 464896), ('INIT', 1644167200, 2352, 487424, 2560, 467968), ('.rsrc', 1107296320, 1032, 491520, 1536, 470528), ('.reloc', 1107296320, 296, 495616, 512, 472064))))
KSEC2_EXPECT = (('', ((1610612768, 1),)), ('.a64xrm', ((1073741888, 7),)), ('.data', ((3221225536, 26), (3355443264, 3))), ('.hexpthk', ((1610612768, 11),)), ('.pdata', ((1073741888, 19), (1207959616, 3))), ('.rdata', ((1073741888, 26), (1207959616, 3))), ('.reloc', ((1107296320, 29),)), ('.rsrc', ((1073741888, 26), (1107296320, 2), (1207959616, 1))), ('.text', ((1610612768, 26), (1744830496, 3))), ('DxKmdAto', ((1744830496, 1),)), ('INIT', ((1644167200, 3),)), ('PAGE', ((1610612768, 3),)), ('PAGEDATA', ((1073741888, 1),)), ('__os_wow', ((1610612768, 3),)), ('_os_wowa', ((1610612768, 1),)), ('r', ((1610612768, 2),)), ('u', ((1610612768, 1),)), ('u8u', ((1610612768, 1),)), ('uu', ((1610612768, 4),)), ('uuu', ((1610612768, 4),)), ('uuuu', ((1610612768, 3),)), ('uuuuu', ((1610612768, 4),)), ('uuuuuuu', ((1610612768, 1),)))
KSEC3_EXPECT = ((('qcdx11arm32um7150.dll', 'qcdx12arm32um7185.dll', 'qcdxarm32compiler7150.dll', 'qcdxsdarm32.dll', 'qchdcpumd7150.dll', 'qcvidencmfth2647150.dll', 'qcvidencmfthevc7150.dll', 'qcvidencum7150.dll'), (('.text', 1610612768), ('.rdata', 1073741888), ('.data', 3221225536), ('.pdata', 1073741888), ('.rsrc', 1073741888), ('.reloc', 1107296320))), (('qcdx11arm64xum7150.dll', 'qcdx12arm64xum7150.dll', 'qcdxarm64xcompiler7150.dll', 'qcdxsdarm64x.dll', 'qcvidencarm64xmfth2647150.dll', 'qcvidencarm64xmfthevc7150.dll', 'qcvidencarm64xum7150.dll'), (('.text', 1610612768), ('.hexpthk', 1610612768), ('.rdata', 1073741888), ('.data', 3221225536), ('.pdata', 1073741888), ('.a64xrm', 1073741888), ('.rsrc', 1073741888), ('.reloc', 1107296320))), (('qcdx11chpeum7150.dll',), (('.text', 1610612768), ('__os_wow', 1610612768), ('uuuuu', 1610612768), ('r', 1610612768), ('uu', 1610612768), ('uuu', 1610612768), ('uuuu', 1610612768), ('.hexpthk', 1610612768), ('.rdata', 1073741888), ('.data', 3221225536), ('.pdata', 1073741888), ('.rsrc', 1073741888), ('.reloc', 1107296320))), (('qcdx11x86um7150.dll', 'qcdx12x86um7150.dll', 'qcdxsdx86.dll', 'qcdxx86compiler7150.dll', 'qcvidencx86mfth2647150.dll', 'qcvidencx86mfthevc7150.dll', 'qcvidencx86um7150.dll'), (('.text', 1610612768), ('.rdata', 1073741888), ('.data', 3221225536), ('.rsrc', 1073741888), ('.reloc', 1107296320))), (('qcdx12chpeum7150.dll',), (('.text', 1610612768), ('__os_wow', 1610612768), ('uuuuu', 1610612768), ('r', 1610612768), ('uu', 1610612768), ('uuu', 1610612768), ('uuuu', 1610612768), ('u8u', 1610612768), ('.hexpthk', 1610612768), ('.rdata', 1073741888), ('.data', 3221225536), ('.pdata', 1073741888), ('.rsrc', 1073741888), ('.reloc', 1107296320))), (('qcdxchpecompiler7150.dll',), (('.text', 1610612768), ('', 1610612768), ('_os_wowa', 1610612768), ('__os_wow', 1610612768), ('u', 1610612768), ('uu', 1610612768), ('uuuu', 1610612768), ('uuu', 1610612768), ('uuuuu', 1610612768), ('.hexpthk', 1610612768), ('.rdata', 1073741888), ('.data', 3221225536), ('.pdata', 1073741888), ('.rsrc', 1073741888), ('.reloc', 1107296320))), (('qcdxkm7150.sys',), (('DxKmdAto', 1744830496), ('.text', 1744830496), ('.rdata', 1207959616), ('.data', 3355443264), ('.pdata', 1207959616), ('PAGE', 1610612768), ('PAGEDATA', 1073741888), ('INIT', 1644167200), ('.rsrc', 1207959616), ('.reloc', 1107296320))), (('qcdxsdchpe.dll',), (('.text', 1610612768), ('uuuuuuu', 1610612768), ('uuu', 1610612768), ('uuuuu', 1610612768), ('uu', 1610612768), ('.hexpthk', 1610612768), ('.rdata', 1073741888), ('.data', 3221225536), ('.pdata', 1073741888), ('.rsrc', 1073741888), ('.reloc', 1107296320))), (('qcsmmu7150.sys', 'qcsmmuti7150.sys'), (('.text', 1744830496), ('.rdata', 1207959616), ('.data', 3355443264), ('.pdata', 1207959616), ('PAGE', 1610612768), ('INIT', 1644167200), ('.rsrc', 1107296320), ('.reloc', 1107296320))))
KSEC4_EXPECT = (('qcdx11arm32um7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdx11arm64xum7150.dll', (('.text', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.a64xrm', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdx11chpeum7150.dll', (('.text', False, True, True), ('__os_wow', False, True, True), ('uuuuu', False, True, True), ('r', False, True, True), ('uu', False, True, True), ('uuu', False, True, True), ('uuuu', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdx11x86um7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdx12arm32um7185.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdx12arm64xum7150.dll', (('.text', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.a64xrm', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdx12chpeum7150.dll', (('.text', False, True, True), ('__os_wow', False, True, True), ('uuuuu', False, True, True), ('r', False, True, True), ('uu', False, True, True), ('uuu', False, True, True), ('uuuu', False, True, True), ('u8u', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdx12x86um7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxarm32compiler7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxarm64xcompiler7150.dll', (('.text', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.a64xrm', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxchpecompiler7150.dll', (('.text', False, True, True), ('', False, True, True), ('_os_wowa', False, True, True), ('__os_wow', False, True, True), ('u', False, True, True), ('uu', False, True, True), ('uuuu', False, True, True), ('uuu', False, True, True), ('uuuuu', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxkm7150.sys', (('DxKmdAto', False, True, True), ('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('PAGE', False, True, True), ('PAGEDATA', False, True, True), ('INIT', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxsdarm32.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxsdarm64x.dll', (('.text', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.a64xrm', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxsdchpe.dll', (('.text', False, True, True), ('uuuuuuu', False, True, True), ('uuu', False, True, True), ('uuuuu', False, True, True), ('uu', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxsdx86.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcdxx86compiler7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qchdcpumd7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencarm64xmfth2647150.dll', (('.text', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.a64xrm', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencarm64xmfthevc7150.dll', (('.text', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.a64xrm', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencarm64xum7150.dll', (('.text', False, True, True), ('.hexpthk', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.a64xrm', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencmfth2647150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencmfthevc7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencum7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencx86mfth2647150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencx86mfthevc7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcvidencx86um7150.dll', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcsmmu7150.sys', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('PAGE', False, True, True), ('INIT', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))), ('qcsmmuti7150.sys', (('.text', False, True, True), ('.rdata', False, True, True), ('.data', False, True, True), ('.pdata', False, True, True), ('PAGE', False, True, True), ('INIT', False, True, True), ('.rsrc', False, True, True), ('.reloc', False, True, True))))
SEED_OFF = 229707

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
        # ---- task1: per-PE section (name, chars) rows verbatim ----
        DXDIR297 = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
        SDIR297 = ROOT / "vendor/drivers/Drivers/SOC/SMMU"
        pefiles297 = tuple(sorted((DXDIR297 / n297) for n297 in [p297.name for p297 in DXDIR297.iterdir() if p297.suffix.lower() in (".sys", ".dll")])) + tuple(sorted((SDIR297 / n297) for n297 in [p297.name for p297 in SDIR297.iterdir() if p297.suffix.lower() == ".sys"]))
        def secs297(b297):
            e297 = struct.unpack_from("<I", b297, 0x3C)[0]
            nsec297 = struct.unpack_from("<H", b297, e297 + 6)[0]
            optsz297 = struct.unpack_from("<H", b297, e297 + 20)[0]
            so297 = e297 + 24 + optsz297
            out297 = []
            for i297 in range(nsec297):
                nm297 = b297[so297 + i297 * 40:so297 + i297 * 40 + 8].rstrip(bytes([0])).decode("ascii", "replace")
                vs297, va297, rawsz297, rawptr297 = struct.unpack_from("<IIII", b297, so297 + i297 * 40 + 8)
                ch297, = struct.unpack_from("<I", b297, so297 + i297 * 40 + 36)
                out297.append((nm297, ch297, vs297, va297, rawsz297, rawptr297))
            return tuple(out297)
        rows297 = tuple((p297.name, secs297(p297.read_bytes())) for p297 in pefiles297)
        ksec1_297 = rows297
        print(f"KSEC1 n={len(rows297)}")
        print("KSEC1-VERDICT plainly: per-PE section rows (name, characteristics, vsize, vaddr, rawsize, rawptr) for all 29 driver PEs (27 DXKM + 2 SMMU .sys, lane287 file order) pinned verbatim; CHPE x86-hybrid PEs carry __os_wow/u* metadata section names and KMD carries DxKmdAto/PAGE/PAGEDATA/INIT as generated")
        ck(ksec1_297 == KSEC1_EXPECT, "PE section rows verbatim")
        # ---- task2: name -> chars census ----
        census297 = {}
        for _, secs_r297 in rows297:
            for nm297, ch297, _, _, _, _ in secs_r297:
                census297.setdefault(nm297, Counter())[ch297] += 1
        ksec2_297 = tuple(sorted((nm297, tuple(sorted(c297.items()))) for nm297, c297 in census297.items()))
        print(f"KSEC2 names={len(ksec2_297)}")
        print("KSEC2-VERDICT plainly: section-name to characteristics census as generated (standard .text/.rdata/.data/.pdata/.rsrc/.reloc split by machine class: DLLs read+execute/read-only chars vs .sys writable data chars; unique names like DxKmdAto x1, .hexpthk x11, .a64xrm x7 ARM64EC-only) - chars pinned as raw ints, flag-name glosses are PE-convention labels not asserted semantics")
        ck(ksec2_297 == KSEC2_EXPECT, "section chars census verbatim")
        # ---- task3: shape census by (name, chars) sequence ----
        shapes297 = {}
        for fname297, secs_r297 in rows297:
            key297 = tuple((nm297, ch297) for nm297, ch297, _, _, _, _ in secs_r297)
            shapes297.setdefault(key297, []).append(fname297)
        ksec3_297 = tuple(sorted((tuple(sorted(m297)), k297) for k297, m297 in shapes297.items()))
        print(f"KSEC3 shapes={len(ksec3_297)}")
        print("KSEC3-VERDICT plainly: distinct (name,chars) section-layout shapes with member filenames as generated (9 shapes expected from probe: arm32/x86-plain, arm64ec, chpe-hybrid variants, .sys kernel layout, both SMMU .sys sharing one shape) - layout family pinned per file")
        ck(ksec3_297 == KSEC3_EXPECT, "section shape census verbatim")
        # ---- task4: alignment / empty-raw census ----
        def align297(v297, m297):
            return v297 % m297 == 0
        ksec4_297 = tuple((fname297, tuple((nm297, rawsz297 == 0, align297(rawptr297, 512), align297(va297, 4096)) for nm297, _, _, va297, rawsz297, rawptr297 in secs_r297)) for fname297, secs_r297 in rows297)
        n_empty297 = sum(1 for _, s297 in ksec4_297 for _, emp297, _, _ in s297 if emp297)
        n_rawmis297 = sum(1 for _, s297 in ksec4_297 for _, _, ok297, _ in s297 if not ok297)
        n_vamis297 = sum(1 for _, s297 in ksec4_297 for _, _, _, ok297 in s297 if not ok297)
        print(f"KSEC4 empty_raw={n_empty297} rawptr512_mis={n_rawmis297} va4096_mis={n_vamis297}")
        print("KSEC4-VERDICT plainly: per-section empty-raw flag + rawptr 512-alignment + vaddr 4096-alignment booleans pinned verbatim with totals as generated; alignment moduli are observed PE-parser conventions (file-alignment/section-alignment fields from lane292 opt headers), mismatches pinned plainly if any")
        ck(ksec4_297 == KSEC4_EXPECT, "section alignment census verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} pes={len(rows297)} "
              f"shapes={len(ksec3_297)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and ksec1_297 == KSEC1_EXPECT and ksec3_297 == KSEC3_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD297)
        print(f"FUZZ-START Random(0xD297)=Random({0xD297}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD297)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD297)")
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
