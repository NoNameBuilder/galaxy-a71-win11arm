#!/usr/bin/env python3
"""DISPLAYLANE274 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

qcdx7150.inf AddReg/SignatureAttributes/Components census (post-261).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane273.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). INF decoded UTF-16
read-only; DisplayDxe PE census regenerated in scratch copy.
No INF edit this lane (7180 absent from text; AddReg/Signature bodies
already consistent).
Task1 method: section order + non-comment body line counts (31 secs).
Task2 method: three AddReg bodies verbatim + per-install AddReg refs.
Task3 method: SignatureAttributes/PTrust bodies + named-file existence.
Task4 method: Components/QDCMlib bodies + 7180/7150 token counts.
Task5 fuzz: Random(0xD274) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229334 (fourth
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane274/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane274"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE274-KREG1"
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
KREG1_EXPECT = (('Version', 7), ('DestinationDirs', 5), ('SourceDisksNames', 1), ('SourceDisksFiles', 29), ('SignatureAttributes', 16), ('SignatureAttributes.PETrust', 1), ('Manufacturer', 1), ('QC.NTARM64', 8), ('QCDX_Inst.NT', 4), ('QCDX_Inst_CLS_8180.NT', 4), ('QCDX_Inst_MTP_8180.NT', 4), ('QCDX_Inst_CLS_7150.NT', 4), ('QCDX_Inst_IDP_7150.NT', 4), ('QCDX_MftRegistration', 79), ('WDTFSOCDeviceCategory', 1), ('QCDX_Inst.NT.Services', 1), ('QCDX_Inst_CLS_8180.NT.Services', 1), ('QCDX_Inst_MTP_8180.NT.Services', 1), ('QCDX_Inst_CLS_7150.NT.Services', 1), ('QCDX_Inst_IDP_7150.NT.Services', 1), ('QCDX_Service', 5), ('QCDX_Inst.NT.Components', 1), ('QDCMlib_Inst', 1), ('QCDX_SoftwareDeviceSettings', 10), ('QCDX_PanelcfgOverrides', 2), ('QCDX.Files.NTarm_13', 13), ('QCDX.Files.NTarm_11', 4), ('QCDX.Files.NTarm_10', 7), ('QCDX.Files.NTarm_10_2', 1), ('QCDX.Files.NTarm_10_3', 4), ('Strings', 25))
KREG2_EXPECT = ((('QCDX_SoftwareDeviceSettings', ('HKR,, InstalledDisplayDrivers,     %REG_MULTI_SZ%, qcdx11arm64xum7150,    qcdx11arm64xum7150,          qcdx11arm64xum7150,          qcdx12arm64xum7150', 'HKR,, VgaCompatible,               %REG_DWORD%,    0', 'HKR,, UserModeDriverName,          %REG_MULTI_SZ%, <>,                    %13%\\qcdx11arm64xum7150.dll, %13%\\qcdx11arm64xum7150.dll, %13%\\qcdx12arm64xum7150.dll', 'HKR,, UserModeDriverNameWow,       %REG_MULTI_SZ%, <>,                    qcdx11x86um7150.dll,         qcdx11x86um7150.dll,         qcdx12x86um7150.dll', 'HKR,, UserModeDriverNameWow2,      %REG_MULTI_SZ%, <>,                    %13%\\qcdx11arm32um7150.dll,  %13%\\qcdx11arm32um7150.dll,  %13%\\qcdx12arm32um7185.dll', 'HKR,, UserModeDriverNameX64,       %REG_MULTI_SZ%, ""', 'HKR,, ContentProtectionDriverName, %REG_SZ%,       qchdcpumd7150.dll', 'HKR,, GpuStatisticsDriverName,     %REG_SZ%,       %13%\\qcdxsdarm64x.dll', 'HKR,, GpuStatisticsDriverNameWow,  %REG_SZ%,       qcdxsdx86.dll', 'HKR,, GpuStatisticsDriverNameWow2, %REG_SZ%,       %13%\\qcdxsdarm32.dll')), ('QCDX_MftRegistration', ('HKLM, SOFTWARE\\Classes\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1},,,                                                                                                   %QC_ENCODE_H264%', 'HKLM, SOFTWARE\\Classes\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,,                                                                    %REG_EXPAND_SZ%, "%13%\\qcvidencarm64xmfth2647150.dll"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     ThreadingModel,,                 "Both"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     Error,,                          "1"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     HIGH,,                           "0"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     MED,,                            "0"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     LOW,,                            "0"', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,,,                                                                                %QC_ENCODE_H264%', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 InputTypes,     %REG_BINARY%,    76,                                   69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 4e, 56, 31, 32, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 OutputTypes,    %REG_BINARY%,    76,                                   69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 48, 32, 36, 34, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 76, 69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, dd, e9, 0c, 5d, 17, 98, da, 49, bd, fd, f5, f5, b9, 8f, 18, a6', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 Attributes,     %REG_BINARY%,    41,                                   46, 4d, 49, 0c, 00, 00, 00, c8, 4f, 6b, 20, f9, fc, 51, 4c, af, e3, 97, 64, 36, 9e, 33, a0, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, ac, 66, b8, 2f, 78, b0, 42, 49, ab, 6c, 00, 3d, 05, cd, a6, 74, 1f, 00, 00, 00, 00, 00, 00, 00, 2c, 00, 00, 00, 88, 01, 00, 00, cc, b0, ec, 3a, 5b, 03, cc, 4b, 81, 85, 2b, 8d, 55, 1e, f3, af, 1f, 00, 00, 00, 00, 00, 00, 00, 12, 00, 00, 00, b4, 01, 00, 00, b1, c9, 76, 42, 9d, 75, f3, 4b, 9c, d0, 0d, 72, 3d, 13, 8f, 96, 11, 10, 00, 00, 00, 00, 00, 00, 02, 00, 00, 00, c6, 01, 00, 00, 11, 6a, 47, 53, 13, 3f, fb, 49, ac, 42, ee, 27, 33, c9, 67, 41, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 2b, c4, 21, 68, a4, 65, 82, 4e, 99, bc, 9a, 88, 20, 5e, cd, 0c, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, c8, 01, 00, 00, 15, cb, a7, 88, 07, 7b, 34, 4a, 91, 28, e6, 4c, 67, 03, c4, d3, 13, 00, 00, 00, 00, 00, 00, 00, 07, 00, 00, 00, 00, 00, 00, 00, f3, 8c, ae, 8e, 4f, a4, 06, 43, ba, 5c, bf, 5d, da, 24, 28, 18, 11, 10, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, d8, 01, 00, 00, 49, ba, ab, ce, 6d, 50, 57, 47, a6, ff, 66, c1, 84, 98, 7e, 4e, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, d9, 01, 00, 00, 6b, 6d, 66, e5, 22, 34, b6, 4e, a4, 21, da, 7d, b1, f8, e2, 07, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 93, 90, 4b, f3, e0, 05, 16, 4b, 99, 3d, 3e, 2a, 2c, de, 6a, d3, 15, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 8f, 03, 5d, 07, 9a, 69, 1a, f8, 9a, 64, 7d, 49, 8c, 73, 29, f8, fe, d6, ad, 7a, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 51, 00, 43, 00, 20, 00, 48, 00, 32, 00, 36, 00, 34, 00, 20, 00, 45, 00, 6e, 00, 63, 00, 6f, 00, 64, 00, 65, 00, 20, 00, 48, 00, 57, 00, 2d, 00, 4d, 00, 46, 00, 54, 00, 00, 00, 56, 00, 45, 00, 4e, 00, 5f, 00, 51, 00, 43, 00, 4f, 00, 4d, 00, 00, 00, 76, 69, 16, ee, 90, 77, e3, 08, 6d, 42, aa, da, f9, 67, 74, 30, 8e, a1, 76, 7d, ac, 9e, f7, 45, e5, 87, 43, bd, ee, d6, 47, d7, bd, e4, 2a', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 MFTFlags,       %REG_DWORD%,     00000004', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\Categories\\f79eac7d-e545-4387-bdee-d647d7bde42a\\7790ee16-08e3-426d-aada-f96774308ea1,,,', 'HKLM, SOFTWARE\\Classes\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D},,,                                                                                                   %QC_ENCODE_HEVC%', 'HKLM, SOFTWARE\\Classes\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,,                                                                    %REG_EXPAND_SZ%, "%13%\\qcvidencarm64xmfthevc7150.dll"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     ThreadingModel,,                 "Both"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     Error,,                          "1"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     HIGH,,                           "0"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     MED,,                            "0"', 'HKLM, SOFTWARE\\Classes\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     LOW,,                            "0"', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,,,                                                                                %QC_ENCODE_HEVC%', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 InputTypes,     %REG_BINARY%,    76,                                   69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 4e, 56, 31, 32, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 OutputTypes,    %REG_BINARY%,    76,                                   69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 48, 45, 56, 43, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 76, 69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, e6, 0f, fe, 3c, c4, 05, dc, 47, 9d, 70, 4b, db, 29, 59, 72, 0f', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 Attributes,     %REG_BINARY%,    41,                                   46, 4d, 49, 0c, 00, 00, 00, c8, 4f, 6b, 20, f9, fc, 51, 4c, af, e3, 97, 64, 36, 9e, 33, a0, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, ac, 66, b8, 2f, 78, b0, 42, 49, ab, 6c, 00, 3d, 05, cd, a6, 74, 1f, 00, 00, 00, 00, 00, 00, 00, 2c, 00, 00, 00, 88, 01, 00, 00, cc, b0, ec, 3a, 5b, 03, cc, 4b, 81, 85, 2b, 8d, 55, 1e, f3, af, 1f, 00, 00, 00, 00, 00, 00, 00, 12, 00, 00, 00, b4, 01, 00, 00, b1, c9, 76, 42, 9d, 75, f3, 4b, 9c, d0, 0d, 72, 3d, 13, 8f, 96, 11, 10, 00, 00, 00, 00, 00, 00, 02, 00, 00, 00, c6, 01, 00, 00, 11, 6a, 47, 53, 13, 3f, fb, 49, ac, 42, ee, 27, 33, c9, 67, 41, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 2b, c4, 21, 68, a4, 65, 82, 4e, 99, bc, 9a, 88, 20, 5e, cd, 0c, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, c8, 01, 00, 00, 15, cb, a7, 88, 07, 7b, 34, 4a, 91, 28, e6, 4c, 67, 03, c4, d3, 13, 00, 00, 00, 00, 00, 00, 00, 07, 00, 00, 00, 00, 00, 00, 00, f3, 8c, ae, 8e, 4f, a4, 06, 43, ba, 5c, bf, 5d, da, 24, 28, 18, 11, 10, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, d8, 01, 00, 00, 49, ba, ab, ce, 6d, 50, 57, 47, a6, ff, 66, c1, 84, 98, 7e, 4e, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, d9, 01, 00, 00, 6b, 6d, 66, e5, 22, 34, b6, 4e, a4, 21, da, 7d, b1, f8, e2, 07, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 93, 90, 4b, f3, e0, 05, 16, 4b, 99, 3d, 3e, 2a, 2c, de, 6a, d3, 15, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 8f, 03, 5d, 07, 9a, 69, 1a, f8, 9a, 64, 7d, 49, 8c, 73, 29, f8, fe, d6, ad, 7a, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 51, 00, 43, 00, 20, 00, 48, 00, 45, 00, 56, 00, 43, 00, 20, 00, 45, 00, 6e, 00, 63, 00, 6f, 00, 64, 00, 65, 00, 20, 00, 48, 00, 57, 00, 2d, 00, 4d, 00, 46, 00, 54, 00, 00, 00, 56, 00, 45, 00, 4e, 00, 5f, 00, 51, 00, 43, 00, 4f, 00, 4d, 00, 00, 00, 76, 69, 75, fe, af, 5a, a4, 4e, 4c, 42, 89, e3, 4a, 1e, 3f, 9a, 57, 0d, 76, 7d, ac, 9e, f7, 45, e5, 87, 43, bd, ee, d6, 47, d7, bd, e4, 2a', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 MFTFlags,       %REG_DWORD%,     00000004', 'HKLM, SOFTWARE\\Classes\\MediaFoundation\\Transforms\\Categories\\f79eac7d-e545-4387-bdee-d647d7bde42a\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,,,', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1},,,                                                                                                   %QC_ENCODE_H264%', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,,                                                                    %REG_EXPAND_SZ%, "%13%\\qcvidencmfth2647150.dll"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     ThreadingModel,,                 "Both"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     Error,,                          "1"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     HIGH,,                           "0"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     MED,,                            "0"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     LOW,,                            "0"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,,,                                                                                %QC_ENCODE_H264%', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 InputTypes,     %REG_BINARY%,    76,                             69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 4e, 56, 31, 32, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 OutputTypes,    %REG_BINARY%,    76,                             69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 48, 32, 36, 34, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 76, 69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, dd, e9, 0c, 5d, 17, 98, da, 49, bd, fd, f5, f5, b9, 8f, 18, a6', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 Attributes,     %REG_BINARY%,    41,                             46, 4d, 49, 0c, 00, 00, 00, c8, 4f, 6b, 20, f9, fc, 51, 4c, af, e3, 97, 64, 36, 9e, 33, a0, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, ac, 66, b8, 2f, 78, b0, 42, 49, ab, 6c, 00, 3d, 05, cd, a6, 74, 1f, 00, 00, 00, 00, 00, 00, 00, 2c, 00, 00, 00, 88, 01, 00, 00, cc, b0, ec, 3a, 5b, 03, cc, 4b, 81, 85, 2b, 8d, 55, 1e, f3, af, 1f, 00, 00, 00, 00, 00, 00, 00, 12, 00, 00, 00, b4, 01, 00, 00, b1, c9, 76, 42, 9d, 75, f3, 4b, 9c, d0, 0d, 72, 3d, 13, 8f, 96, 11, 10, 00, 00, 00, 00, 00, 00, 02, 00, 00, 00, c6, 01, 00, 00, 11, 6a, 47, 53, 13, 3f, fb, 49, ac, 42, ee, 27, 33, c9, 67, 41, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 2b, c4, 21, 68, a4, 65, 82, 4e, 99, bc, 9a, 88, 20, 5e, cd, 0c, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, c8, 01, 00, 00, 15, cb, a7, 88, 07, 7b, 34, 4a, 91, 28, e6, 4c, 67, 03, c4, d3, 13, 00, 00, 00, 00, 00, 00, 00, 07, 00, 00, 00, 00, 00, 00, 00, f3, 8c, ae, 8e, 4f, a4, 06, 43, ba, 5c, bf, 5d, da, 24, 28, 18, 11, 10, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, d8, 01, 00, 00, 49, ba, ab, ce, 6d, 50, 57, 47, a6, ff, 66, c1, 84, 98, 7e, 4e, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, d9, 01, 00, 00, 6b, 6d, 66, e5, 22, 34, b6, 4e, a4, 21, da, 7d, b1, f8, e2, 07, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 93, 90, 4b, f3, e0, 05, 16, 4b, 99, 3d, 3e, 2a, 2c, de, 6a, d3, 15, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 8f, 03, 5d, 07, 9a, 69, 1a, f8, 9a, 64, 7d, 49, 8c, 73, 29, f8, fe, d6, ad, 7a, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 51, 00, 43, 00, 20, 00, 48, 00, 32, 00, 36, 00, 34, 00, 20, 00, 45, 00, 6e, 00, 63, 00, 6f, 00, 64, 00, 65, 00, 20, 00, 48, 00, 57, 00, 2d, 00, 4d, 00, 46, 00, 54, 00, 00, 00, 56, 00, 45, 00, 4e, 00, 5f, 00, 51, 00, 43, 00, 4f, 00, 4d, 00, 00, 00, 76, 69, 16, ee, 90, 77, e3, 08, 6d, 42, aa, da, f9, 67, 74, 30, 8e, a1, 76, 7d, ac, 9e, f7, 45, e5, 87, 43, bd, ee, d6, 47, d7, bd, e4, 2a', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 MFTFlags,       %REG_DWORD%,     00000004', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\Categories\\f79eac7d-e545-4387-bdee-d647d7bde42a\\7790ee16-08e3-426d-aada-f96774308ea1,,,', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D},,,                                                                                                   %QC_ENCODE_HEVC%', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,,                                                                    %REG_EXPAND_SZ%, "%13%\\qcvidencmfthevc7150.dll"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     ThreadingModel,,                 "Both"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     Error,,                          "1"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     HIGH,,                           "0"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     MED,,                            "0"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     LOW,,                            "0"', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,,,                                                                                %QC_ENCODE_HEVC%', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 InputTypes,     %REG_BINARY%,    76,                             69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 4e, 56, 31, 32, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 OutputTypes,    %REG_BINARY%,    76,                             69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 48, 45, 56, 43, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 76, 69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, e6, 0f, fe, 3c, c4, 05, dc, 47, 9d, 70, 4b, db, 29, 59, 72, 0f', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 Attributes,     %REG_BINARY%,    41,                             46, 4d, 49, 0c, 00, 00, 00, c8, 4f, 6b, 20, f9, fc, 51, 4c, af, e3, 97, 64, 36, 9e, 33, a0, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, ac, 66, b8, 2f, 78, b0, 42, 49, ab, 6c, 00, 3d, 05, cd, a6, 74, 1f, 00, 00, 00, 00, 00, 00, 00, 2c, 00, 00, 00, 88, 01, 00, 00, cc, b0, ec, 3a, 5b, 03, cc, 4b, 81, 85, 2b, 8d, 55, 1e, f3, af, 1f, 00, 00, 00, 00, 00, 00, 00, 12, 00, 00, 00, b4, 01, 00, 00, b1, c9, 76, 42, 9d, 75, f3, 4b, 9c, d0, 0d, 72, 3d, 13, 8f, 96, 11, 10, 00, 00, 00, 00, 00, 00, 02, 00, 00, 00, c6, 01, 00, 00, 11, 6a, 47, 53, 13, 3f, fb, 49, ac, 42, ee, 27, 33, c9, 67, 41, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 2b, c4, 21, 68, a4, 65, 82, 4e, 99, bc, 9a, 88, 20, 5e, cd, 0c, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, c8, 01, 00, 00, 15, cb, a7, 88, 07, 7b, 34, 4a, 91, 28, e6, 4c, 67, 03, c4, d3, 13, 00, 00, 00, 00, 00, 00, 00, 07, 00, 00, 00, 00, 00, 00, 00, f3, 8c, ae, 8e, 4f, a4, 06, 43, ba, 5c, bf, 5d, da, 24, 28, 18, 11, 10, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, d8, 01, 00, 00, 49, ba, ab, ce, 6d, 50, 57, 47, a6, ff, 66, c1, 84, 98, 7e, 4e, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, d9, 01, 00, 00, 6b, 6d, 66, e5, 22, 34, b6, 4e, a4, 21, da, 7d, b1, f8, e2, 07, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 93, 90, 4b, f3, e0, 05, 16, 4b, 99, 3d, 3e, 2a, 2c, de, 6a, d3, 15, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 8f, 03, 5d, 07, 9a, 69, 1a, f8, 9a, 64, 7d, 49, 8c, 73, 29, f8, fe, d6, ad, 7a, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 51, 00, 43, 00, 20, 00, 48, 00, 45, 00, 56, 00, 43, 00, 20, 00, 45, 00, 6e, 00, 63, 00, 6f, 00, 64, 00, 65, 00, 20, 00, 48, 00, 57, 00, 2d, 00, 4d, 00, 46, 00, 54, 00, 00, 00, 56, 00, 45, 00, 4e, 00, 5f, 00, 51, 00, 43, 00, 4f, 00, 4d, 00, 00, 00, 76, 69, 75, fe, af, 5a, a4, 4e, 4c, 42, 89, e3, 4a, 1e, 3f, 9a, 57, 0d, 76, 7d, ac, 9e, f7, 45, e5, 87, 43, bd, ee, d6, 47, d7, bd, e4, 2a', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 MFTFlags,       %REG_DWORD%,     00000004', 'HKLM, SOFTWARE\\Classes\\WowAA32Node\\MediaFoundation\\Transforms\\Categories\\f79eac7d-e545-4387-bdee-d647d7bde42a\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,,,', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1},,,                                                                                                   %QC_ENCODE_H264%', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,,                                                                    %REG_EXPAND_SZ%, "%%SystemRoot%%\\Syswow64\\qcvidencmfth2647150.dll"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     ThreadingModel,,                 "Both"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     Error,,                          "1"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     HIGH,,                           "0"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     MED,,                            "0"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{7790EE16-08E3-426d-AADA-F96774308EA1}\\InprocServer32,                                                     LOW,,                            "0"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,,,                                                                                %QC_ENCODE_H264%', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 InputTypes,     %REG_BINARY%,    76,                                                69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 4e, 56, 31, 32, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 OutputTypes,    %REG_BINARY%,    76,                                                69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 48, 32, 36, 34, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 76, 69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, dd, e9, 0c, 5d, 17, 98, da, 49, bd, fd, f5, f5, b9, 8f, 18, a6', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 Attributes,     %REG_BINARY%,    41,                                                46, 4d, 49, 0c, 00, 00, 00, c8, 4f, 6b, 20, f9, fc, 51, 4c, af, e3, 97, 64, 36, 9e, 33, a0, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, ac, 66, b8, 2f, 78, b0, 42, 49, ab, 6c, 00, 3d, 05, cd, a6, 74, 1f, 00, 00, 00, 00, 00, 00, 00, 2c, 00, 00, 00, 88, 01, 00, 00, cc, b0, ec, 3a, 5b, 03, cc, 4b, 81, 85, 2b, 8d, 55, 1e, f3, af, 1f, 00, 00, 00, 00, 00, 00, 00, 12, 00, 00, 00, b4, 01, 00, 00, b1, c9, 76, 42, 9d, 75, f3, 4b, 9c, d0, 0d, 72, 3d, 13, 8f, 96, 11, 10, 00, 00, 00, 00, 00, 00, 02, 00, 00, 00, c6, 01, 00, 00, 11, 6a, 47, 53, 13, 3f, fb, 49, ac, 42, ee, 27, 33, c9, 67, 41, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 2b, c4, 21, 68, a4, 65, 82, 4e, 99, bc, 9a, 88, 20, 5e, cd, 0c, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, c8, 01, 00, 00, 15, cb, a7, 88, 07, 7b, 34, 4a, 91, 28, e6, 4c, 67, 03, c4, d3, 13, 00, 00, 00, 00, 00, 00, 00, 07, 00, 00, 00, 00, 00, 00, 00, f3, 8c, ae, 8e, 4f, a4, 06, 43, ba, 5c, bf, 5d, da, 24, 28, 18, 11, 10, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, d8, 01, 00, 00, 49, ba, ab, ce, 6d, 50, 57, 47, a6, ff, 66, c1, 84, 98, 7e, 4e, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, d9, 01, 00, 00, 6b, 6d, 66, e5, 22, 34, b6, 4e, a4, 21, da, 7d, b1, f8, e2, 07, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 93, 90, 4b, f3, e0, 05, 16, 4b, 99, 3d, 3e, 2a, 2c, de, 6a, d3, 15, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 8f, 03, 5d, 07, 9a, 69, 1a, f8, 9a, 64, 7d, 49, 8c, 73, 29, f8, fe, d6, ad, 7a, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 51, 00, 43, 00, 20, 00, 48, 00, 32, 00, 36, 00, 34, 00, 20, 00, 45, 00, 6e, 00, 63, 00, 6f, 00, 64, 00, 65, 00, 20, 00, 48, 00, 57, 00, 2d, 00, 4d, 00, 46, 00, 54, 00, 00, 00, 56, 00, 45, 00, 4e, 00, 5f, 00, 51, 00, 43, 00, 4f, 00, 4d, 00, 00, 00, 76, 69, 16, ee, 90, 77, e3, 08, 6d, 42, aa, da, f9, 67, 74, 30, 8e, a1, 76, 7d, ac, 9e, f7, 45, e5, 87, 43, bd, ee, d6, 47, d7, bd, e4, 2a', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\7790ee16-08e3-426d-aada-f96774308ea1,                                                 MFTFlags,       %REG_DWORD%,     00000004', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\Categories\\f79eac7d-e545-4387-bdee-d647d7bde42a\\7790ee16-08e3-426d-aada-f96774308ea1,,,', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D},,,                                                                                                   %QC_ENCODE_HEVC%', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,,                                                                    %REG_EXPAND_SZ%, "%%SystemRoot%%\\Syswow64\\qcvidencmfthevc7150.dll"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     ThreadingModel,,                 "Both"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     Error,,                          "1"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     HIGH,,                           "0"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     MED,,                            "0"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\CLSID\\{5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D}\\InprocServer32,                                                     LOW,,                            "0"', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,,,                                                                                %QC_ENCODE_HEVC%', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 InputTypes,     %REG_BINARY%,    76,                                                69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 4e, 56, 31, 32, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 OutputTypes,    %REG_BINARY%,    76,                                                69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 48, 45, 56, 43, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, 76, 69, 64, 73, 00, 00, 10, 00, 80, 00, 00, aa, 00, 38, 9b, 71, e6, 0f, fe, 3c, c4, 05, dc, 47, 9d, 70, 4b, db, 29, 59, 72, 0f', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 Attributes,     %REG_BINARY%,    41,                                                46, 4d, 49, 0c, 00, 00, 00, c8, 4f, 6b, 20, f9, fc, 51, 4c, af, e3, 97, 64, 36, 9e, 33, a0, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, ac, 66, b8, 2f, 78, b0, 42, 49, ab, 6c, 00, 3d, 05, cd, a6, 74, 1f, 00, 00, 00, 00, 00, 00, 00, 2c, 00, 00, 00, 88, 01, 00, 00, cc, b0, ec, 3a, 5b, 03, cc, 4b, 81, 85, 2b, 8d, 55, 1e, f3, af, 1f, 00, 00, 00, 00, 00, 00, 00, 12, 00, 00, 00, b4, 01, 00, 00, b1, c9, 76, 42, 9d, 75, f3, 4b, 9c, d0, 0d, 72, 3d, 13, 8f, 96, 11, 10, 00, 00, 00, 00, 00, 00, 02, 00, 00, 00, c6, 01, 00, 00, 11, 6a, 47, 53, 13, 3f, fb, 49, ac, 42, ee, 27, 33, c9, 67, 41, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 2b, c4, 21, 68, a4, 65, 82, 4e, 99, bc, 9a, 88, 20, 5e, cd, 0c, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, c8, 01, 00, 00, 15, cb, a7, 88, 07, 7b, 34, 4a, 91, 28, e6, 4c, 67, 03, c4, d3, 13, 00, 00, 00, 00, 00, 00, 00, 07, 00, 00, 00, 00, 00, 00, 00, f3, 8c, ae, 8e, 4f, a4, 06, 43, ba, 5c, bf, 5d, da, 24, 28, 18, 11, 10, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, d8, 01, 00, 00, 49, ba, ab, ce, 6d, 50, 57, 47, a6, ff, 66, c1, 84, 98, 7e, 4e, 48, 00, 00, 00, 00, 00, 00, 00, 10, 00, 00, 00, d9, 01, 00, 00, 6b, 6d, 66, e5, 22, 34, b6, 4e, a4, 21, da, 7d, b1, f8, e2, 07, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 93, 90, 4b, f3, e0, 05, 16, 4b, 99, 3d, 3e, 2a, 2c, de, 6a, d3, 15, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 00, 8f, 03, 5d, 07, 9a, 69, 1a, f8, 9a, 64, 7d, 49, 8c, 73, 29, f8, fe, d6, ad, 7a, 13, 00, 00, 00, 00, 00, 00, 00, 01, 00, 00, 00, 00, 00, 00, 00, 51, 00, 43, 00, 20, 00, 48, 00, 45, 00, 56, 00, 43, 00, 20, 00, 45, 00, 6e, 00, 63, 00, 6f, 00, 64, 00, 65, 00, 20, 00, 48, 00, 57, 00, 2d, 00, 4d, 00, 46, 00, 54, 00, 00, 00, 56, 00, 45, 00, 4e, 00, 5f, 00, 51, 00, 43, 00, 4f, 00, 4d, 00, 00, 00, 76, 69, 75, fe, af, 5a, a4, 4e, 4c, 42, 89, e3, 4a, 1e, 3f, 9a, 57, 0d, 76, 7d, ac, 9e, f7, 45, e5, 87, 43, bd, ee, d6, 47, d7, bd, e4, 2a', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,                                                 MFTFlags,       %REG_DWORD%,     00000004', 'HKLM, SOFTWARE\\Classes\\Wow6432Node\\MediaFoundation\\Transforms\\Categories\\f79eac7d-e545-4387-bdee-d647d7bde42a\\5AAFFE75-4EA4-424C-89E3-4A1E3F9A570D,,,', 'HKLM, SOFTWARE\\Microsoft\\Windows Media Foundation\\Network, MiracastPreserveVideoEncoderMBRate, %REG_DWORD%, %MiracastPreserveVideoEncoderMBRateVal_7150%')), ('QCDX_PanelcfgOverrides', ('HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200', 'HKR, Miniport\\DISPLAY\\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970'))), ((114, 'QCDX_Inst', ('QCDX_SoftwareDeviceSettings', 'QCDX_MftRegistration')), (120, 'QCDX_Inst_CLS_8180', ('QCDX_SoftwareDeviceSettings', 'QCDX_MftRegistration', 'QCDX_PanelcfgOverrides')), (126, 'QCDX_Inst_MTP_8180', ('QCDX_SoftwareDeviceSettings', 'QCDX_MftRegistration', 'QCDX_PanelcfgOverrides')), (132, 'QCDX_Inst_CLS_7150', ('QCDX_SoftwareDeviceSettings', 'QCDX_MftRegistration', 'QCDX_PanelcfgOverrides')), (138, 'QCDX_Inst_IDP_7150', ('QCDX_SoftwareDeviceSettings', 'QCDX_MftRegistration', 'QCDX_PanelcfgOverrides'))))
KREG3_EXPECT = (('qcdx11arm64xum7150.dll = SignatureAttributes.PETrust', 'qcdx11arm32um7150.dll  = SignatureAttributes.PETrust', 'qcdx11x86um7150.dll    = SignatureAttributes.PETrust', 'qcdx11chpeum7150.dll   = SignatureAttributes.PETrust', 'qcdx12arm64xum7150.dll = SignatureAttributes.PETrust', 'qcdx12arm32um7185.dll  = SignatureAttributes.PETrust', 'qcdx12x86um7150.dll    = SignatureAttributes.PETrust', 'qcdx12chpeum7150.dll   = SignatureAttributes.PETrust', 'qcdxarm64xcompiler7150.dll = SignatureAttributes.PETrust', 'qcdxarm32compiler7150.dll  = SignatureAttributes.PETrust', 'qcdxx86compiler7150.dll    = SignatureAttributes.PETrust', 'qcdxchpecompiler7150.dll   = SignatureAttributes.PETrust', 'qcdxsdarm64x.dll = SignatureAttributes.PETrust', 'qcdxsdarm32.dll  = SignatureAttributes.PETrust', 'qcdxsdx86.dll    = SignatureAttributes.PETrust', 'qcdxsdchpe.dll   = SignatureAttributes.PETrust'), ('PETrust = true',), (('qcdx11arm64xum7150.dll', True), ('qcdx11arm32um7150.dll', True), ('qcdx11x86um7150.dll', True), ('qcdx11chpeum7150.dll', True), ('qcdx12arm64xum7150.dll', True), ('qcdx12arm32um7185.dll', True), ('qcdx12x86um7150.dll', True), ('qcdx12chpeum7150.dll', True), ('qcdxarm64xcompiler7150.dll', True), ('qcdxarm32compiler7150.dll', True), ('qcdxx86compiler7150.dll', True), ('qcdxchpecompiler7150.dll', True), ('qcdxsdarm64x.dll', True), ('qcdxsdarm32.dll', True), ('qcdxsdx86.dll', True), ('qcdxsdchpe.dll', True)))
KREG4_EXPECT = (('AddComponent = QDCMLibrary,, QDCMlib_Inst',), ('ComponentIDs = VEN_QCOM&DEV_143A&SWC_QDCM7150',), (0, 108))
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
        # ---- task1: INF section census (order + body sizes) ----
        INFP274 = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
        inf274 = INFP274.read_bytes().decode("utf-16")
        lines274 = inf274.splitlines()
        secs274 = {}
        order274 = []
        cur274 = None
        for i274, l274 in enumerate(lines274, 1):
            sm274 = re.match(r"\s*\[([^\]]+)\]", l274)
            if sm274:
                cur274 = sm274.group(1).strip()
                if cur274 not in secs274:
                    secs274[cur274] = []
                    order274.append(cur274)
                continue
            if cur274 is not None and l274.strip() and not l274.strip().startswith(";"):
                secs274[cur274].append(l274.strip())
        kreg1_274 = tuple((s274, len(secs274[s274])) for s274 in order274)
        print(f"KREG1 secs={kreg1_274}")
        print("KREG1-VERDICT plainly: post-lane261 INF section census in file order (31 sections with non-comment body line counts) as generated; Version/SourceDisks/SignatureAttributes/Manufacturer header block, five install sections, services/components/AddReg/files/strings tail")
        ck(kreg1_274 == KREG1_EXPECT, "INF section census verbatim")
        # ---- task2: AddReg bodies + per-install AddReg refs ----
        addreg_bodies274 = tuple((s274, tuple(secs274[s274])) for s274 in ["QCDX_SoftwareDeviceSettings", "QCDX_MftRegistration", "QCDX_PanelcfgOverrides"])
        instrefs274 = []
        cur274 = None
        instof274 = {"QCDX_Inst.NT": "QCDX_Inst", "QCDX_Inst_CLS_8180.NT": "QCDX_Inst_CLS_8180", "QCDX_Inst_MTP_8180.NT": "QCDX_Inst_MTP_8180", "QCDX_Inst_CLS_7150.NT": "QCDX_Inst_CLS_7150", "QCDX_Inst_IDP_7150.NT": "QCDX_Inst_IDP_7150"}
        for i274, l274 in enumerate(lines274, 1):
            sm274 = re.match(r"\s*\[([^\]]+)\]", l274)
            if sm274:
                cur274 = sm274.group(1).strip()
                continue
            if cur274 in instof274 and "AddReg" in l274:
                refs274 = tuple(x274.strip() for x274 in l274.split("=", 1)[1].split(","))
                instrefs274.append((i274, instof274[cur274], refs274))
        kreg2_274 = (addreg_bodies274, tuple(instrefs274))
        print(f"KREG2 instrefs={instrefs274}")
        for sname274, sbody274 in addreg_bodies274:
            print(f"KREG2 body {sname274} n={len(sbody274)} first={sbody274[0] if sbody274 else None} last={sbody274[-1] if sbody274 else None}")
        print("KREG2-VERDICT plainly: AddReg bodies pinned verbatim (SoftwareDeviceSettings 10, MftRegistration 79, PanelcfgOverrides 2 entries); base QCDX_Inst AddReg omits PanelcfgOverrides while the other four installs include it (lane261 matrix), all refs resolve to existing sections")
        ck(kreg2_274 == KREG2_EXPECT and all(r274 in secs274 for _, _, refs274b in [(a, b, c) for a, b, c in instrefs274] for r274 in refs274b), "AddReg bodies/refs verbatim")
        # ---- task3: SignatureAttributes bodies + file existence ----
        sig274 = tuple(secs274["SignatureAttributes"])
        petrust274 = tuple(secs274["SignatureAttributes.PETrust"])
        signames274 = tuple(l274.split("=", 1)[0].strip() for l274 in sig274)
        ixdir274 = INFP274.parent
        sigexist274 = tuple((n274, (ixdir274 / n274).exists()) for n274 in signames274)
        kreg3_274 = (sig274, petrust274, sigexist274)
        print(f"KREG3 sig={sig274} petrust={petrust274} exist={sigexist274}")
        print("KREG3-VERDICT plainly: SignatureAttributes lists exactly 16 PETrust files (DX11/DX12/compiler/sd groups of four, incl. the 7185-named DX12 ARM32 DLL) and every named file exists on disk; KMD/HDCP/videnc binaries are absent from the list as generated (PETrust applies to the listed UMDs only, observed plainly), PETrust section is the single PETrust=true line")
        ck(kreg3_274 == KREG3_EXPECT and all(e274 for _, e274 in sigexist274), "SignatureAttributes census verbatim")
        # ---- task4: Components bodies + 7180/7150 token census ----
        comp274 = tuple(secs274["QCDX_Inst.NT.Components"])
        qdcm274 = tuple(secs274["QDCMlib_Inst"])
        toks274 = (inf274.count("7180"), inf274.count("7150"))
        kreg4_274 = (comp274, qdcm274, toks274)
        print(f"KREG4 comp={comp274} qdcm={qdcm274} toks7180_7150={toks274}")
        print("KREG4-VERDICT plainly: QDCM component wiring pinned verbatim (only base QCDX_Inst carries .NT.Components -> QDCMlib_Inst ComponentIDs VEN_QCOM&DEV_143A&SWC_QDCM7150, per lane261 the SWC id has no binary hits and stays unpromoted); INF text itself contains zero '7180' and 108 '7150' occurrences - the 7150 rename is complete in text while binary InternalNames lag (lane272), no INF edit")
        ck(kreg4_274 == KREG4_EXPECT and toks274 == (0, 108), "Components bodies + token census verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} secs={len(kreg1_274)} "
              f"toks={toks274}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and kreg1_274 == KREG1_EXPECT and kreg2_274 == KREG2_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD274)
        print(f"FUZZ-START Random(0xD274)=Random({0xD274}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD274)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD274)")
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
