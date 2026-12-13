#!/usr/bin/env python3
"""DISPLAYLANE273 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

DXKM .mbn firmware containers (ELF headers/phdrs/INF refs/strings).
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane272.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). MBN/INF read-only
(evidence); DisplayDxe PE census regenerated in scratch copy.
No INF edit this lane (.mbn refs already consistent per task3).
Task1 method: ELF32 header fields (16:52) + ident bytes + sha/size.
Task2 method: program-header tuples (32B stride) verbatim.
Task3 method: INF lines naming .mbn with section attribution.
Task4 method: ASCII >=6 string census; suc full list, vss keyword hits.
Task5 fuzz: Random(0xD273) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229256 (third
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane273/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane273"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE273-KMBN1"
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
KMBN1_EXPECT = (('qcdxkmsuc7150.mbn', 14272, '7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771', b'\x7fELF', 1, 1, (2, 164, 1, 20480, 52, 0, 3, 52, 32, 3, 0, 0, 0)), ('qcvss7150.mbn', 1159200, 'da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d', b'\x7fELF', 1, 1, (2, 40, 1, 256901120, 52, 0, 83886080, 52, 32, 5, 40, 0, 0)))
KMBN2_EXPECT = (('qcdxkmsuc7150.mbn', ((0, 0, 0, 0, 148, 0, 117440512, 0), (0, 4096, 24576, 24576, 6712, 8192, 35651584, 4096), (1, 12288, 20480, 20480, 1984, 1984, 134217735, 1048576))), ('qcvss7150.mbn', ((0, 0, 0, 0, 212, 0, 117440512, 0), (0, 4096, 262144000, 262144000, 6808, 8192, 35651584, 4096), (1, 16384, 0, 256901120, 1060680, 1060680, 134217733, 1048576), (1, 1093632, 1060864, 257961984, 40516, 4132864, 134217734, 16384), (1, 1159168, 5238784, 262139904, 32, 32, 134217734, 16384))))
KMBN3_EXPECT = ((60, 'SourceDisksFiles', 'qcvss7150.mbn              = 0,,'), (61, 'SourceDisksFiles', 'qcdxkmsuc7150.mbn          = 0,,'), (311, 'QCDX.Files.NTarm_11', 'qcvss7150.mbn,,,            0x00004000'), (312, 'QCDX.Files.NTarm_11', 'qcdxkmsuc7150.mbn,,,        0x00004000'))
KMBN4_EXPECT = (('qcdxkmsuc7150.mbn', (38, ('E!a8_)l', '`$<5m%&&', 'Beijing1', 'Beijing1', 'Xiaomi1', 'Xiaomi1', 'Xiaomi Attestation CA0', '230619071913Z', '430614071913Z0f1', 'California1', 'SecTools Test User1', 'SecTools1', 'San Diego0', 'Beijing1', 'Beijing1', 'Xiaomi1', 'Xiaomi1', 'Xiaomi Root CA0', '171029040705Z', '371024040705Z0s1', 'Beijing1', 'Beijing1', 'Xiaomi1', 'Xiaomi1', 'Xiaomi Attestation CA0', "';IMaS", 'Beijing1', 'Beijing1', 'Xiaomi1', 'Xiaomi1', 'Xiaomi Root CA0', '171029040611Z', '371024040611Z0l1', 'Beijing1', 'Beijing1', 'Xiaomi1', 'Xiaomi1', 'Xiaomi Root CA0'), ())), ('qcvss7150.mbn', (3051, (), ('QC_IMAGE_VERSION_STRING=VIDEO.IR.1.2-00054-PROD-1', 'CVPWrk', 'CVPRdr', 'CVPISE', 'CVP access fault, ERRLOG2:0x%x, ERRLOG3:0x%x, CP_status:%x:%x:%x', 'Rogue CVP ISR status %x : Reg =0x%x,0x%x,0x%x', 'Rogue CVP WD ISR status %x : Reg =0x%x,0x%x,0x%x', '%s(%d): VENUS is idle, no HW is running ', 'Z:\\b\\venus_proc\\venus\\utils\\src\\VenusRoundRobinTask.c', 'VenusRRTask_RegisterTaskFunction', 'VenusRRTask_taskFunction', 'Z:\\b\\venus_proc\\venus\\utils\\src\\VenusSignal.c', 'Z:\\b\\venus_proc\\venus\\utils\\src\\vsystem_dal.c', 'Z:\\b\\venus_proc\\venus\\core\\dal\\framework\\src\\DALModEnv.c', 'Z:\\b\\venus_proc\\venus\\core\\dal\\framework\\src\\DALSysMem.c', 'Z:\\b\\venus_proc\\venus\\core\\kernel\\rex\\src\\rex.c', 'Z:\\b\\venus_proc\\venus\\core\\services\\utils\\src\\memheap.c', 'Z:\\b\\venus_proc\\venus\\core\\systemdrivers\\InterruptController\\src\\DALInterruptController.c', 'cvp_ISEDriver_QtoISE', 'Z:\\b\\venus_proc\\venus\\cvp\\src\\cvp_ise_driver.c', '%s(%d): CVP ISE Driver QUEUE is full', 'cvp_ISEDriver_FlushAbortedTask', 'CVP ISE queue is empty', '%s(%d): CVPWorker: Failed to create ISE CVP Task queue. ', 'CVP_ISE_Driver_Initialize', '%s(%d): CVPWorker: Failed to create ISE Enc RT Task queue. ', '%s(%d): CVPWorker: Failed to create ISE Enc NRT Task queue. ', 'Z:\\b\\venus_proc\\venus\\cvp\\src\\cvp_regprep.c', 'DMA_MESE_INTERNAL_IFC_DM, CVP_DMA_DM_VPSS_RD, 0, DMA_RD 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_MD, CVP_DMA_DM_VPSS_RD, 0, DMA_RD, 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_DM, CVP_DMA_DM_VPSS_WR2, 0, DMA_WR 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_DM, CVP_DMA_DM_VPSS_WR2, 0, DMA_RD 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_MD, CVP_DMA_DM_VPSS_WR2, 0, DMA_WR,  0x%08x', 'DMA_MESE_INTERNAL_IFC_MD, CVP_DMA_DM_VPSS_WR2, 0, DMA_RD 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_DM, CVP_DMA_DM_VPSS_WR, 0, DMA_WR 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_DM, CVP_DMA_DM_VPSS_WR, 0, DMA_RD, 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_MD, CVP_DMA_DM_VPSS_WR, 0, DMA_WR, 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_MD, CVP_DMA_DM_VPSS_WR, 0, DMA_RD, 0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_DM, CVP_DMA_DM_ORIG_RD_Y, 0, DMA_RD  0x%08x  0x%08x', 'DMA_MESE_INTERNAL_IFC_DM, CVP_DMA_DM_REFL_RD, 0, DMA_RD  0x%08x  0x%08x', 'cvp_ProgramVPSS_DMA_VPPSG', 'CVP FW VPSS - MemPool size exceeded -%d ', 'cvp_ProgramVPSS_DMA_FrameBuffers', 'cvp_progISE_VPP_DMA_VPPSG', 'CVP FW ISE - MemPool size exceeded -%d ', 'cvp_Prepare_DFS_NCC', '%s(%d): CVP Reorder QUEUE is full', 'cvp_Reorder_QtoReorder', 'Z:\\b\\venus_proc\\venus\\cvp\\src\\cvp_reorder.c', '<-- Sending  HFI_MSG_SESSION_CVP_DS  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_FTEXT  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_CV_HOG_X_FRAME  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_HCD_FRAME  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_TME_FRAME  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_DFS_FRAME  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_NCC_FRAME  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_SVM  (SessionID %d)', '<-- Sending  HFI_MSG_SESSION_CVP_PYS_HCD_FRAME  (SessionID %d)', '%s(%d): Invalid CVP command %x', 'cvp_Reorder_SendResult', 'CVP_PROFILING:_Q_cmd_to_Worker_________:%08x', 'CVP_PROFILING:_Got_task_in_Worker______:%08x', 'CVP_PROFILING:_Start_RegPrepTime_______:%08x', 'CVP_PROFILING:_End_RegPrepTime_________:%08x', 'CVP_PROFILING:_Q_Worker_task_to_VPSS___:%08x', 'CVP_PROFILING:_Q_Worker_task_to_ISE____:%08x', 'CVP_PROFILING:_Got_task_in_VPSS________:%08x', 'CVP_PROFILING:_Before_Starting_VPSS_HW_:%08x', 'CVP_PROFILING:_After_VPSS_HW_done______:%08x', 'CVP_PROFILING:_Q_VPSS_task_to_ISE______:%08x', 'CVP_PROFILING:_Q_VPSS_task_to_Reoder___:%08x', 'CVP_PROFILING:_Got_task_in_ISE_________:%08x', 'CVP_PROFILING:_Q_task_to_Reoder________:%08x', 'CVP_PROFILING:_Got_task_in_Reoder______:%08x', 'CVP_PROFILING:_Post_msg_to_HostDriver__:%08x', 'CVP reorder queue is empty', '%s(%d): CVPWorker: Failed to create CVPWorker Task queue. ', 'CVP_Reorder_Initialize', 'cvp_VPSSDriver_QtoVPSS', 'Z:\\b\\venus_proc\\venus\\cvp\\src\\cvp_vpss_driver.c', '%s(%d): CVP VPSS Driver QUEUE is full', 'HCD Done, CVP_VPSS_OUTPUT_HCD_MAX_CM_VALUE = 0x%x', 'CVHOG* Done, CVP_VPSS_OUTPUT_HCD_MAX_CM_VALUE = 0x%x', 'CVP_VPSS_OUTPUT_FTEXTURE_SUM_GRADIENT = 0x%x', 'CVP_VPSS_OUTPUT_FTEXTURE_SUM_SQUARE_GRADIENT1 = 0x%x', 'CVP_VPSS_OUTPUT_FTEXTURE_SUM_SQUARE_GRADIENT2 = 0x%x', '%s(%d): Invalid CVP command ', 'cvp_VPSSDriver_ProcessTask', 'CVP VPSS queue is empty', '%s(%d): CVPWorker: Failed to create VPSS CVP Task queue. ', 'CVP_VPSS_Driver_Initialize', '%s(%d): CVPWorker: Failed to create VPSS Enc RT Task queue. ', '%s(%d): CVPWorker: Failed to create VPSS Enc NRT Task queue. ', 'Z:\\b\\venus_proc\\venus\\cvp\\src\\cvp_worker.c', 'CVP_Worker_FlushandEndSession', 'Flushing Task sess id %d from VPSS CVP Q', 'Flushing Task sess id %d from ISE CVP Q', 'CVP_Worker_QtoWorker', '<-- Sending HFI_MSG_SESSION_CVP_OPERATION_CONFIG. SessID %x', 'cvp_Worker_ProcessControlCommand', '%s(%d): cvp_Worker_ProcessControlCommand  : Invalid Session ID 0x%x', '%s(%d): HFI_CMD_SESSION_CVP_SET_BUFFER  : Internal Persis Buffer Address 0x%x  in not 4k aligned', '--> Received HFI_CMD_SESSION_CVP_SET_BUFFERS  SessID %x', '<-- Sendng HFI_MSG_SESSION_CVP_SET_BUFFERS SessID %x', '--> Received  HFI_CMD_SESSION_CVP_RELEASE_BUFFERS SessID %x', '<-- Sending HFI_MSG_SESSION_CVP_RELEASE_BUFFERS. SessID %x', '--> Received  HFI_CMD_SESSION_CVP_REGISTER_BUFFER SessID %x', '%s(%d): HFI_CMD_SESSION_CVP_REGISTER_BUFFER  : Address 0x%x at Index %d in not 4k aligned', '<-- Sending HFI_MSG_SESSION_CVP_REGISTER_BUFFER_DONE SessID %x', '--> Received HFI_CMD_SESSION_CVP_UNREGISTER_BUFFER SessID %x', '<-- Sending HFI_MSG_SESSION_CVP_UNREGISTER_BUFFER_DONE  SessID %x', '--> Received HFI_CMD_SESSION_CVP_HCD_CONFIG command  SessID %x', '--> Received HFI_CMD_SESSION_CVP_DFS_CONFIG command SessID %x', '--> Received HFI_CMD_SESSION_CVP_NCC_CONFIG command  SessID %x', 'Received HFI_CMD_SESSION_CVP_TME_CONFIG command  SessID %x', '--> Received HFI_CMD_SESSION_CVP_CV_HOG_CONFIG command  SessID %x', '--> Received HFI_CMD_SESSION_CVP_PYS_HCD_CONFIG command  SessID %x', 'cvp_Worker_ProcessCommand', '%s(%d): cvp_Worker_ProcessCommand  : Invalid Session ID 0x%x', 'CVP worker: All ARPBuffers  taken ', '--> SIDK - Received HFI_CMD_SESSION_CVP_DS command  SessID %x', ' SIDK - --> Received HFI_CMD_SESSION_CVP_CV_HOG_*_FRAME command  SessID %x', ' SIDK - --> Received HFI_CMD_SESSION_CVP_FTEXT command  SessID %x', ' SIDK - ---> Received HFI_CMD_SESSION_CVP_TME_FRAME command  SessID %x', ' SIDK - --> Received HFI_CMD_SESSION_CVP_HCD_FRAME command  SessID %x', ' SIDK - --> Received HFI_CMD_SESSION_CVP_DFS_FRAME command  SessID %x', ' SIDK - --> Received HFI_CMD_SESSION_CVP_NCC_FRAME command  SessID %x', ' SIDK - --> Received HFI_CMD_SESSION_CVP_SVM command  SessID %x', ' SIDK - --> Received HFI_CMD_SESSION_CVP_PYS_HCD_FRAME command  SessID %x', 'Preparing ARP for HFI_CMD_SESSION_CVP_FTEXT  SessID %x', 'Preparing ARP for HFI_CMD_SESSION_CVP_CV_HOG_X_FRAME  SessID %x', 'Preparing ARP for HFI_CMD_SESSION_CVP_DS  SessID %x', 'cvp_Worker_PrepareARPBuffer', 'received HFI_CMD_SESSION_CVP_PYS_HCD_FRAME', 'CVP worker: All task buffers taken ', 'cvp_Worker_GetInput', 'CVP worker Queue is empty.', 'CVP_Worker_Initialize', '%s(%d): CVPWorker: Failed to create Preempt queue. ', 'Z:\\b\\venus_proc\\venus\\cvp\\src\\cvp_common.c', 'Resetting Thread 1 in VPU_WRAPPER_CVP_SW_RESET', 'Resetting Thread 0 in VPU_WRAPPER_CVP_SW_RESET', 'cvp_PostProgramARP', 'CVP_SE_IRQ_STATUS = 0x%x', 'CVP_VPSS_IRQ_STATUS = 0x%x', 'CVP_VPSS_START checkpoint!', 'CVP_SE_START checkpoint!', 'cvp_VerifiyFrameParams', 'cvp_VerifiyConfigParams', 'cvp_sendMsgDoneAfterAbort', 'cvp_flushTaskFromQ', '[%d] no task Enc RT and CVP RT.  Going to check Enc NRT Q', '[%d] got task %x in CVP RT count %d', '[%d] got task %x in CVP RT and reached max count.', '[%d] no task in CVP RT.', 'VenusTrace_Register', '%s(%d): VenusCoreCtrl: Callback pointer is NULL', 'VenusCoreCtrl_UnRegisterCb', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\venusCoreController.c', 'CVP - PC on is_needed %d and refcount %d', 'CVP - PC refcount %d and off enabled if it is 1', '%s(%d): FW poll to reg:VCODEC_SS_VIDEO_NOC_PWR_DWN_REQ Done', 'VenusHw_PowerOff', '%s(%d): FW poll to reg:VCODEC_SS_VIDEO_NOC_PWR_DWN_STATUS for MM CX done,status=%x', '%s(%d): FW poll to reg:VCODEC_SS_VIDEO_NOC_PWR_DWN_STATUS for SOC CX done,status2=%x', '%s(%d): FW poll to reg:VCODEC_SS_VIDEO_NOC_PWR_DWN_STATUS Done-1', '%s(%d): FW poll to reg:VCODEC_SS_VIDEO_NOC_PWR_DWN_STATUS Done-2', '%s(%d): VenusCoreCtrl: CP_UNKNOWN, buffer straddles CP & non-CP regions', '%s(%d): VenusCoreCtrl: CP_UNKNOWN, buffer lies in Firmware region', 'VenusCoreCtrl_vDec_EnableVPP', 'VenusCoreCtrl_vDec_EnableVSP', '%s(%d): VenusHostDriver: Failed to create Worker thread.', 'VenusHostDriver_Initialize', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\VenusHostDriver.c', 'VenusHostDriver_PostEventEx2', 'VenusHostDriver_Destroy', 'VenusHostDriver_SetSysProperty', '***CVP-DSP interface is not initialized/enabled***', '%s(%d): HostDriver:  VenusHostDriver_SetSysProperty unsupport property!', '%s(%d): HostDriver:  VenusHostDriver_SetSysProperty packet size %d too small -- at property %8X !', '%s(%d): HostDriver:  VenusHostDriver_ssr packet size %d wrong -- expect %d !', 'VenusHostDriver_ssr', '%s(%d): VenusHostDriver:Aborting PC Prep due to IRQ', 'VenusHostDriver_PrepPC', 'Looks like CVP session... 0x%x', 'Got CVP command', 'VenusHostDriver_ProcessCommand', '%s(%d): HostDriver: LLC unsupported parameter in this Venus', 'Host msg: HFI_MSG_SYS_CVP_START', 'Host msg: HFI_MSG_SESSION_CVP_SET_BUFFERS', 'Host msg: HFI_MSG_SESSION_CVP_RELEASE_BUFFERS', 'Host msg: HFI_MSG_SESSION_CVP_DS', 'Host msg: HFI_MSG_SESSION_CVP_HCD', 'Host msg: HFI_MSG_SESSION_CVP_CV_HOG', 'Host msg: HFI_MSG_SESSION_CVP_SVM', 'Host msg: HFI_MSG_SESSION_CVP_NCC', 'Host msg: HFI_MSG_SESSION_CVP_DFS', 'Host msg: HFI_MSG_SESSION_CVP_TME', 'Host msg: HFI_MSG_SESSION_CVP_FTEXT', 'Host msg: HFI_MSG_SESSION_CVP_CV_HOG_SVM', 'Host msg: HFI_MSG_SESSION_CVP_CV_HOG_SVM_HCD', 'Host msg: HFI_MSG_SESSION_CVP_OPTICAL_FLOW', 'Host msg: HFI_MSG_SESSION_CVP_ODT', 'Host msg: HFI_MSG_SESSION_CVP_PYS_HCD', 'Host msg: HFI_MSG_SESSION_CVP_OPERATION_CONFIG', 'Host msg: HFI_MSG_SESSION_CVP_START', 'Host msg: HFI_MSG_SESSION_CVP_REGISTER_BUFFER_DONE', 'Host msg: HFI_MSG_SESSION_CVP_UNREGISTER_BUFFER_DONE', 'VenusHostDriver_TryReadCommand', 'VenusHostDriver_CreateSession', '%s(%d): HostDriver:Video encoder Session Creation Failed', 'HostDriver: Video encoder Session Created', 'VenusHostDriver_DestroySession', '%s(%d): HostDriver:  VenusHostDriver_AbortSession packet size %d wrong -- expect %d !', 'VenusHostDriver_AbortSession', 'VenusHostDriver_SysGetProperty', 'VenusHostDriver_testSecAssurance', 'VENUS_FW_STACK_CHK', 'VenusHostDriver_driverTaskFunction', 'This is a CVP session!', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\venus_common.c', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\venus_diag.c', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\venus_hfi_queue.c', '%s(%d): VenusHwResetTask: Failed to create HW Reset thread.', 'VenusHwResetTask_Initialize', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\venus_hw_reset.c', 'VenusHwReset_taskFunction', '%s(%d): CVP Hung..', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\venus_ocmem.c', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\venus_reg_shared.c', 'Z:\\b\\venus_proc\\venus\\drivers\\src\\security_assurance_tests.c', 'VenusDX: No memory to create the DXVA Framework', 'Z:\\b\\venus_proc\\venus\\dxva\\src\\dxva_venus.c', 'VenusDX:CommandQ is full', 'VenusDX:AP taskQ is full', 'VenusDX:SPSG taskQ is full', 'VenusDX:Reorder taskQ is full', 'VenusDX:Forward Path feedbackQ is full', 'VenusDX: ForwardPath, proceesing Feedback Task', 'VenusDX:eCommand = 0x%x', 'VenusDX:processed eCommand = 0x%x', 'DX Venus: GET_PROPERTY:HFI_MSG_SYS_PROPERTY_INFO', 'VenusDX:SyncProcess TS = %d', 'VenusDX:SyncProcess Received, FenceId = 0x%x, SyncId = 0x%x, SyncFlag = 0x%x', 'DX Venus: HFI_CMD_SYS_COPY_DATA', 'VenusDX: Session Decode Stats TS = %d', 'VenusDX:ReversePath - ePacketType = 0x%x, TS = %d', 'VenusDX:SyncProcess Done, FenceId = 0x%x, SyncId = 0x%x, SyncFlag = 0x%x', '%s(%d): VenusDX:Session destroy failed, eErrorType = 0x%x ', '%s(%d): VenusDX:Session destroy not required, eErrorType = 0x%x ', 'VenusDX:ReversePath - ePacketType = 0x%x done', 'venusDecodeStatus=%d, nHWConcealMBs=%u, HostDecodeStatus=%llu', '%s(%d): VenusDX: Invalid session id : %d', 'VenusDX: Session Domain = 0x%x, Session Codec = 0x%x', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\dx_venus_venc_host_driver.c', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_fw_utils.c', 'VenusVenc_Queue_DynCfg', 'VenusVencCfgAdjustNew', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_hal.c', 'VenusVencCCECopy', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_host_driver.c', 'VenusVencSessionLoadConfig', '%s(%d): VENUS_SW_MULTI_SLICE_BYTE cannot run in slice delivery mode', 'VenusVencFWEncodeSeqHdr', '%s(%d): VenusEnc: Session fatal error!', 'VenusVencFWSessionSendFatalMsg', 'VenusVencSessionSanityCheck', 'SET_PROPERTY: VENC_INTERLACE_VIDEO_EXTRADATA: bEnable=%d', 'SET_PROPERTY: VENC_VIDEO_CHROMA_LOC_INFO: chroma_loc_info=%d', 'VenusEncoder: PlaneConstraintsInfo not expected for OUTPUT/INTERNAL buffer', '%s(%d): VenusEncoder: PlaneActualInfo not expected for OUTPUT/INTERNAL buffer', 'SET_PROPERTY: HFI_PROPERTY_PARAM_VENC_CVP_METADATA_EXTRADATA: bEnable=%d: No support in FW ', 'SET_PROPERTY: VENC_VIDEO_SIGNAL_INFO: EnableType=%d, nVideoFormat = %d, nVideoFullRange = %d', 'SET_PROPERTY: HFI_PROPERTY_CONFIG_VIDEOCORES_USAGE: enableCoreMask 0x%x', '%s(%d): HostDriver:  VenusEncoder: Integer overflow has occured. NumBuffers is too large', '%s(%d): HostDriver:  VenusEncoder: Integer overflow has occured!', '%s(%d): HostDriver: Venus Encoder, Set Buffers Command received in Invalid State %d', '%s(%d): HostDriver:  VenusEncoder: Overflow has occured. NumBuffers is too large', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_motion_estimate.c', 'VenusVencMEAdaptiveSubGOP', 'VenusVencMEPopLTR', 'VenusMEFindRecBuffer_H265', 'VenusVencLTRtoUse', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_rate_control.c', 'VenusRCFrameDistortionUpdate', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_reorder.c', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_vppsg.c', 'encVPPSGProcess', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_vspap.c', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_worker.c', 'VenusVencExtraDataParsing', 'VenusVencWorkerDestroy', 'cvp_enabled: %d vzip_20_enable: %d', '%s(%d): 10bit is not supported with: frame rate %d or disablement of CVP or >UHD30 is used %d ', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_bitstream.c', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_codec_h264.c', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_codec_h265.c', 'Z:\\b\\venus_proc\\venus\\encoders\\src\\venus_venc_codec_vpx.c', 'Z:\\b\\venus_proc\\venus\\utils\\src\\vbuffer.c', 'Z:\\b\\venus_proc\\venus\\utils\\src\\vsys_queue.c', 'Z:\\b\\venus_proc\\venus\\utils\\src\\list.c', 'Z:\\b\\venus_proc\\venus\\utils\\src\\priority_queue.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\dx_h264_decoder.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_decoder.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_dpb.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_forward_path.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_hw_if.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_main.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_paraset.c', '"Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_ref_list.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_ref_mark.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h264\\src\\vfw_h264_sde_se_backward.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\dx_h265_decoder.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_decoder.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_dpb.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_hw_if.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_main.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_paraset.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_ref_list.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_ref_mark.c', 'Z:\\b\\venus_proc\\venus\\decoders\\h265\\src\\vfw_h265_sli_hdr.c', 'Z:\\b\\venus_proc\\venus\\decoders\\mpeg2\\src\\mpeg2_decoder.c', 'Z:\\b\\venus_proc\\venus\\decoders\\mpeg2\\src\\mpeg2_dec_fwdpth.c', 'Z:\\b\\venus_proc\\venus\\decoders\\mpeg2\\src\\mpeg2_dec_rp.c', 'Z:\\b\\venus_proc\\venus\\decoders\\mpeg2\\src\\mpeg2_dec_sp.c', 'Z:\\b\\venus_proc\\venus\\decoders\\mpeg2\\src\\vfw_mp2_hw_ifc.c', 'VfwMp2HwIfcVppProg', 'VenusVfwMp2DecoderPictureStart', 'Z:\\b\\venus_proc\\venus\\decoders\\mpeg2\\src\\vfw_mp2_par_hdr.c', 'Z:\\b\\venus_proc\\venus\\decoders\\vpx\\src\\dx_vpx_decoder.c', 'VenusDecoder: FW->SDE - pPacketPtr =0x%x ', 'Venus VPx Dec: Reorder TaskQ is full ', 'dx_vpxDecVP8DecodeFrameTag', 'dx_vpxDecVP9DecodeFrameTag', 'Z:\\b\\venus_proc\\venus\\decoders\\vpx\\src\\vfw_vpx_hw_ifc.c', 'VenusParseVP8FrmHdr', 'VenusVfwVP9DecodeExtraUDCHeader', 'Z:\\b\\venus_proc\\venus\\decoders\\vpx\\src\\vfw_vpx_parse_hdr.c', 'VenusParseVP9FrmHdr', 'VenusVfwVP8DecodeFrameTag', 'VenusVfwVP9DecodeFrameTag', 'VenusVPxStoreContextInfo', 'VenusVP8BufManagement', 'Z:\\b\\venus_proc\\venus\\decoders\\vpx\\src\\vfw_vpx_top.c', 'VenusVPXGetConcealmentType', 'Z:\\b\\venus_proc\\venus\\decoders\\vpx\\src\\vpx_decoder.c', '%s(%d): VenusDecoder: Input Q might be Full ', 'VenusDecoder:Flush_input - EBD - current pPacketPtr =0x%x ', 'dx_VenusDecoder: No memory to create the decoder instance.', 'Z:\\b\\venus_proc\\venus\\decoders\\common\\src\\dx_video_decoder.c', 'VenusDecoder: Error creating pDecYuvBufManager', 'VenusDecoder: Internal buffers set in codec specific functions', '%s(%d): VenusDecoder: Input buffers need not be set ', 'Z:\\b\\venus_proc\\venus\\decoders\\common\\src\\video_decoder.c', '%s(%d): VenusDecoder: No memory to create the decoder instance.', 'VenusDecoder: LOAD_RESOURCES', '%s(%d): VenusDecoder: Could not allocate memory for input queue', '%s(%d): VenusDecoder: Load Resources Command received in IDLE state', '%s(%d): VenusDecoder: Load Resources Command received in Invalid State %d', 'VenusDecoder: RELEASE_RESOURCES session %d', '%s(%d): VenusDecoder: Release Resources Command received in LOADED state', '%s(%d): VenusDecoder: Release Resources Command received in Invalid State %d', 'VenusDecoder: START', 'VenusDecoder: Changing state to Execute', '%s(%d): VenusDecoder: START command received in EXECUTE state', '%s(%d): VenusDecoder: Start Command received in Invalid State %d', 'VenusDecoder: STOP session %d', '%s(%d): VenusDecoder: STOP command received in IDLE state', '%s(%d): VenusDecoder: Stop Command received in Invalid State %d ', 'VenusDecoder: SUSPEND ', '%s(%d): VenusDecoder: SUSPEND command received in PAUSED state', '%s(%d): VenusDecoder: Suspend Command received in Invalid State %d ', 'VenusDecoder: RESUME ', '%s(%d): VenusDecoder: RESUME command received in EXECUTING state', '%s(%d): VenusDecoder: Resume Command received in Invalid State %d ', 'VenusDecoder:Flush Command ', 'VenusDecoder: FLUSH,in EXECUTE', '%s(%d): VenusDecoder: Flush Command with Invalid Flush Type %d ', 'VenusDecoder: FLUSH, Waking up forward path', '%s(%d): VenusDecoder: Flush Command received in Invalid State %d ', 'VenusDecoder: ABORT ', 'VenusDecoder: Empty Buffer Command received in Invalid State %d ', '%s(%d): VenusDecoder: Invalid StreamID', '%s(%d): videodecoder: OUTPUT pInfo[0] eProtected=CP_UNKNOWN', '%s(%d): videodecoder: bufArray[0] eProtected=CP_UNKNOWN', 'VenusDecoder: PERSIST buffers set in codec specific functions', '%s(%d): VenusDecoder: PlaneInfo not expected for INPUT/INTERNAL buffer', '%s(%d): VenusDecoder: PlaneHostInfo not expected for INPUT/INTERNAL buffer', 'VideoDecoder: Primary stream is already enabled', 'VideoDecoder: Enabling Primary stream, ignoring frame dimensions', 'VideoDecoder: Disabling Primary stream', 'VideoDecoder: Secondary stream is already enabled', 'VideoDecoder: Secondary stream is disabled', '%s(%d): VideoDecoder: MultiStream Property Set, Buffer Type not supported', 'VideoDecoder: Thumbnail mode = %u', 'HFI_PROPERTY_CONFIG_VIDEOCORES_USAGE: %x', 'VenusDecoder: Session Get Property:', 'Z:\\b\\venus_proc\\venus\\decoders\\common\\src\\video_decoder_utils.c', '%s(%d): No memory to create VenusVideoDecoder buffer.', 'CVP_INVALID_OP', 'CVP_INVALID_OP', 'CVP_INVALID_OP', 'CVP_INVALID_OP'))))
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
        # ---- task1: MBN ELF32 headers ----
        dxdir273 = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
        mbns273 = ["qcdxkmsuc7150.mbn", "qcvss7150.mbn"]
        def mbn_hdr273(name273):
            b273 = (dxdir273 / name273).read_bytes()
            vals273 = struct.unpack("<HHIIIIIHHHHHH", b273[16:52])
            return (name273, len(b273), sha(b273), b273[0:4], b273[4], b273[5], vals273)
        kmbn1_273 = tuple(mbn_hdr273(n273) for n273 in mbns273)
        print(f"KMBN1 {kmbn1_273}")
        print("KMBN1-VERDICT plainly: both .mbn files are ELF32 LSB executables with no section headers (shoff=0, shnum=0); suc machine=164 (Qualcomm DSP-class) entry 0x5000 phnum=3, vss machine=40 (ARM) entry 0x0f500000 phnum=5 - MBN containers observed plainly, no semantics beyond header fields claimed")
        ck(kmbn1_273 == KMBN1_EXPECT, "MBN ELF headers verbatim")
        # ---- task2: program-header tuples verbatim ----
        def mbn_ph273(name273):
            b273 = (dxdir273 / name273).read_bytes()
            phoff273 = struct.unpack("<I", b273[28:32])[0]
            phnum273 = struct.unpack("<H", b273[44:46])[0]
            return tuple(struct.unpack("<IIIIIIII", b273[phoff273+32*i273:phoff273+32*i273+32]) for i273 in range(phnum273))
        kmbn2_273 = tuple((n273, mbn_ph273(n273)) for n273 in mbns273)
        print(f"KMBN2 {kmbn2_273}")
        print("KMBN2-VERDICT plainly: program-header tuples as generated (type/offset/vaddr/paddr/filesz/memsz/flags/align); leading type-0 entries with vendor-scale flags are the MBN metadata descriptors and type-1 entries the loadable code segments - layout recorded verbatim, segment semantics beyond observed types not claimed")
        ck(kmbn2_273 == KMBN2_EXPECT, "MBN program headers verbatim")
        # ---- task3: INF .mbn references ----
        inf273 = (dxdir273 / "qcdx7150.inf").read_bytes().decode("utf-16")
        refs273 = []
        cur273 = None
        for i273, l273 in enumerate(inf273.splitlines(), 1):
            m273 = re.match(r"\s*\[([^\]]+)\]", l273)
            if m273:
                cur273 = m273.group(1).strip()
                continue
            if ".mbn" in l273.lower():
                refs273.append((i273, cur273, l273.strip()))
        kmbn3_273 = tuple(refs273)
        print(f"KMBN3 refs={refs273}")
        print("KMBN3-VERDICT plainly: both .mbn firmware files are referenced exactly twice in the post-lane261 INF: SourceDisksFiles disk0 entries and QCDX.Files.NTarm_11 copy entries (0x4000 flag); no other INF section names them")
        ck(kmbn3_273 == KMBN3_EXPECT, "INF mbn references verbatim")
        # ---- task4: embedded string census ----
        def mbn_strs273(name273):
            b273 = (dxdir273 / name273).read_bytes()
            strs273 = tuple(s273.decode() for s273 in re.findall(rb"[\x20-\x7e]{6,}", b273))
            hits273 = tuple(s273 for s273 in strs273 if any(k273 in s273.lower() for k273 in ("venus", "cvp", "video")))
            return (len(strs273), strs273 if name273.startswith("qcdxkmsuc") else (), hits273)
        kmbn4_273 = tuple((n273, mbn_strs273(n273)) for n273 in mbns273)
        print(f"KMBN4 suc_n={kmbn4_273[0][1][0]} suc_strings={kmbn4_273[0][1][1]}")
        print(f"KMBN4 vss_n={kmbn4_273[1][1][0]} vss_hits={kmbn4_273[1][1][2]}")
        print("KMBN4-VERDICT plainly: ASCII string census (>=6) per MBN as generated: suc carries only 38 short strings (full list pinned); vss carries ~3k strings with Venus/CVP/video hits showing it is the Venus video firmware blob (matches qcvss naming), suc shows no such hits - module identity as observed from strings, plainly")
        ck(kmbn4_273 == KMBN4_EXPECT, "MBN string census verbatim")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} mbnrefs={len(refs273)} "
              f"vsshits={len(kmbn4_273[1][1][2])}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and kmbn1_273 == KMBN1_EXPECT and kmbn3_273 == KMBN3_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD273)
        print(f"FUZZ-START Random(0xD273)=Random({0xD273}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD273)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD273)")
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
