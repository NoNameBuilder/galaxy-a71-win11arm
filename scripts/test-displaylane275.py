#!/usr/bin/env python3
"""DISPLAYLANE275 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

SMMU binaries/INF census: versions, SMMC pair, sections, registry bodies.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane274.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). SMMU binaries/INF
read-only (evidence); DisplayDxe PE census regenerated in scratch.
No INF edit this lane (DriverVer matches plain KMD; SMMCpatched
shipping choice unproven in-tree, recorded plainly).
Task1 method: RT_VERSION walk for both SMMU .sys + INF DriverVer eq.
Task2 method: SMMC pair sizes/shas/length-prefix/deletion offset.
Task3 method: SMMU INF section census + SMMC refs + patched count.
Task4 method: four registry AddReg bodies verbatim.
Task5 fuzz: Random(0xD275) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229518 (fifth
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane275/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane275"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE275-KSMV1"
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
KSMV1_EXPECT = ((('qcsmmu7150.sys', (1, 0, 1030, 0), '1.0.1030.0000', 'qcsmmu7180.sys', '040904b0'), ('qcsmmuti7150.sys', (1, 0, 480, 0), '1.0.0480.0000', 'qcsmmu7180.sys', '040904b0')), ('11/19/2024, 1.0.1030.0000', True))
KSMV2_EXPECT = (618, 'b5bf1ef5c81d69135842d420b61bc6d52ee38df35d5513ca0b201e34c3f90bbf', 618, 484, '93c0fb79e200af6e4e6f323a5e53066ccc8a1be439f1b8441d91556366c7c14f', 484, 134, 249, 13, 367, 233, ('FOOTSWITCH', 'gcc_hlos1_vote_gpu_smmu_gds', 'FOOTSWITCH', 'gcc_hlos1_vote_gpu_smmu_gds'), ())
KSMV3_EXPECT = ((('Version', 7), ('DestinationDirs', 2), ('SourceDisksNames', 1), ('SourceDisksFiles', 3), ('ControlFlags', 1), ('Manufacturer', 1), ('QC.NTARM64.10.0...16299', 1), ('QC.NTARM64.10.0...19041', 1), ('SMMU_Device_7150_TI.NT', 3), ('SMMU_Device_7150.NT', 3), ('SMMU_Resource_Registry', 1), ('CHIP_VERSION_INFO', 1), ('Drivers_Dir_TI', 1), ('Drivers_Dir', 1), ('Resources_Dir', 1), ('WDTFSOCDeviceCategory', 1), ('SMMU_Hardware_Registry_Base', 14), ('SMMU_Registry_Settings_Static', 5), ('SMMU_SoftwareDeviceSettings', 4), ('SMMU_Device_7150_TI.NT.Services', 1), ('SMMU_Device_7150.NT.Services', 1), ('SMMU_Service_Inst_TI', 6), ('SMMU_Service_Inst', 6), ('SMMU_Device_7150_TI.NT.Wdf', 1), ('SMMU_Device_7150.NT.Wdf', 1), ('SMMU_wdfsect', 1), ('Strings', 9), ('SMMU_Registry_Settings_Dynamic', 52)), (('ExcludeFromSelect = *',), ('HKR,, "ChipSetVersion", %REG_DWORD%, 1',)), ((35, 'SourceDisksFiles', 'SMMC.bin         = 1'), (60, 'SMMU_Resource_Registry', 'HKR, Resources, "SMMU", %REG_SZ%, %13%\\SMMC.bin'), (72, 'Resources_Dir', 'SMMC.bin')), 0)
KSMV4_EXPECT = (('HKR, 0\\CTXI, "MAP", %REG_BINARY%, 0x00, 0x03, 0x04, 0x00, 0x07, 0x10, 0x04, 0x08, 0x04, 0x04, 0x09, 0x08, 0x04, 0x0A, 0x10, 0x04, 0x0B, 0x40, 0x06, 0x0C, 0x04, 0x06, 0x0D, 0x10, 0x02, 0x0E, 0x04, 0x01, 0x0F, 0x04, 0x01, 0x10, 0x04, 0x01, 0x11, 0x04, 0x01, 0x12, 0x04, 0x01, 0x13, 0x04, 0x01, 0x14, 0x04, 0x01, 0x15, 0x04, 0x01, 0x16, 0x04, 0x01, 0x17, 0x04, 0x01, 0x18, 0x04, 0x07, 0x19, 0x04, 0x07, 0x1A, 0x04, 0x07, 0x1B, 0x04, 0x07, 0x1C, 0x04, 0x17, 0x1D, 0x04, 0x17, 0x1E, 0x04, 0x17, 0x1F, 0x04, 0x17, 0x20, 0x04, 0x17, 0x21, 0x04, 0x17, 0x22, 0x04, 0x17, 0x23, 0x04, 0x17, 0x24, 0x04, 0x17, 0x25, 0x04, 0x17, 0x26, 0x04, 0x17, 0x27, 0x04, 0x17, 0x28, 0x04, 0x17, 0x29, 0x10, 0x11, 0x2A, 0x04, 0x0B, 0x2B, 0x04, 0x0B, 0x2C, 0x04, 0x0B, 0x2D, 0x04, 0x0C, 0x2E, 0x04, 0x0C, 0x2F, 0x08, 0x13, 0x30, 0x04, 0x13, 0x31, 0x04, 0x10, 0x32, 0x04, 0x10, 0x33, 0x04', 'HKR, 0\\S2CB\\0x00\\0x04\\0x03, "MAP", %REG_BINARY%, 0xFF, 0x08, 0x00, 0x04, 0x40', 'HKR, 0\\S2CB\\0x00\\0x10\\0x07, "MAP", %REG_BINARY%, 0xFF, 0x08, 0x01, 0x04, 0x40', 'HKR, 0\\S2CB\\0x04\\0x04\\0x08, "MAP", %REG_BINARY%, 0xFF, 0x10, 0x80, 0x00, 0x60', 'HKR, 0\\S2CB\\0x04\\0x08\\0x09, "MAP", %REG_BINARY%, 0xFF, 0x10, 0x81, 0x00, 0x04', 'HKR, 0\\S2CB\\0x04\\0x10\\0x0A, "MAP", %REG_BINARY%, 0xFF, 0x10, 0x83, 0x00, 0x20', 'HKR, 0\\S2CB\\0x04\\0x40\\0x0B, "MAP", %REG_BINARY%, 0xFF, 0x10, 0x84, 0x00, 0x60', 'HKR, 0\\S2CB\\0x06\\0x04\\0x0C, "MAP", %REG_BINARY%, 0xFF, 0x10, 0x20, 0x00, 0x00', 'HKR, 0\\S2CB\\0x06\\0x10\\0x0D, "MAP", %REG_BINARY%, 0xFF, 0x10, 0x21, 0x00, 0x00', 'HKR, 0\\S2CB\\0x02\\0x04\\0x0E, "MAP", %REG_BINARY%, 0xFF, 0x12, 0x80, 0x00, 0x20', 'HKR, 0\\S2CB\\0x01\\0x04\\0x0F, "MAP", %REG_BINARY%, 0xFF, 0x0C, 0xA0, 0x04, 0x60', 'HKR, 0\\S2CB\\0x01\\0x04\\0x10, "MAP", %REG_BINARY%, 0xFF, 0x0D, 0x20, 0x04, 0x60', 'HKR, 0\\S2CB\\0x01\\0x04\\0x11, "MAP", %REG_BINARY%, 0xFF, 0x10, 0x00, 0x00, 0x00', 'HKR, 0\\S2CB\\0x01\\0x04\\0x12, "MAP", %REG_BINARY%, 0xFF, 0x11, 0x80, 0x00, 0x00', 'HKR, 0\\S2CB\\0x01\\0x04\\0x13, "MAP", %REG_BINARY%, 0xFF, 0x08, 0x20, 0x04, 0x40', 'HKR, 0\\S2CB\\0x01\\0x04\\0x14, "MAP", %REG_BINARY%, 0xFF, 0x0D, 0x00, 0x04, 0x60', 'HKR, 0\\S2CB\\0x01\\0x04\\0x15, "MAP", %REG_BINARY%, 0xFF, 0x11, 0xE0, 0x00, 0x00', 'HKR, 0\\S2CB\\0x01\\0x04\\0x16, "MAP", %REG_BINARY%, 0xFF, 0x12, 0x00, 0x00, 0x00', 'HKR, 0\\S2CB\\0x01\\0x04\\0x17, "MAP", %REG_BINARY%, 0xFF, 0x11, 0xC0, 0x00, 0x00', 'HKR, 0\\S2CB\\0x01\\0x04\\0x18, "MAP", %REG_BINARY%, 0xFF, 0x12, 0x40, 0x00, 0x00', 'HKR, 0\\S2CB\\0x07\\0x04\\0x19, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x21, 0x00, 0x00', 'HKR, 0\\S2CB\\0x07\\0x04\\0x1A, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0xE6, 0x00, 0x08, 0xFF, 0x1B, 0xED, 0x00, 0x02, 0xFF, 0x1B, 0xF0, 0x00, 0x01', 'HKR, 0\\S2CB\\0x07\\0x04\\0x1B, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0xF3, 0x00, 0x00, 0xFF, 0x1B, 0xF8, 0x00, 0x00', 'HKR, 0\\S2CB\\0x07\\0x04\\0x1C, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x2F, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x1D, "MAP", %REG_BINARY%, 0xFF, 0x14, 0x21, 0x00, 0x00, 0xFF, 0x14, 0x41, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x1E, "MAP", %REG_BINARY%, 0xFF, 0x14, 0x22, 0x00, 0x00, 0xFF, 0x14, 0x42, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x1F, "MAP", %REG_BINARY%, 0xFF, 0x14, 0x23, 0x00, 0x00, 0xFF, 0x14, 0x43, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x20, "MAP", %REG_BINARY%, 0xFF, 0x14, 0x24, 0x00, 0x00, 0xFF, 0x14, 0x44, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x21, "MAP", %REG_BINARY%, 0xFF, 0x14, 0x25, 0x00, 0x00, 0xFF, 0x14, 0x45, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x22, "MAP", %REG_BINARY%, 0xFF, 0x14, 0x06, 0x00, 0x60', 'HKR, 0\\S2CB\\0x17\\0x04\\0x23, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x23, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x24, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x24, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x25, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x25, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x26, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x26, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x27, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x27, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x04\\0x28, "MAP", %REG_BINARY%, 0xFF, 0x1B, 0x28, 0x00, 0x00', 'HKR, 0\\S2CB\\0x17\\0x10\\0x29, "MAP", %REG_BINARY%, 0xFF, 0x14, 0x09, 0x00, 0x60', 'HKR, 0\\S2CB\\0x11\\0x04\\0x2A, "MAP", %REG_BINARY%, 0xFF, 0x02, 0x40, 0x00, 0x01', 'HKR, 0\\S2CB\\0x0B\\0x04\\0x2B, "MAP", %REG_BINARY%, 0xFF, 0x05, 0x20, 0x00, 0x00', 'HKR, 0\\S2CB\\0x0B\\0x04\\0x2C, "MAP", %REG_BINARY%, 0xFF, 0x05, 0x22, 0x00, 0x00', 'HKR, 0\\S2CB\\0x0B\\0x04\\0x2D, "MAP", %REG_BINARY%, 0xFF, 0x05, 0x21, 0x00, 0x00', 'HKR, 0\\S2CB\\0x0C\\0x04\\0x2E, "MAP", %REG_BINARY%, 0xFF, 0x05, 0x04, 0x00, 0x11, 0xFF, 0x05, 0x18, 0x00, 0x00, 0xFF, 0x05, 0x12, 0x00, 0x00, 0xFF, 0x05, 0x1F, 0x00, 0x00', 'HKR, 0\\S2CB\\0x0C\\0x08\\0x2F, "MAP", %REG_BINARY%, 0xFF, 0x05, 0x13, 0x00, 0x00, 0xFF, 0x05, 0x1E, 0x00, 0x00', 'HKR, 0\\S2CB\\0x13\\0x04\\0x30, "MAP", %REG_BINARY%, 0xFF, 0x02, 0x16, 0x00, 0x00', 'HKR, 0\\S2CB\\0x13\\0x04\\0x31, "MAP", %REG_BINARY%, 0xFF, 0x02, 0x03, 0x00, 0x00', 'HKR, 0\\S2CB\\0x10\\0x04\\0x32, "MAP", %REG_BINARY%, 0xFF, 0x04, 0xD6, 0x00, 0x00', 'HKR, 0\\S2CB\\0x10\\0x04\\0x33, "MAP", %REG_BINARY%, 0xFF, 0x04, 0xC3, 0x00, 0x00', 'HKR, 1\\CTXI, "MAP", %REG_BINARY%, 0x03, 0x00, 0x04, 0x03, 0x01, 0x04, 0x03, 0x02, 0x04, 0x03, 0x03, 0x10', 'HKR, 1\\S2CB\\0x03\\0x04\\0x00, "MAP", %REG_BINARY%, 0xFF, 0x00, 0x00, 0x00, 0x00', 'HKR, 1\\S2CB\\0x03\\0x04\\0x01, "MAP", %REG_BINARY%, 0xFF, 0x00, 0x04, 0x00, 0x00', 'HKR, 1\\S2CB\\0x03\\0x04\\0x02, "MAP", %REG_BINARY%, 0xFF, 0x00, 0x05, 0x00, 0x00', 'HKR, 1\\S2CB\\0x03\\0x10\\0x03, "MAP", %REG_BINARY%, 0xFF, 0x00, 0x02, 0x00, 0x00'), ('HKR,, ErrataApplicableClients, %REG_BINARY%, 0xFF', 'HKR, 0\\MMU_ERRATA,      "Type", %REG_DWORD%,  0x0', 'HKR, 0\\PREFETCHDETAILS, "MAP",  %REG_BINARY%, 0x00, 0x01, 0x03, 0x01, 0x01, 0x03, 0x04, 0x01, 0x03', 'HKR, 1\\MMU_ERRATA,      "Type", %REG_DWORD%,  0x0', 'HKR, 1\\PREFETCHDETAILS, "MAP",  %REG_BINARY%, 0x03, 0x00, 0x00'), ('HKR, Parameters\\0, "Guid", %REG_SZ%, "{36079AE4-78E8-452D-AF50-0CFF78B2F1CA}"', 'HKR, Parameters\\0\\OFFI, "OFFSETS", %REG_BINARY%, 0x00, 0x01, 0x02, 0x03, 0x04, 0xFF, 0x80', 'HKR, Parameters\\0\\HYPD,  "Enabled", %REG_DWORD%, 0x0', 'HKR, Parameters\\0\\ARMV,  "Type",    %REG_DWORD%, 0x1 ; ARMv7L = 0, ARMv8L = 1;', 'HKR, Parameters\\0\\CLCK,  "Enabled", %REG_DWORD%, 0x1 ; 1, enabled', 'HKR, Parameters\\0\\SCLCK, "Enabled", %REG_DWORD%, 0x1 ; 1, clock should be controlled by SMMU driver', 'HKR, Parameters\\0\\MMUV,  "Type",    %REG_DWORD%, 0x0 ; ARM SMMU500 = 0, QCSMMU = 1', 'HKR, Parameters\\1, "Guid", %REG_SZ%, "{9833C712-3292-4FFB-B0F4-2BD20E1F7F66}"', 'HKR, Parameters\\1\\OFFI, "OFFSETS", %REG_BINARY%, 0x00, 0x01, 0x02, 0x03, 0x04, 0x06, 0x08', 'HKR, Parameters\\1\\HYPD,  "Enabled", %REG_DWORD%, 0x0', 'HKR, Parameters\\1\\ARMV,  "Type",    %REG_DWORD%, 0x1 ; ARMv7L = 0, ARMv8L = 1;', 'HKR, Parameters\\1\\CLCK,  "Enabled", %REG_DWORD%, 0x1 ; 1, enabled', 'HKR, Parameters\\1\\SCLCK, "Enabled", %REG_DWORD%, 0x1 ; 1, clock should be controlled by SMMU driver', 'HKR, Parameters\\1\\MMUV,  "Type",    %REG_DWORD%, 0x1 ; ARM SMMU500 = 0, QCSMMU = 1'), ('HKR, Parameters, PowerManaged,        %REG_DWORD%, 1', 'HKR, Parameters, EnablePtCaching,     %REG_DWORD%, 1', 'HKR, Parameters, EnableGuardPages,    %REG_DWORD%, 1', 'HKR, Parameters, EnableTestInterface, %REG_DWORD%, 0'))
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
        # ---- task1: SMMU sys version census vs INF DriverVer ----
        sdir275 = ROOT / "vendor/drivers/Drivers/SOC/SMMU"
        def pever275(path275):
            b275 = path275.read_bytes()
            e275 = struct.unpack("<I", b275[0x3C:0x40])[0]
            nsec275 = struct.unpack("<H", b275[e275+6:e275+8])[0]
            optsz275 = struct.unpack("<H", b275[e275+20:e275+22])[0]
            opt275 = e275 + 24
            magic275 = struct.unpack("<H", b275[opt275:opt275+2])[0]
            dd275 = opt275 + (112 if magic275 == 0x20B else 96)
            rrva275 = struct.unpack("<I", b275[dd275+16:dd275+20])[0]
            secs275 = []
            soff275 = opt275 + optsz275
            for i275 in range(nsec275):
                s275 = soff275 + 40*i275
                vs275, va275, rs275, rp275 = struct.unpack("<IIII", b275[s275+8:s275+24])
                secs275.append((va275, max(vs275, rs275), rp275))
            def rva2off275(rva275):
                for va275, span275, rp275 in secs275:
                    if va275 <= rva275 < va275 + span275:
                        return rp275 + (rva275 - va275)
                return None
            ro275 = rva2off275(rrva275)
            def rent275(off275):
                nn275, ni275 = struct.unpack("<HH", b275[off275+12:off275+16])
                return [struct.unpack("<II", b275[off275+16+8*j275:off275+24+8*j275]) for j275 in range(nn275 + ni275)]
            out275 = []
            for nm275, do275 in rent275(ro275):
                if nm275 & 0x80000000 or (nm275 & 0xFFFF) != 16:
                    continue
                for nm2_275, do2_275 in rent275(ro275 + (do275 & 0x7FFFFFFF)):
                    for nm3_275, do3_275 in rent275(ro275 + (do2_275 & 0x7FFFFFFF)):
                        de275 = ro275 + (do3_275 & 0x7FFFFFFF)
                        drva275, dsz275 = struct.unpack("<II", b275[de275:de275+8])
                        doff275 = rva2off275(drva275)
                        blob275 = b275[doff275:doff275+dsz275]
                        idx275 = blob275.find(b"\xbd\x04\xef\xfe")
                        ff275 = struct.unpack("<IIIIII", blob275[idx275:idx275+24])
                        fixed275 = ((ff275[2] >> 16) & 0xFFFF, ff275[2] & 0xFFFF, (ff275[3] >> 16) & 0xFFFF, ff275[3] & 0xFFFF)
                        runs275 = []
                        cur275 = []
                        for u275 in range(0, len(blob275) - 1, 2):
                            v275 = struct.unpack("<H", blob275[u275:u275+2])[0]
                            if 0x20 <= v275 < 0x7F:
                                cur275.append(chr(v275))
                            else:
                                if len(cur275) >= 4:
                                    runs275.append("".join(cur275))
                                cur275 = []
                        if len(cur275) >= 4:
                            runs275.append("".join(cur275))
                        pairs275 = {}
                        blk275 = None
                        if "StringFileInfo" in runs275:
                            si275 = runs275.index("StringFileInfo")
                            blk275 = runs275[si275 + 1] if si275 + 1 < len(runs275) else None
                            rest275 = runs275[si275 + 2:]
                            for j275 in range(0, len(rest275) - 1, 2):
                                pairs275[rest275[j275]] = rest275[j275 + 1]
                        out275.append((path275.name, fixed275, pairs275.get("FileVersion"), pairs275.get("InternalName"), blk275))
            return tuple(out275)
        ksmv1_275 = tuple(pever275(sdir275 / n275)[0] for n275 in ["qcsmmu7150.sys", "qcsmmuti7150.sys"])
        sinf275 = (sdir275 / "qcsmmu7150.inf").read_bytes().decode("utf-16")
        sdrv275 = re.search(r"^DriverVer\s*=\s*(.+)$", sinf275, re.M).group(1).strip()
        ksmv1b_275 = (sdrv275, sdrv275.split(",", 1)[1].strip() == ksmv1_275[0][2])
        print(f"KSMV1 rows={ksmv1_275} drv={sdrv275} eq_plain={ksmv1b_275}")
        print("KSMV1-VERDICT plainly: qcsmmu7150.sys fixed and string FileVersion both 1.0.1030.0000 equal INF DriverVer exactly (agree); TI sys is 1.0.0480.0000 (older variant, agree within itself); both InternalName=qcsmmu7180.sys (7180 rename lag, lane272 pattern) - no INF edit, DriverVer matches the plain KMD it installs on the REV_0001 route")
        ck((ksmv1_275, ksmv1b_275) == KSMV1_EXPECT and ksmv1b_275[1], "SMMU version census verbatim")
        # ---- task2: SMMC.bin vs SMMCpatched.bin structure ----
        smmc_a275 = (sdir275 / "SMMC.bin").read_bytes()
        smmc_b275 = (sdir275 / "SMMCpatched.bin").read_bytes()
        delta275 = len(smmc_a275) - len(smmc_b275)
        pref275 = 8
        while pref275 < min(len(smmc_a275), len(smmc_b275)) and smmc_a275[pref275] == smmc_b275[pref275]:
            pref275 += 1
        suff275 = 0
        while suff275 < min(len(smmc_a275), len(smmc_b275)) and smmc_a275[len(smmc_a275)-1-suff275] == smmc_b275[len(smmc_b275)-1-suff275]:
            suff275 += 1
        reclen_a275 = struct.unpack("<H", smmc_a275[pref275:pref275+2])[0]
        reclen_b275 = struct.unpack("<H", smmc_b275[pref275:pref275+2])[0]
        def smmc_strs275(blob275):
            return tuple(s275.decode() for s275 in re.findall(rb"[\x20-\x7e]{6,}", blob275))
        strs_a275 = smmc_strs275(smmc_a275)
        strs_b275 = smmc_strs275(smmc_b275)
        only_a275 = tuple(s275 for s275 in strs_a275 if s275 not in strs_b275)
        only_b275 = tuple(s275 for s275 in strs_b275 if s275 not in strs_a275)
        ksmv2_275 = (len(smmc_a275), sha(smmc_a275), struct.unpack("<I", smmc_a275[4:8])[0], len(smmc_b275), sha(smmc_b275), struct.unpack("<I", smmc_b275[4:8])[0], delta275, pref275, suff275, reclen_a275, reclen_b275, only_a275, only_b275)
        print(f"KSMV2 {ksmv2_275[:11]} only_a={only_a275} only_b={only_b275}")
        print("KSMV2-VERDICT plainly: both SMMC blobs are length-prefixed (u32@4 == file size, same 4-byte magic) AML fragments naming DEVICE/_SB.MMU0/MMU1; patched differs only after the shared prefix (8..pref identical), shrinks one DEVICE record length (reclen delta equals total size delta), shares a short common suffix, and drops the FOOTSWITCH/gcc_hlos1_vote_gpu_smmu_gds strings (only_a generated, only_b empty) - single-record shrink shape as generated, which copy staging should ship unproven in-tree (task3: INF names only plain)")
        ck(ksmv2_275 == KSMV2_EXPECT, "SMMC pair structure verbatim")
        # ---- task3: INF SMMC references + section census ----
        slines275 = sinf275.splitlines()
        ssecs275 = {}
        sorder275 = []
        scur275 = None
        smmc_refs275 = []
        for i275, l275 in enumerate(slines275, 1):
            sm275 = re.match(r"\s*\[([^\]]+)\]", l275)
            if sm275:
                scur275 = sm275.group(1).strip()
                if scur275 not in ssecs275:
                    ssecs275[scur275] = []
                    sorder275.append(scur275)
                continue
            if scur275 is not None and l275.strip() and not l275.strip().startswith(";"):
                ssecs275[scur275].append(l275.strip())
            if "SMMC" in l275:
                smmc_refs275.append((i275, scur275, l275.strip()))
        census275 = tuple((s275, len(ssecs275[s275])) for s275 in sorder275)
        chip275 = (tuple(ssecs275["ControlFlags"]), tuple(ssecs275["CHIP_VERSION_INFO"]))
        patched_in_inf275 = sinf275.count("SMMCpatched")
        ksmv3_275 = (census275, chip275, tuple(smmc_refs275), patched_in_inf275)
        print(f"KSMV3 secs={census275}")
        print(f"KSMV3 chip={chip275} smmc_refs={smmc_refs275} patched_refs={patched_in_inf275}")
        print("KSMV3-VERDICT plainly: SMMU INF section census (28 sections) plus ControlFlags/CHIP_VERSION_INFO bodies as generated; every SMMC mention names SMMC.bin only (%13% registry value, SourceDisks, Resources_Dir) and SMMCpatched occurs 0 times - patched blob is unreferenced on disk, shipping choice unproven, plainly recorded, no INF edit made")
        ck(ksmv3_275 == KSMV3_EXPECT and patched_in_inf275 == 0, "SMMU INF census/SMMC refs verbatim")
        # ---- task4: dynamic registry settings body pin ----
        dyn275 = tuple(ssecs275["SMMU_Registry_Settings_Dynamic"])
        stat275 = tuple(ssecs275["SMMU_Registry_Settings_Static"])
        base275 = tuple(ssecs275["SMMU_Hardware_Registry_Base"])
        soft275 = tuple(ssecs275["SMMU_SoftwareDeviceSettings"])
        ksmv4_275 = (dyn275, stat275, base275, soft275)
        print(f"KSMV4 dyn_n={len(dyn275)} stat_n={len(stat275)} base_n={len(base275)} soft_n={len(soft275)}")
        print("KSMV4-VERDICT plainly: SMMU registry AddReg bodies pinned verbatim (Dynamic 52 / Static 5 / Hardware_Base 14 / SoftwareDeviceSettings 4 entries as generated); both TI and plain installs AddReg the same four sections (task3 line refs), no per-variant registry divergence in text")
        ck(ksmv4_275 == KSMV4_EXPECT, "SMMU registry bodies verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} smmusecs={len(census275)} "
              f"dyn={len(dyn275)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and (ksmv1_275, ksmv1b_275) == KSMV1_EXPECT and ksmv3_275 == KSMV3_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD275)
        print(f"FUZZ-START Random(0xD275)=Random({0xD275}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD275)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD275)")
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
