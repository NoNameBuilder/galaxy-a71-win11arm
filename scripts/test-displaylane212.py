#!/usr/bin/env python3
"""DISPLAYLANE212 harness (stdlib only, read-only, nice -n 10, fuzz <=45s).

Appended kernel DTB (boot-image kernel region tail) header/layout/strings.
Parser reuse basis (quoted): sha/ck/a8/find_all/embedded/fv_start/walk/
inner_of/pe_of/a_runs/xml_runs_of/are2_runs/u32/aligned_pairs/bodies_of/
run_at/win_runs/sp_tokens/panel_tokens/id_tokens_of/hex_runs_of/
substr_token_counts/token_census/i2c_classify/xml_i2c_fields
verbatim-pattern from scripts/test-displaylane211.py (gzip2048 kernel,
BootShim 464B+FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name 0x15, PE32 section 0x10). DTB bytes are the
embedded() decompressobj unused_data (kernel_size tail after the gzip
member, lane210), read in RAM; full FDT node walk NOT done here (only
header/layout/token head-tail/strings block). DisplayDxe PE census
regenerated in scratch PE copy (as before).
Task1 method: FDT header 10 big-endian u32 fields at DTB+0 (magic,
totalsize, off_dt_struct, off_dt_strings, off_mem_rsvmap, version,
last_comp_version, boot_cpuid_phys, size_dt_strings, size_dt_struct);
totalsize vs unused-data length.
Task2 method: block tiling: reserve-map offset/size/entry, struct and
strings ranges, end vs totalsize.
Task3 method: struct block first 8 and last 4 big-endian u32 tokens.
Task4 method: strings block split on NUL (final trailing empty part),
decoded ascii/replace list verbatim.
Task5 fuzz: Random(0xD212) master, 12 cases flip1/flipN/trunc on
mutated scratch copies, per-case signal.setitimer 2s, invariants on
are2 runs/bodies_of/panel_tokens/aligned pairs; unmutated scratch
baseline reproduces PE sha + counts verbatim before fuzz.
--seed expectation-flip: patch scratch 'A' @229707 (sixth
AMB667UM06 occurrence in PE, cycle reuse) -> 'x', assert seeded
b"AMB667UM06" count==7 (baseline) -> FAIL rc1 (actual 6).
Scratch tmp/phase-displaylane212/ self-cleaned + verified absent.
"""
import argparse, hashlib, json, lzma, random, re, shutil, signal, struct, sys, time, uuid, zipfile, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane212"
AP_ZIP = Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
IMG = ROOT / "out/Mu-hakios-fd17.img"
EXT_EFI = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DD_GUID, DD_TYPE, DD_FFS, DD_PE_LEN = "4138022F-06C7-4F79-9C94-7E33B511A4E7", 0x07, 323770, 323584
DD_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
VERDICT = "DISPLAYLANE212-KERNDTB-388050"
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
KDTBHDR_EXPECT = (3490578157, 388050, 56, 352328, 40, 17, 16, 0, 35722, 352272)
KDTBLAY_EXPECT = (40, 16, 56, 352328, 352328, 388050, b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00', (0, 0))
KDTBHEAD_EXPECT = (1, 0, 3, 4, 0, 2, 3, 4)
KDTBTAIL_EXPECT = (0, 2, 2, 9)
KDTBSTRINGS_EXPECT = ['#address-cells', '#size-cells', 'model', 'compatible', 'qcom,msm-id', 'qcom,msm-name', 'interrupt-parent', 'qcom,pmic-name', 'qcom,board-id', 'device_type', 'reg', 'enable-method', 'capacity-dmips-mhz', 'sched-energy-costs', 'next-level-cache', 'qcom,lmh-dcvs', '#cooling-cells', 'phandle', 'cache-level', 'qcom,dump-size', 'cpu', 'ranges', 'reg-names', 'clocks', 'clock-names', 'qcom,coresight-jtagmm-cpu', '#interrupt-cells', 'interrupt-controller', '#redistributor-regions', 'redistributor-stride', 'interrupts', 'qcom,peripheral-size', 'qcom,client-id', 'qcom,allocate-boot-time', 'label', 'qcom,allocate-on-request', 'clock-frequency', 'frame-number', 'status', 'clock-output-names', '#clock-cells', 'mboxes', 'mbox-names', 'vdd_cx-supply', 'vdd_cx_ao-supply', '#reset-cells', 'vdd_mx-supply', 'vdd_gfx-supply', 'qcom,gpu_cc_gx_gfx3d_clk_src-opp-handle', 'qcom,gpu_cc_gmu_clk_src-opp-handle', 'npu_gdsc-supply', 'l3-devs', 'qcom,affinity', '#thermal-sensor-cells', 'qcom,cc-count', 'qcom,gcc', 'qcom,videocc', 'qcom,camcc', 'qcom,dispcc', 'qcom,gpucc', 'qcom,npucc', 'qcom,cpucc', 'qcom,mccc', 'qcom,pipe-attr-ee', 'qcom,irq-is-percpu', 'cpus', 'qcom,rtb-size', '#dma-cells', 'qcom,max-num-gpii', 'qcom,gpii-mask', 'qcom,ev-factor', 'iommus', 'qcom,smmu-cfg', 'qcom,iova-range', 'qca,bt-vdd-io-supply', 'qca,bt-vdd-core-supply', 'qca,bt-vdd-pa-supply', 'qca,bt-vdd-xtal-supply', 'qca,bt-vdd-io-voltage-level', 'qca,bt-vdd-core-voltage-level', 'qca,bt-vdd-pa-voltage-level', 'qca,bt-vdd-xtal-voltage-level', 'qca,bt-vdd-io-current-level', 'qca,bt-vdd-core-current-level', 'qca,bt-vdd-pa-current-level', 'qca,bt-vdd-xtal-current-level', 'cell-index', 'interrupt-names', 'qcom,apps-ch-pipes', 'qcom,ea-pc', 'qcom,iommu-s1-bypass', 'elemental-addr', 'qcom,btfm-slim-ifd', 'qcom,btfm-slim-ifd-elemental-addr', 'qcom,bark-time', 'qcom,pet-time', 'qcom,ipi-ping', 'qcom,wakeup-enable', 'qcom,scandump-sizes', 'qcom,secure-eud-en', 'qcom,eud-clock-vote-req', 'qcom,threshold-arr', 'qcom,config-arr', 'qcom,config-reg', 'qcom,dump-node', 'qcom,dump-id', 'memory-region', 'polling-delay-passive', 'polling-delay', 'thermal-governor', 'thermal-sensors', 'wake-capable-sensor', 'temperature', 'hysteresis', 'tracks-low', 'disable-thermal-zone', 'trip', 'cooling-device', 'tsens-reinit-wa', 'dcc-ram-offset', 'qcom,llcc-banks-off', 'qcom,llcc-broadcast-off', '#cache-cells', 'max-slices', 'cap-based-alloc-and-pwr-collapse', '#mbox-cells', 'qcom,drv-id', 'qcom,tcs-config', 'syscon', '#hwlock-cells', 'hwlocks', 'qcom,proc-img-to-load', 'restrict-access', 'qcom,rpc-latency-us', 'qcom,secure-domains', 'qcom,adsp-remoteheap-vmid', 'qcom,fastrpc-adsp-audio-pdr', 'qcom,fastrpc-adsp-sensors-pdr', 'dma-coherent', 'qcom,secure-context-bank', 'shared-cb', 'qcom,remote-pid', 'transport', 'qcom,glink-label', 'qcom,glink-channels', 'qcom,intents', 'qcom,notify-edges', 'qcom,target-dev', 'qcom,qos-latency-us', 'qcom,qos-maxhold-ms', 'qcom,compute-cx-limit-en', 'qcom,compute-priority-mode', 'tx-descriptors', 'rx-descriptors', 'qcom,glinkpkt-edge', 'qcom,glinkpkt-ch-name', 'qcom,glinkpkt-dev-name', 'qcom,irq-mask', 'priority', 'mbox-desc-offset', 'qcom,early-boot', 'qcom,smem-states', 'qcom,smem', 'qcom,ipc', 'qcom,local-pid', 'qcom,entry-name', '#qcom,smem-state-cells', 'qcom,enable-ice-clk', 'qcom,op-freq-hz', 'qcom,msm-bus,name', 'qcom,msm-bus,num-cases', 'qcom,msm-bus,num-paths', 'qcom,msm-bus,vectors-KBps', 'qcom,bus-vector-names', 'qcom,instance-type', 'qcom,bus-width', 'qcom,large-address-bus', 'qcom,clk-rates', 'qcom,bus-speed-mode', 'qcom,devfreq,freq-table', 'qcom,bus-bw-vectors-bps', 'qcom,pm-qos-irq-type', 'qcom,pm-qos-irq-latency', 'qcom,pm-qos-cpu-groups', 'qcom,pm-qos-cmdq-latency-us', 'qcom,pm-qos-legacy-latency-us', 'qcom,ice-clk-rates', 'qcom,scaling-lower-bus-speed-mode', 'qcom,dll-hsr-list', 'qcom,nonremovable', 'qcom,hlos-num-ce-hw-instances', 'qcom,hlos-ce-hw-instance', 'qcom,qsee-ce-hw-instance', 'qcom,disk-encrypt-pipe-pair', 'qcom,support-fde', 'qcom,no-clock-support', 'qcom,fde-key-size', 'qcom,appsbl-qseecom-support', 'qcom,commonlib64-loaded-by-uefi', 'qcom,qsee-reentrancy-support', 'qcom,msm-rng-iface-clk', 'qcom,no-qrng-config', 'vdd-hba-supply', '#phy-cells', 'lanes-per-direction', 'phys', 'phy-names', 'dev-ref-clk-freq', 'freq-table-hz', 'qcom,pm-qos-cpu-group-latency-us', 'qcom,pm-qos-default-cpu', 'pinctrl-names', 'pinctrl-0', 'pinctrl-1', 'resets', 'reset-names', 'non-removable', 'vdd_lpi_cx-supply', 'qcom,vdd_cx-uV-uA', 'vdd_lpi_mx-supply', 'qcom,vdd_mx-uV-uA', 'qcom,proxy-reg-names', 'qcom,proxy-clock-names', 'qcom,pas-id', 'qcom,proxy-timeout-ms', 'qcom,smem-id', 'qcom,sysmon-id', 'qcom,ssctl-instance-id', 'qcom,firmware-name', 'qcom,signal-aop', 'qcom,complete-ramdump', 'interrupts-extended', 'qcom,smem-state-names', 'qcom,guard-memory', 'qcom,bam-pipe-pair', 'qcom,ce-hw-instance', 'qcom,ce-device', 'qcom,ce-hw-shared', 'qcom,bam-ee', 'qcom,smmu-s1-enable', 'qcom,clk-mgmt-sus-res', 'qcom,use-sw-aes-cbc-ecb-ctr-algo', 'qcom,use-sw-aes-xts-algo', 'qcom,use-sw-aes-ccm-algo', 'qcom,use-sw-ahash-algo', 'qcom,use-sw-aead-algo', 'qcom,use-sw-hmac-algo', 'qcom,hyplog-enabled', 'hyplog-address-offset', 'hyplog-size-offset', 'qcom,ee', 'qcom,channel', 'qcom,pon-dbc-delay', 'qcom,kpdpwr-sw-debounce', 'qcom,system-reset', 'qcom,store-hard-reset-reason', 'qcom,pon-type', 'qcom,pull-up', 'linux,code', 'qcom,adc-vdd-reference', '#io-channel-cells', 'io-channel-ranges', 'qcom,pmic-revid', 'qcom,pre-scaling', 'qcom,ratiometric', 'qcom,hw-settle-time', 'io-channels', 'regulator-name', 'vdd-pdphy-supply', 'vbus-supply', 'vconn-supply', 'qcom,default-sink-caps', 'qcom,vbatt-cutoff-mv', 'qcom,vbatt-low-mv', 'qcom,vbatt-low-cold-mv', 'qcom,vbatt-empty-mv', 'qcom,vbatt-empty-cold-mv', 'qcom,s3-entry-fifo-length', 'qcom,s3-entry-ibat-ua', 'qcom,s3-exit-ibat-ua', 'io-channel-names', 'qcom,temperature-threshold-set', 'qcom,num-clkdivs', 'assigned-clocks', 'assigned-clock-rates', 'gpio-controller', '#gpio-cells', 'qcom,gpios-disallowed', 'pins', 'function', 'power-source', 'output-low', 'input-disable', 'qcom,drive-strength', 'bias-disable', 'qcom,qpnp-rtc-write', 'qcom,qpnp-rtc-alarm-pwrup', 'qcom,vib-ldo-volt-uv', 'qcom,disable-overdrive', 'qcom,decimation', 'qcom,avg-samples', 'input-enable', 'bias-high-impedance', 'qcom,voltage-step-ramp', 'regulator-min-microvolt', 'regulator-max-microvolt', 'qcom,hdrm-auto-mode', 'qcom,short-circuit-det', 'qcom,open-circuit-det', 'qcom,vph-droop-det', 'qcom,thermal-derate-en', 'qcom,thermal-derate-current', 'qcom,isc-delay', 'qcom,led-name', 'qcom,max-current', 'qcom,default-led-trigger', 'qcom,id', 'qcom,current-ma', 'qcom,duration-ms', 'qcom,ires-ua', 'qcom,hdrm-voltage-mv', 'qcom,hdrm-vol-hi-lo-win-mv', 'qcom,led-mask', 'qcom,auto-calibration', 'qcom,wled-torch-timer', '#pwm-cells', 'qcom,num-lpg-channels', 'qcom,lut-patterns', 'qcom,lpg-chan-id', 'qcom,ramp-step-ms', 'qcom,ramp-pause-hi-count', 'qcom,ramp-pause-lo-count', 'qcom,ramp-low-index', 'qcom,ramp-high-index', 'qcom,ramp-from-low-to-high', 'qcom,ramp-pattern-repeat', 'pwms', 'led-sources', 'linux,default-trigger', 'qcom,swire-control', 'vdd_mss-supply', 'qcom,vdd_mss-uV-uA', 'qcom,minidump-id', 'qcom,aux-minidump-ids', 'vdd-supply', 'qcom,core-freq', 'qcom,ahb-freq', 'qcom,smmu-s1-bypass', 'qcom,wlan-msa-memory', 'qcom,wlan-msa-fixed-region', 'vdd-cx-mx-supply', 'vdd-1.8-xo-supply', 'vdd-1.3-rfa-supply', 'vdd-3.3-ch0-supply', 'qcom,vdd-cx-mx-config', 'qcom,rmnet-ipa-ssr', 'qcom,ipa-platform-type-msm', 'qcom,ipa-advertise-sg-support', 'qcom,ipa-napi-enable', 'qcom,ipa-hw-ver', 'qcom,ipa-hw-mode', 'qcom,use-ipa-tethering-bridge', 'qcom,modem-cfg-emb-pipe-flt', 'qcom,ipa-wdi2', 'qcom,ipa-wdi2_over_gsi', 'qcom,ipa-fltrt-not-hashable', 'qcom,use-64-bit-dma-mask', 'qcom,arm-smmu', 'qcom,smmu-fast-map', 'qcom,use-ipa-pm', 'qcom,bandwidth-vote-for-ipa', 'qcom,ipa-endp-delay-wa', 'qcom,throughput-threshold', 'qcom,scaling-exceptions', 'opp-hz', 'qcom,src-dst-ports', 'qcom,active-only', 'operating-points-v2', 'qcom,mport', 'qcom,hw-timer-hz', 'qcom,count-unit', 'qcom,cpulist', 'qcom,cachemiss-ev', 'qcom,core-dev-table', 'qcom,iova-mapping', 'qcom,additional-mapping', 'qcom,pil-force-shutdown', 'qcom,msm-bus,active-only', 'qcom,poll-cfg-gdscr', 'qcom,no-status-check-on-disable', 'qcom,gds-timeout', 'qcom,support-hw-trigger', 'proxy-supply', 'qcom,proxy-consumer-enable', 'hw-ctrl-addr', 'qcom,clk-dis-wait-val', 'parent-supply', 'domain-addr', 'sw-reset', 'qcom,force-enable-root-clk', 'qcom,reset-aon-logic', 'cell-id', 'qcom,rsc-dev', 'qcom,req_state', 'qcom,bcm-name', 'qcom,rscs', 'qcom,bcm-dev', 'qcom,fab-dev', 'qcom,base-name', 'qcom,qos-off', 'qcom,base-offset', 'qcom,sbm-offset', 'qcom,bus-type', 'qcom,bypass-qos-prg', 'qcom,buswidth', 'qcom,agg-ports', 'qcom,connections', 'qcom,bus-dev', 'qcom,qport', 'qcom,bcms', 'qcom,ap-owned', 'qcom,prio', 'qcom,forwarding', 'qcom,defer-init-qos', 'qcom,node-qos-bcms', 'qcom,disable-ports', 'qcom,bus-mas-id', 'qcom,bus-slv-id', 'dmas', 'dma-names', 'qcom,wrapper-core', 'qcom,wakeup-byte', 'spi-max-frequency', 'sku-index', 'iris-ctl-supply', 'vcodec-supply', 'cvp-supply', 'qcom,clock-configs', 'qcom,allowed-clock-rates', 'qcom,cx-ipeak-data', 'qcom,clock-freq-threshold', 'qcom,bus-master', 'qcom,bus-slave', 'qcom,bus-governor', 'qcom,bus-range-kbps', 'buffer-types', 'virtual-addr-pool', 'clock-rate', 'qcom,supply-name', 'qcom,supply-min-voltage', 'qcom,supply-max-voltage', 'qcom,supply-enable-load', 'qcom,supply-disable-load', 'clock-max-rate', 'qcom,dss-cx-ipeak', '#power-domain-cells', 'qcom,sde-off', 'qcom,sde-len', 'qcom,sde-ctl-off', 'qcom,sde-ctl-size', 'qcom,sde-ctl-display-pref', 'qcom,sde-mixer-off', 'qcom,sde-mixer-size', 'qcom,sde-mixer-display-pref', 'qcom,sde-mixer-cwb-pref', 'qcom,sde-dspp-top-off', 'qcom,sde-dspp-top-size', 'qcom,sde-dspp-off', 'qcom,sde-dspp-size', 'qcom,sde-dest-scaler-top-off', 'qcom,sde-dest-scaler-top-size', 'qcom,sde-dest-scaler-off', 'qcom,sde-dest-scaler-size', 'qcom,sde-wb-off', 'qcom,sde-wb-size', 'qcom,sde-wb-xin-id', 'qcom,sde-wb-id', 'qcom,sde-wb-clk-ctrl', 'qcom,sde-intf-off', 'qcom,sde-intf-size', 'qcom,sde-intf-type', 'qcom,sde-pp-off', 'qcom,sde-pp-slave', 'qcom,sde-pp-size', 'qcom,sde-pp-merge-3d-id', 'qcom,sde-merge-3d-off', 'qcom,sde-merge-3d-size', 'qcom,sde-te2-off', 'qcom,sde-cdm-off', 'qcom,sde-cdm-size', 'qcom,sde-dsc-off', 'qcom,sde-dsc-size', 'qcom,sde-dither-off', 'qcom,sde-dither-version', 'qcom,sde-dither-size', 'qcom,sde-sspp-type', 'qcom,sde-sspp-off', 'qcom,sde-sspp-src-size', 'qcom,sde-sspp-xin-id', 'qcom,sde-sspp-excl-rect', 'qcom,sde-sspp-smart-dma-priority', 'qcom,sde-smart-dma-rev', 'qcom,sde-mixer-pair-mask', 'qcom,sde-mixer-blend-op-off', 'qcom,sde-max-per-pipe-bw-kbps', 'qcom,sde-sspp-clk-ctrl', 'qcom,sde-sspp-csc-off', 'qcom,sde-csc-type', 'qcom,sde-qseed-type', 'qcom,sde-sspp-qseed-off', 'qcom,sde-mixer-linewidth', 'qcom,sde-sspp-linewidth', 'qcom,sde-wb-linewidth', 'qcom,sde-mixer-blendstages', 'qcom,sde-highest-bank-bit', 'qcom,sde-ubwc-version', 'qcom,sde-panic-per-pipe', 'qcom,sde-has-cdp', 'qcom,sde-has-src-split', 'qcom,sde-pipe-order-version', 'qcom,sde-has-dim-layer', 'qcom,sde-has-idle-pc', 'qcom,sde-has-dest-scaler', 'qcom,sde-max-dest-scaler-input-linewidth', 'qcom,sde-max-dest-scaler-output-linewidth', 'qcom,sde-max-bw-low-kbps', 'qcom,sde-max-bw-high-kbps', 'qcom,sde-min-core-ib-kbps', 'qcom,sde-min-llcc-ib-kbps', 'qcom,sde-min-dram-ib-kbps', 'qcom,sde-dram-channels', 'qcom,sde-num-nrt-paths', 'qcom,sde-dspp-ad-version', 'qcom,sde-dspp-ad-off', 'qcom,sde-vbif-off', 'qcom,sde-vbif-size', 'qcom,sde-vbif-id', 'qcom,sde-vbif-memtype-0', 'qcom,sde-vbif-memtype-1', 'qcom,sde-vbif-qos-rt-remap', 'qcom,sde-vbif-qos-nrt-remap', 'qcom,sde-danger-lut', 'qcom,sde-safe-lut-linear', 'qcom,sde-safe-lut-macrotile', 'qcom,sde-safe-lut-macrotile-qseed', 'qcom,sde-safe-lut-nrt', 'qcom,sde-safe-lut-cwb', 'qcom,sde-qos-lut-linear', 'qcom,sde-qos-lut-macrotile', 'qcom,sde-qos-lut-macrotile-qseed', 'qcom,sde-qos-lut-nrt', 'qcom,sde-qos-lut-cwb', 'qcom,sde-cdp-setting', 'qcom,sde-qos-cpu-mask', 'qcom,sde-qos-cpu-dma-latency', 'qcom,sde-reg-dma-off', 'qcom,sde-reg-dma-version', 'qcom,sde-reg-dma-trigger-off', 'qcom,sde-secure-sid-mask', 'qcom,sde-vig-csc-off', 'qcom,sde-vig-qseed-off', 'qcom,sde-vig-qseed-size', 'qcom,sde-vig-gamut', 'qcom,sde-vig-igc', 'qcom,sde-vig-inverse-pma', 'qcom,sde-dma-igc', 'qcom,sde-dma-gc', 'qcom,sde-dma-inverse-pma', 'qcom,sde-dma-csc-off', 'qcom,sde-dspp-igc', 'qcom,sde-dspp-hsic', 'qcom,sde-dspp-memcolor', 'qcom,sde-dspp-hist', 'qcom,sde-dspp-sixzone', 'qcom,sde-dspp-vlut', 'qcom,sde-dspp-gamut', 'qcom,sde-dspp-pcc', 'qcom,sde-dspp-gc', 'qcom,sde-dspp-dither', 'qcom,sde-rsc-version', '#list-cells', 'qcom,mdss-rot-mode', 'qcom,mdss-highest-bank-bit', 'rot-vdd-supply', 'qcom,supply-names', 'power-domains', 'qcom,mdss-rot-vbif-qos-setting', 'qcom,mdss-rot-vbif-memtype', 'qcom,mdss-rot-cdp-setting', 'qcom,mdss-rot-qos-lut', 'qcom,mdss-rot-danger-lut', 'qcom,mdss-rot-safe-lut', 'qcom,mdss-rot-qos-cpu-mask', 'qcom,mdss-rot-qos-cpu-dma-latency', 'qcom,mdss-default-ot-rd-limit', 'qcom,mdss-default-ot-wr-limit', 'qcom,mdss-sbuf-headroom', 'cache-slice-names', 'cache-slices', 'vdda-1p2-supply', 'vdda-0p9-supply', 'qcom,platform-strength-ctrl', 'qcom,platform-lane-config', 'qcom,platform-regulator-settings', 'qcom,aux-cfg0-settings', 'qcom,aux-cfg1-settings', 'qcom,aux-cfg2-settings', 'qcom,aux-cfg3-settings', 'qcom,aux-cfg4-settings', 'qcom,aux-cfg5-settings', 'qcom,aux-cfg6-settings', 'qcom,aux-cfg7-settings', 'qcom,aux-cfg8-settings', 'qcom,aux-cfg9-settings', 'qcom,max-pclk-frequency-khz', 'qcom,ext-disp', 'qcom,usbplug-cc-gpio', 'reg-cam-base', 'regulator-names', 'gdscr-supply', 'refgen-supply', 'csi-vdd-voltage', 'mipi-csi-vdd-supply', 'src-clock-name', 'clock-cntl-level', 'gpios', 'gpio-req-tbl-num', 'gpio-req-tbl-flags', 'gpio-req-tbl-label', 'hw-thigh', 'hw-tlow', 'hw-tsu-sto', 'hw-tsu-sta', 'hw-thd-dat', 'hw-thd-sta', 'hw-tbuf', 'hw-scl-stretch-en', 'hw-trdhld', 'hw-tsp', 'cci-clk-src', 'iova-region-name', 'iova-region-start', 'iova-region-len', 'iova-region-id', 'qdss-phy-addr', 'qcom,secure-cb', 'num-hw-cdm', 'cdm-client-names', 'camss-supply', 'arch-compat', 'ife0-supply', 'clock-control-debugfs', 'clock-names-option', 'clocks-option', 'clock-rates-option', 'qcom,cam-cx-ipeak', 'ife1-supply', 'compat-hw-name', 'num-a5', 'num-ipe', 'num-bps', 'icp_pc_en', 'camss-vdd-supply', 'fw_name', 'ubwc-cfg', 'ipe0-vdd-supply', 'ipe1-vdd-supply', 'bps-vdd-supply', 'num-jpeg-enc', 'num-jpeg-dma', 'num-fd', 'camnoc-axi-min-ib-bw', 'control-camnoc-axi-clk', 'camnoc-bus-width', 'camnoc-axi-clk-bw-margin-perc', 'vdd-corners', 'vdd-corner-ahb-mapping', 'client-id-based', 'client-axi-port-names', 'client-bus-camnoc-based', 'qcom,axi-port-name', 'ib-bw-voting-needed', 'qcom,msm-bus-vector-dyn-vote', 'qcom,ion-heap-type', 'token', '#iommu-cells', 'qcom,dynamic', 'qcom,use-3-lvl-tables', 'qcom,disable-atos', '#global-interrupts', 'qcom,regulator-names', 'attach-impl-defs', 'qcom,skip-init', 'qcom,actlr', 'qcom,stream-id-range', 'qcom,psci-mode-shift', 'qcom,psci-mode-mask', 'qcom,clstr-tmr-add', 'qcom,psci-mode', 'qcom,entry-latency-us', 'qcom,exit-latency-us', 'qcom,min-residency-us', 'qcom,min-child-idx', 'qcom,is-reset', 'qcom,notify-rpm', 'qcom,ref-stddev', 'qcom,tmr-add', 'qcom,ref-premature-cnt', 'qcom,disable-ipi-prediction', 'qcom,cpu', 'qcom,psci-cpu-mode', 'qcom,use-broadcast-timer', 'qcom,num-records', 'bias-pull-down', 'output-high', 'bias-pull-up', 'bias-no-pull', 'bias-bus-hold', 'num-grp-pins', 'qcom,resource-name', 'qcom,set', 'qcom,init-voltage-level', 'regulator-cdev-supply', 'regulator-levels', 'qcom,init-voltage', 'pm6150l-s2-level-parent-supply', 'pm6150l-s2-level_ao-parent-supply', 'qcom,min-dropout-voltage-level', 'qcom,reg-resource-name', 'qcom,regulator-type', 'qcom,supported-modes', 'qcom,mode-threshold-currents', 'qcom,init-mode', 'pm6150_l17-parent-supply', 'qcom,send-defaults', 'regulator-enable-ramp-delay', 'coresight-name', 'qcom,usb-bam-support', 'qcom,hwctrl-set-support', 'qcom,set-byte-cntr-support', 'qcom,blk-size', 'arm,primecell-periphid', 'remote-endpoint', 'slave-mode', 'arm,buffer-size', 'coresight-ctis', 'coresight-csr', 'arm,default-sink', 'qcom,inst-id', 'qcom,tpda-atid', 'qcom,dsb-elem-size', 'qcom,cmb-elem-size', 'qcom,dummy-sink', 'qcom,timestamp-support', 'qcom,msr-fix-req', 'qcom,tupwr-disable', 'qcom,dummy-source', 'qcom,bc-elem-size', 'qcom,tc-elem-size', 'qcom,duplicate-funnel', 'qcom,proxy-clks', 'vddcx-supply', 'qcom,proxy-regs', 'qcom,tpdm-clks', 'qcom,tpdm-regs', 'tgu-steps', 'tgu-conditions', 'tgu-regs', 'tgu-timer-counters', 'USB3_GDSC-supply', 'dpdm-supply', 'qcom,use-pdc-interrupts', 'qcom,core-clk-rate', 'qcom,core-clk-rate-hs', 'qcom,num-gsi-evt-buffs', 'qcom,gsi-reg-offset', 'qcom,gsi-disable-io-coherency', 'qcom,dwc-usb3-msm-tx-fifo-size', 'qcom,pm-qos-latency', 'extcon', 'usb-phy', 'linux,sysdev_is_parent', 'snps,disable-clk-gating', 'snps,dis_u2_susphy_quirk', 'snps,dis_enblslpm_quirk', 'snps,has-lpm-erratum', 'snps,hird-threshold', 'snps,usb3_lpm_capable', 'usb-core-id', 'tx-fifo-resize', 'maximum-speed', 'dr_mode', 'qcom,usb-bam-fifo-baseaddr', 'qcom,usb-bam-num-pipes', 'qcom,disable-clk-gating', 'qcom,usb-bam-override-threshold', 'qcom,usb-bam-max-mbps-highspeed', 'qcom,usb-bam-max-mbps-superspeed', 'qcom,reset-bam-on-connect', 'qcom,usb-bam-mem-type', 'qcom,dir', 'qcom,pipe-num', 'qcom,peer-bam', 'qcom,peer-bam-physical-address', 'qcom,src-bam-pipe-index', 'qcom,dst-bam-pipe-index', 'qcom,data-fifo-offset', 'qcom,data-fifo-size', 'qcom,descriptor-fifo-offset', 'qcom,descriptor-fifo-size', 'qcom,efuse-bit-pos', 'qcom,efuse-num-bits', 'vdda18-supply', 'vdda33-supply', 'qcom,vdd-voltage-level', 'qcom,qusb-phy-reg-offset', 'qcom,qusb-phy-init-seq', 'qcom,qusb-phy-host-init-seq', 'phy_type', 'qcom,vbus-valid-override', 'qcom,qmp-phy-init-seq', 'qcom,qmp-phy-reg-offset', 'qcom,usb-audio-stream-id', 'qcom,usb-audio-intr-num', 'qcom,instance-id', 'qcom,qmi-dev-name', 'qcom,thermal-client-offset', 'qcom,bypass-client-list', 'qcom,msm-pcm-dsp-id', 'qcom,msm-pcm-low-latency', 'qcom,latency-level', 'qcom,destroy-cvd', 'qcom,msm-dai-q6-dev-id', 'qcom,msm-pcm-loopback-low-latency', 'qcom,msm-dai-q6-mi2s-dev-id', 'qcom,msm-mi2s-rx-lines', 'qcom,msm-mi2s-tx-lines', 'qcom,msm-dai-q6-meta-mi2s-dev-id', 'qcom,msm-mi2s-num-members', 'qcom,msm-mi2s-member-id', 'qcom,msm-dai-cdc-dma-dev-id', 'qcom,msm-dai-q6-slim-dev-id', 'qcom,subsys-name', 'qcom,smmu-version', 'qcom,smmu-enabled', 'qcom,smmu-sid-mask', 'qcom,mi2s-audio-intf', 'qcom,auxpcm-audio-intf', 'qcom,wcn-btfm', 'asoc-platform', 'asoc-platform-names', 'asoc-cpu', 'asoc-cpu-names', 'fsa4480-i2c-handle', 'qcom,msm-cpudai-auxpcm-mode', 'qcom,msm-cpudai-auxpcm-sync', 'qcom,msm-cpudai-auxpcm-frame', 'qcom,msm-cpudai-auxpcm-quant', 'qcom,msm-cpudai-auxpcm-num-slots', 'qcom,msm-cpudai-auxpcm-slot-mapping', 'qcom,msm-cpudai-auxpcm-data', 'qcom,msm-cpudai-auxpcm-pcm-clk-rate', 'qcom,msm-auxpcm-interface', 'qcom,msm-cpudai-afe-clk-ver', 'qcom,dba-bridge-chip', 'qcom,adsp-state', 'qcom,msm-cpudai-tdm-group-id', 'qcom,msm-cpudai-tdm-group-num-ports', 'qcom,msm-cpudai-tdm-group-port-id', 'qcom,msm-cpudai-tdm-clk-rate', 'qcom,msm-cpudai-tdm-clk-internal', 'qcom,msm-cpudai-tdm-sync-mode', 'qcom,msm-cpudai-tdm-sync-src', 'qcom,msm-cpudai-tdm-data-out', 'qcom,msm-cpudai-tdm-invert-sync', 'qcom,msm-cpudai-tdm-data-delay', 'qcom,msm-cpudai-tdm-dev-id', 'qcom,msm-cpudai-tdm-data-align', 'qcom,clk-div', 'qcom,clk-mult', 'qcom,codec-ext-clk-src', 'qcom,chipid', 'qcom,gpu-quirk-hfi-use-reg', 'qcom,gpu-quirk-secvid-set-once', 'qcom,idle-timeout', 'qcom,no-nap', 'qcom,highest-bank-bit', 'qcom,min-access-length', 'qcom,ubwc-mode', 'qcom,snapshot-size', 'qcom,gpu-qdss-stm', 'qcom,gpubw-dev', 'qcom,bus-control', 'qcom,pm-qos-active-latency', 'qcom,pm-qos-wakeup-latency', 'qcom,enable-ca-jump', 'qcom,ca-busy-penalty', 'qcom,gpu-speed-bin', 'qcom,mempool-page-size', 'qcom,mempool-allocate', 'qcom,mempool-reserved', 'qcom,speed-bin', 'qcom,initial-pwrlevel', 'qcom,ca-target-pwrlevel', 'qcom,gpu-freq', 'qcom,bus-freq', 'qcom,bus-min', 'qcom,bus-max', 'qcom,protect', 'qcom,micro-mmu-control', 'qcom,secure_align_mask', 'qcom,retention', 'qcom,hyp_secure_alloc', 'qcom,gpu-offset', 'qcom,gmu-freq', 'qcom,npubw-dev', 'qcom,npu-cxlimit-enable', 'vreg', 'bootargs', 'spi0', 'spi1', 'i2c0', 'i2c1', 'i2c2', 'serial0', 'hsuart0', 'sdhc1', 'sdhc2', 'ufshc1', 'swr0', 'swr1', 'swr2', 'busy-cost-data', 'idle-cost-data', 'parts', 'no-map', 'alloc-ranges', 'reusable', 'alignment', 'linux,cma-default', 'CPU0', 'L2_0', 'L3_0', 'L1_I_0', 'L1_D_0', 'L2_TLB_0', 'CPU1', 'L2_100', 'L1_I_100', 'L1_D_100', 'L2_TLB_100', 'CPU2', 'L2_200', 'L1_I_200', 'L1_D_200', 'L2_TLB_200', 'CPU3', 'L2_300', 'L1_I_300', 'L1_D_300', 'L2_TLB_300', 'CPU4', 'L2_400', 'L1_I_400', 'L1_D_400', 'L2_TLB_400', 'CPU5', 'L2_500', 'L1_I_500', 'L1_D_500', 'L2_TLB_500', 'CPU6', 'L2_600', 'L1_I_600', 'L1_D_600', 'L1_ITLB_600', 'L1_DTLB_600', 'L2_TLB_600', 'CPU7', 'L2_700', 'L1_I_700', 'L1_D_700', 'L1_ITLB_700', 'L1_DTLB_700', 'L2_TLB_700', 'soc', 'jtag_mm0', 'jtag_mm1', 'jtag_mm2', 'jtag_mm3', 'jtag_mm4', 'jtag_mm5', 'jtag_mm6', 'jtag_mm7', 'intc', 'pdc', 'mem_client_3_size', 'sleep_clk', 'clock_rpmh', 'clock_aop', 'clock_gcc', 'clock_camcc', 'clock_gpucc', 'clock_videocc', 'clock_dispcc', 'clock_npucc', 'clock_cpucc', 'lmh_dcvs0', 'lmh_dcvs1', 'cpucc_debug', 'mccc_debug', 'clock_debug', 'cpu_pmu', 'gpi_dma0', 'gpi_dma1', 'bluetooth', 'slim_aud', 'iommu_slim_aud_ctrl_cb', 'dai_slim', 'slim_qca', 'iommu_slim_qca_ctrl_cb', 'btfmslim_codec', 'wdog', 'eud', 'thermal_zones', 'pm6150_temp_alarm', 'pm6150_trip0', 'pm6150_trip1', 'ibat_lvl0', 'ibat_lvl1', 'vbat_lvl0', 'vbat_lvl1', 'vbat_lvl2', 'bcl_lvl0', 'bcl_lvl1', 'bcl_lvl2', 'soc_trip', 'pm6150l_temp_alarm', 'pm6150l_trip0', 'pm6150l_trip1', 'vph_lvl0', 'vph_lvl1', 'vph_lvl2', 'l_bcl_lvl0', 'l_bcl_lvl1', 'l_bcl_lvl2', 'gpu_trip', 'cpu0_config', 'cpu1_config', 'cpu2_config', 'cpu3_config', 'cpu4_config', 'cpu5_config', 'cpu6_0_config', 'cpu6_1_config', 'cpu7_0_config', 'cpu7_1_config', 'aoss_lowc', 'cpu_1_0_trip', 'npu_trip0', 'q6_hvx_trip0', 'q6_hvx_trip1', 'q6_hvx_trip2', 'batt_trip0', 'batt_trip1', 'batt_trip2', 'modem_trip0', 'batt_trip3', 'modem_trip1_hvx_trip', 'gold_trip', 'batt_trip4', 'skin_gpu_trip', 'modem_trip2', 'silver_trip', 'modem_trip3', 'tsens0', 'tsens1', 'dcc', 'llcc', 'LLCC_1', 'LLCC_2', 'apps_rsc', 'disp_rsc', 'cmd_db', 'tcsr_mutex_block', 'tcsr_mutex', 'apcs', 'apcs_glb', 'glink_modem', 'glink_adsp', 'glink_cdsp', 'msm_cdsp_rm', 'msm_hvx_rm', 'glink_spi_xprt_wdsp', 'qmp_npu0', 'qmp_npu1', 'qmp_aop', 'modem_smp2p_out', 'modem_smp2p_in', 'smp2p_ipa_1_out', 'smp2p_ipa_1_in', 'smp2p_wlan_1_in', 'adsp_smp2p_out', 'adsp_smp2p_in', 'smp2p_rdbg2_out', 'smp2p_rdbg2_in', 'sleepstate_smp2p_out', 'sleepstate_smp2p_in', 'cdsp_smp2p_out', 'cdsp_smp2p_in', 'smp2p_rdbg5_out', 'smp2p_rdbg5_in', 'smp2p_qvrexternal5_out', 'sdcc1_ice', 'sdhc_1', 'sdhc_2', 'qcom_seecom', 'qcom_smcinvoke', 'qcom_rng', 'ufs_ice', 'ufsphy_mem', 'ufshc_mem', 'qcom_cedev', 'qcom_msmhdcp', 'qcom_crypto', 'qcom_tzlog', 'spmi_bus', 'pm6150_revid', 'pm6150_vadc', 'pm6150_adc_tm', 'pm6150_misc', 'pm6150_charger', 'smb5_vbus', 'smb5_vconn', 'pm6150_pdphy', 'pm6150_qg', 'pm6150_bcl', 'bcl_soc', 'pm6150_tz', 'pm6150_clkdiv', 'pm6150_gpios', 'gpio1_afc_switch_default', 'wcd934x_mclk_default', 'pm6150_rtc', 'pm6150_vib', 'pm6150l_revid', 'pm6150l_tz', 'pm6150l_bcl', 'pm6150l_vadc', 'pm6150l_adc_tm', 'pm6150l_clkdiv', 'pm6150l_gpios', 'rid_adc_irq_default', 'gpio11_dig_out_default', 'disp_pins_default', 'nvm_therm_default', 'pm6150l_lcdb', 'lcdb_ldo_vreg', 'lcdb_ncp_vreg', 'lcdb_bst_vreg', 'flash_led', 'pm6150l_flash0', 'pm6150l_flash1', 'pm6150l_flash2', 'pm6150l_torch0', 'pm6150l_torch1', 'pm6150l_torch2', 'pm6150l_switch0', 'pm6150l_switch1', 'pm6150l_switch2', 'pm6150l_wled', 'wled_flash', 'wled_torch', 'wled_switch', 'pm6150l_lpg', 'pm6150l_pwm', 'pm6150l_rgb_led', 'pm6150a_amoled', 'oledb_vreg', 'ab_vreg', 'ibb_vreg', 'pm8009_gpios', 'pil_modem', 'icnss', 'ipa_hw', 'llcc_pmu', 'llcc_bw_opp_table', 'cpu_cpu_llcc_bw', 'cpu_cpu_llcc_bwmon', 'ddr_bw_opp_table', 'cpu_llcc_ddr_bw', 'cpu_llcc_ddr_bwmon', 'suspendable_ddr_bw_opp_table', 'cdsp_cdsp_l3_lat', 'cpu0_cpu_l3_lat', 'cpu0_cpu_l3_latmon', 'cpu6_cpu_l3_lat', 'cpu6_cpu_l3_latmon', 'cpu0_cpu_llcc_lat', 'cpu0_cpu_llcc_latmon', 'cpu6_cpu_llcc_lat', 'cpu6_cpu_llcc_latmon', 'cpu0_llcc_ddr_lat', 'cpu0_llcc_ddr_latmon', 'cpu6_llcc_ddr_lat', 'cpu6_llcc_ddr_latmon', 'cpu0_cpu_ddr_latfloor', 'cpu0_computemon', 'cpu6_cpu_ddr_latfloor', 'cpu6_computemon', 'npu_npu_ddr_bw', 'npu_npu_ddr_bwmon', 'ipa_smmu_ap', 'ipa_smmu_wlan', 'ipa_smmu_uc', 'keepalive_opp_table', 'snoc_cnoc_keepalive', 'bus_proxy_client', 'cx_ipeak_lm', 'pcie_0_gdsc', 'ufs_phy_gdsc', 'usb30_prim_gdsc', 'hlos1_vote_aggre_noc_mmu_audio_tbu_gdsc', 'hlos1_vote_aggre_noc_mmu_pcie_tbu_gdsc', 'hlos1_vote_aggre_noc_mmu_tbu1_gdsc', 'hlos1_vote_aggre_noc_mmu_tbu2_gdsc', 'hlos1_vote_mmnoc_mmu_tbu_hf0_gdsc', 'hlos1_vote_mmnoc_mmu_tbu_hf1_gdsc', 'hlos1_vote_mmnoc_mmu_tbu_sf_gdsc', 'bps_gdsc', 'ife_0_gdsc', 'ife_1_gdsc', 'ipe_0_gdsc', 'ipe_1_gdsc', 'titan_top_gdsc', 'mdss_core_gdsc', 'gpu_cx_hw_ctrl', 'gpu_gx_domain_addr', 'gpu_gx_sw_reset', 'gpu_cx_gdsc', 'gpu_gx_gdsc', 'mvsc_gdsc', 'mvs0_gdsc', 'mvs1_gdsc', 'npu_core_gdsc', 'ad_hoc_bus', 'rsc_apps', 'rsc_disp', 'bcm_acv', 'bcm_alc', 'bcm_mc0', 'bcm_sh0', 'bcm_mm0', 'bcm_mm1', 'bcm_sh2', 'bcm_sh3', 'bcm_mm2', 'bcm_mm3', 'bcm_sh5', 'bcm_sn0', 'bcm_sh8', 'bcm_sh10', 'bcm_ce0', 'bcm_ip0', 'bcm_cn0', 'bcm_qup0', 'bcm_sn1', 'bcm_sn2', 'bcm_sn4', 'bcm_sn9', 'bcm_sn11', 'bcm_sn12', 'bcm_sn14', 'bcm_sn15', 'bcm_acv_display', 'bcm_alc_display', 'bcm_mc0_display', 'bcm_sh0_display', 'bcm_mm0_display', 'bcm_mm1_display', 'bcm_mm2_display', 'bcm_mm3_display', 'fab_aggre1_noc', 'fab_aggre2_noc', 'fab_camnoc_virt', 'fab_compute_noc', 'fab_config_noc', 'fab_dc_noc', 'fab_gem_noc', 'fab_ipa_virt', 'fab_mc_virt', 'fab_mmss_noc', 'fab_system_noc', 'fab_gem_noc_display', 'fab_mc_virt_display', 'fab_mmss_noc_display', 'mas_qhm_a1noc_cfg', 'mas_qhm_qup_center', 'mas_qhm_tsif', 'mas_xm_emmc', 'mas_xm_sdc2', 'mas_xm_sdc4', 'mas_xm_ufs_mem', 'mas_qhm_a2noc_cfg', 'mas_qhm_qdss_bam', 'mas_qhm_qup_north', 'mas_qnm_cnoc', 'mas_qxm_crypto', 'mas_qxm_ipa', 'mas_xm_pcie3_0', 'mas_xm_qdss_etr', 'mas_xm_usb3_0', 'mas_qxm_camnoc_hf0_uncomp', 'mas_qxm_camnoc_rt_uncomp', 'mas_qxm_camnoc_sf_uncomp', 'mas_qxm_camnoc_nrt_uncomp', 'mas_qnm_npu', 'mas_qhm_spdm', 'mas_qnm_snoc', 'mas_xm_qdss_dap', 'mas_qhm_cnoc_dc_noc', 'mas_acm_apps', 'mas_acm_sys_tcu', 'mas_qhm_gemnoc_cfg', 'mas_qnm_cmpnoc', 'mas_qnm_mnoc_hf', 'mas_qnm_mnoc_sf', 'mas_qnm_pcie', 'mas_qnm_snoc_gc', 'mas_qnm_snoc_sf', 'mas_qxm_gpu', 'mas_ipa_core_master', 'mas_llcc_mc', 'mas_qhm_mnoc_cfg', 'mas_qxm_camnoc_hf', 'mas_qxm_camnoc_nrt', 'mas_qxm_camnoc_rt', 'mas_qxm_camnoc_sf', 'mas_qxm_mdp0', 'mas_qxm_mdp1', 'mas_qxm_rot', 'mas_qxm_venus0', 'mas_qxm_venus1', 'mas_qxm_venus_arm9', 'mas_qhm_snoc_cfg', 'mas_qnm_aggre1_noc', 'mas_qnm_aggre2_noc', 'mas_qnm_gemnoc', 'mas_qxm_pimem', 'mas_xm_gic', 'mas_alc', 'mas_qnm_mnoc_hf_display', 'mas_qnm_mnoc_sf_display', 'mas_llcc_mc_display', 'mas_qxm_mdp0_display', 'mas_qxm_mdp1_display', 'mas_qxm_rot_display', 'slv_qns_a1noc_snoc', 'slv_srvc_aggre1_noc', 'slv_qns_a2noc_snoc', 'slv_qns_pcie_gemnoc', 'slv_srvc_aggre2_noc', 'slv_qns_camnoc_uncomp', 'slv_qns_cdsp_gemnoc', 'slv_qhs_a1_noc_cfg', 'slv_qhs_a2_noc_cfg', 'slv_qhs_ahb2phy_north', 'slv_qhs_ahb2phy_south', 'slv_qhs_ahb2phy_west', 'slv_qhs_aop', 'slv_qhs_aoss', 'slv_qhs_camera_cfg', 'slv_qhs_camera_nrt_throttle_cfg', 'slv_qhs_camera_rt_throttle_cfg', 'slv_qhs_clk_ctl', 'slv_qhs_compute_dsp_cfg', 'slv_qhs_cpr_cx', 'slv_qhs_cpr_mx', 'slv_qhs_crypto0_cfg', 'slv_qhs_ddrss_cfg', 'slv_qhs_display_cfg', 'slv_qhs_display_throttle_cfg', 'slv_qhs_emmc_cfg', 'slv_qhs_glm', 'slv_qhs_gpuss_cfg', 'slv_qhs_imem_cfg', 'slv_qhs_ipa', 'slv_qhs_mnoc_cfg', 'slv_qhs_pcie_cfg', 'slv_qhs_pdm', 'slv_qhs_pimem_cfg', 'slv_qhs_prng', 'slv_qhs_qdss_cfg', 'slv_qhs_qupv3_center', 'slv_qhs_qupv3_north', 'slv_qhs_sdc2', 'slv_qhs_sdc4', 'slv_qhs_snoc_cfg', 'slv_qhs_spdm', 'slv_qhs_tcsr', 'slv_qhs_tlmm_north', 'slv_qhs_tlmm_south', 'slv_qhs_tlmm_west', 'slv_qhs_tsif', 'slv_qhs_ufs_mem_cfg', 'slv_qhs_usb3_0', 'slv_qhs_venus_cfg', 'slv_qhs_venus_cvp_throttle_cfg', 'slv_qhs_venus_throttle_cfg', 'slv_qhs_vsense_ctrl_cfg', 'slv_qns_cnoc_a2noc', 'slv_srvc_cnoc', 'slv_qhs_gemnoc', 'slv_qhs_llcc', 'slv_qhs_mdsp_ms_mpu_cfg', 'slv_qns_gem_noc_snoc', 'slv_qns_llcc', 'slv_srvc_gemnoc', 'slv_ipa_core_slave', 'slv_ebi', 'slv_qns2_mem_noc', 'slv_qns_mem_noc_hf', 'slv_srvc_mnoc', 'slv_qhs_apss', 'slv_qns_cnoc', 'slv_qns_gemnoc_gc', 'slv_qns_gemnoc_sf', 'slv_qxs_imem', 'slv_qxs_pimem', 'slv_srvc_snoc', 'slv_xs_qdss_stm', 'slv_xs_sys_tcu_cfg', 'slv_qns_llcc_display', 'slv_ebi_display', 'slv_qns2_mem_noc_display', 'slv_qns_mem_noc_hf_display', 'qupv3_0', 'iommu_qupv3_0_geni_se_cb', 'qupv3_se0_i2c', 'qupv3_se1_i2c', 'qupv3_se2_i2c', 'qupv3_se3_i2c', 'qupv3_se4_i2c', 'qupv3_se3_4uart', 'qupv3_se4_4uart', 'qupv3_se0_spi', 'qupv3_se1_spi', 'qupv3_se3_spi', 'qupv3_se4_spi', 'qupv3_1', 'iommu_qupv3_1_geni_se_cb', 'qupv3_se8_2uart', 'qupv3_se6_i2c', 'qupv3_se7_i2c', 'qupv3_se8_i2c', 'qupv3_se9_i2c', 'fsa4480', 'qupv3_se10_i2c', 'qupv3_se11_i2c', 'qupv3_se10_4uart', 'qupv3_se11_4uart', 'qupv3_se6_spi', 'qupv3_se7_spi', 'qupv3_se8_spi', 'qupv3_se10_spi', 'qupv3_se11_spi', 'msm_vidc0', 'msm_vidc1', 'mdss_dsi0_pll', 'mdss_dsi1_pll', 'mdss_dp_pll', 'mdss_mdp', 'smmu_sde_sec', 'sde_rscc', 'mdss_rotator', 'rot_reg', 'smmu_rot_unsec', 'smmu_rot_sec', 'mdss_dsi0', 'mdss_dsi1', 'mdss_dsi_phy0', 'mdss_dsi_phy1', 'ext_disp', 'ext_disp_audio_codec', 'sde_dp', 'cam_csiphy0', 'cam_csiphy1', 'cam_csiphy2', 'cam_csiphy3', 'cam_cci0', 'i2c_freq_100Khz_cci0', 'i2c_freq_400Khz_cci0', 'i2c_freq_custom_cci0', 'i2c_freq_1Mhz_cci0', 'cam_cci1', 'i2c_freq_100Khz_cci1', 'i2c_freq_400Khz_cci1', 'i2c_freq_custom_cci1', 'i2c_freq_1Mhz_cci1', 'ife_iova_mem_map', 'jpeg_iova_mem_map', 'icp_iova_mem_map', 'cpas_cdm_iova_mem_map', 'fd_iova_mem_map', 'lrme_iova_mem_map', 'cam_csid0', 'cam_vfe0', 'cam_csid1', 'cam_vfe1', 'cam_csid_lite0', 'cam_vfe_lite0', 'cam_a5', 'cam_ipe0', 'cam_ipe1', 'cam_bps', 'cam_jpeg_enc', 'cam_jpeg_dma', 'cam_fd', 'cam_lrme', 'system_heap', 'kgsl_smmu', 'apps_smmu', 'anoc_1_tbu', 'anoc_2_tbu', 'mnoc_hf_0_tbu', 'mnoc_hf_1_tbu', 'mnoc_sf_0_tbu', 'compute_dsp_0_tbu', 'adsp_tbu', 'anoc_1_pcie_tbu', 'tlmm', 'ufs_dev_reset_assert', 'ufs_dev_reset_deassert', 'qupv3_se0_i2c_pins', 'qupv3_se0_i2c_active', 'qupv3_se0_i2c_sleep', 'qupv3_se0_spi_pins', 'qupv3_se0_spi_active', 'qupv3_se0_spi_sleep', 'qupv3_se1_i2c_pins', 'qupv3_se1_i2c_active', 'qupv3_se1_i2c_sleep', 'qupv3_se1_spi_pins', 'qupv3_se1_spi_active', 'qupv3_se1_spi_sleep', 'qupv3_se2_i2c_pins', 'qupv3_se2_i2c_active', 'qupv3_se2_i2c_sleep', 'nfc_int_active', 'nfc_int_suspend', 'nfc_enable_active', 'nfc_enable_suspend', 'nfc_clk_req_active', 'nfc_clk_req_suspend', 'qupv3_se3_i2c_pins', 'qupv3_se3_i2c_active', 'qupv3_se3_i2c_sleep', 'qupv3_se3_4uart_pins', 'qupv3_se3_ctsrx', 'qupv3_se3_rts', 'qupv3_se3_tx', 'qupv3_se3_spi_pins', 'qupv3_se3_spi_active', 'qupv3_se3_spi_sleep', 'fpc_reset_low', 'fpc_reset_high', 'fpc_int_low', 'qupv3_se4_i2c_pins', 'qupv3_se4_i2c_active', 'qupv3_se4_i2c_sleep', 'smb1390_i2c', 'smb1390_i2c_active', 'qupv3_se4_4uart_pins', 'qupv3_se4_ctsrx', 'qupv3_se4_rts', 'qupv3_se4_tx', 'qupv3_se4_spi_pins', 'qupv3_se4_spi_active', 'qupv3_se4_spi_sleep', 'qupv3_se6_i2c_pins', 'qupv3_se6_i2c_active', 'qupv3_se6_i2c_sleep', 'qupv3_se6_spi_pins', 'qupv3_se6_spi_active', 'qupv3_se6_spi_sleep', 'qupv3_se7_i2c_pins', 'qupv3_se7_i2c_active', 'qupv3_se7_i2c_sleep', 'qupv3_se7_spi_pins', 'qupv3_se7_spi_active', 'qupv3_se7_spi_sleep', 'qupv3_se8_i2c_pins', 'qupv3_se8_i2c_active', 'qupv3_se8_i2c_sleep', 'qupv3_se8_2uart_pins', 'qupv3_se8_2uart_active', 'qupv3_se8_2uart_sleep', 'qupv3_se8_spi_pins', 'qupv3_se8_spi_active', 'qupv3_se8_spi_sleep', 'qupv3_se9_i2c_pins', 'qupv3_se9_i2c_active', 'qupv3_se9_i2c_sleep', 'qupv3_se10_i2c_pins', 'qupv3_se10_i2c_active', 'qupv3_se10_i2c_sleep', 'qupv3_se10_4uart_pins', 'qupv3_se10_ctsrx', 'qupv3_se10_rts', 'qupv3_se10_tx', 'qupv3_se10_spi_pins', 'qupv3_se10_spi_active', 'qupv3_se10_spi_sleep', 'qupv3_se11_i2c_pins', 'qupv3_se11_i2c_active', 'qupv3_se11_i2c_sleep', 'qupv3_se11_4uart_pins', 'qupv3_se11_ctsrx', 'qupv3_se11_rts', 'qupv3_se11_tx', 'qupv3_se11_spi_pins', 'qupv3_se11_spi_active', 'qupv3_se11_spi_sleep', 'sde_te_active', 'sde_te_suspend', 'sde_te1_active', 'sde_te1_suspend', 'sde_dp_aux_active', 'sde_dp_aux_suspend', 'sde_dp_usbplug_cc_active', 'sde_dp_usbplug_cc_suspend', 'wsa_swr_clk_sleep', 'wsa_swr_clk_active', 'wsa_swr_data_sleep', 'wsa_swr_data_active', 'spkr_1_sd_n_sleep', 'spkr_1_sd_n_active', 'spkr_2_sd_n_sleep', 'spkr_2_sd_n_active', 'wcd_intr_default', 'fsa_usbc_ana_en', 'cci0_active', 'cci0_suspend', 'cci1_active', 'cci1_suspend', 'cci2_active', 'cci2_suspend', 'cam_sensor_mclk0_active', 'cam_sensor_mclk0_suspend', 'cam_sensor_mclk1_active', 'cam_sensor_mclk1_suspend', 'cam_sensor_mclk2_active', 'cam_sensor_mclk2_suspend', 'cam_sensor_mclk3_active', 'cam_sensor_mclk3_suspend', 'sdc1_clk_on', 'sdc1_clk_off', 'sdc1_cmd_on', 'sdc1_cmd_off', 'sdc1_data_on', 'sdc1_data_off', 'sdc1_rclk_on', 'sdc1_rclk_off', 'sdc2_clk_on', 'sdc2_clk_off', 'sdc2_cmd_on', 'sdc2_cmd_off', 'sdc2_data_on', 'sdc2_data_off', 'sdc2_cd_on', 'sdc2_cd_off', 'ts_active', 'ts_int_suspend', 'ts_reset_suspend', 'ts_release', 'VDD_GFX_LEVEL', 'S2A_LEVEL', 'pm6150_s2_level', 'VDD_MX_LEVEL', 'S3A_LEVEL', 'pm6150_s3_level', 'VDD_MX_LEVEL_AO', 'S3A_LEVEL_AO', 'pm6150_s3_level_ao', 'mx_cdev', 'S1C', 'pm6150l_s1', 'VDD_CX_LEVEL', 'S2C_LEVEL', 'pm6150l_s2_level', 'VDD_CX_LEVEL_AO', 'S2C_LEVEL_AO', 'pm6150l_s2_level_ao', 'cx_cdev', 'VDD_MSS_LEVEL', 'S7C_LEVEL', 'pm6150l_s7_level', 'S8C', 'pm6150l_s8', 'S1F', 'pm8009_s1', 'S2F', 'pm8009_s2', 'L1A', 'pm6150_l1', 'L2A', 'pm6150_l2', 'L3A', 'pm6150_l3', 'L4A', 'pm6150_l4', 'L5A', 'pm6150_l5', 'L6A', 'pm6150_l6', 'LPI_MX_LEVEL', 'L7A_LEVEL', 'pm6150_l7_level', 'LPI_CX_LEVEL', 'L8A_LEVEL', 'pm6150_l8_level', 'WCSS_CX', 'L9A', 'pm6150_l9', 'L10A', 'pm6150_l10', 'L11A', 'pm6150_l11', 'L12A', 'pm6150_l12', 'L13A', 'pm6150_l13', 'L14A', 'pm6150_l14', 'L15A', 'pm6150_l15', 'L16A', 'pm6150_l16', 'L17A', 'pm6150_l17', 'L18A', 'pm6150_l18', 'L19A', 'pm6150_l19', 'L1C', 'pm6150l_l1', 'L2C', 'pm6150l_l2', 'L3C', 'pm6150l_l3', 'L4C', 'pm6150l_l4', 'L5C', 'pm6150l_l5', 'L6C', 'pm6150l_l6', 'L7C', 'pm6150l_l7', 'L8C', 'pm6150l_l8', 'L9C', 'pm6150l_l9', 'L10C', 'pm6150l_l10', 'L11C', 'pm6150l_l11', 'BOB', 'pm6150l_bob', 'BOB_AO', 'pm6150l_bob_ao', 'L1F', 'pm8009_l1', 'L2F', 'pm8009_l2', 'L4F', 'pm8009_l4', 'L5F', 'pm8009_l5', 'L6F', 'pm8009_l6', 'L7F', 'pm8009_l7', 'refgen', 'replicator_qdss', 'replicator_out_tmc_etr', 'replicator_out_replicator1_in', 'replicator_in_tmc_etf', 'replicator_qdss1', 'replicator1_out_funnel_swao', 'replicator1_in_replicator_out', 'tmc_etr_in_replicator', 'tmc_etf_out_replicator', 'tmc_etf_in_funnel_merg', 'funnel_merg_out_tmc_etf', 'funnel_merg_in_funnel_in0', 'funnel_merg_in_funnel_in1', 'funnel_merg_in_funnel_in2', 'funnel_in0_out_funnel_merg', 'funnel_in0_in_tpdm_lpass', 'funnel_in0_in_audio_etm0', 'funnel_in0_in_funnel_qatb', 'funnel_in0_in_stm', 'audio_etm0_out_funnel_in0', 'funnel_in1_out_funnel_merg', 'funnel_in1_in_modem_etm0', 'funnel_in1_in_replicator_swao', 'funnel_in1_in_funnel_modem', 'funnel_modem_out_funnel_in1', 'funnel_modem_in_tpda_modem_0', 'funnel_modem_in_tpda_modem_1', 'tpda_modem0', 'tpda_modem_0_out_funnel_modem', 'tpda_modem_0_in_tpdm_modem_0', 'tpda_modem1', 'tpda_modem_1_out_funnel_modem', 'tpda_modem_1_in_tpdm_modem_1', 'tpdm_modem0', 'tpdm_modem_0_out_tpda_modem_0', 'tpdm_modem1', 'tpdm_modem_1_out_tpda_modem_1', 'modem_etm0_out_funnel_in1', 'dummy_eud', 'eud_in_replicator_swao', 'replicator_swao_out_eud', 'replicator_swao_out_funnel_in1', 'replicator_swao_in_tmc_etf_swao', 'tmc_etf_swao_out_replicator_swao', 'tmc_etf_swao_in_funnel_swao', 'swao_csr', 'funnel_swao_out_tmc_etf_swao', 'funnel_swao_in_replicator1_out', 'funnel_swao_in_tpda_swao', 'tpda_swao_out_funnel_swao', 'tpda_swao_in_tpdm_swao0', 'tpda_swao_in_tpdm_swao1', 'tpdm_swao0_out_tpda_swao', 'tpdm_swao1_out_tpda_swao', 'funnel_in2_out_funnel_merg', 'funnel_in2_in_funnel_apss_merg', 'funnel_apss_merg_out_funnel_in2', 'funnel_apss_merg_in_funnel_apss', 'funnel_apss_merg_in_tpda_olc', 'funnel_apss_merg_in_tpda_llm_silver', 'funnel_apss_merg_in_tpda_llm_gold', 'funnel_apss_merg_in_tpda_apss', 'tpda_olc_out_funnel_apss_merg', 'tpda_olc_in_tpdm_olc', 'tpdm_olc_out_tpda_olc', 'tpda_apss_out_funnel_apss_merg', 'tpda_apss_in_tpdm_apss', 'tpdm_apss_out_tpda_apss', 'tpda_llm_silver_out_funnel_apss_merg', 'tpda_llm_silver_in_tpdm_llm_silver', 'tpdm_llm_silver_out_tpda_llm_silver', 'tpda_llm_gold_out_funnel_apss_merg', 'tpda_llm_gold_in_tpdm_llm_gold', 'tpdm_llm_gold_out_tpda_llm_gold', 'funnel_apss_out_funnel_apss_merg', 'funnel_apss_in_etm0', 'funnel_apss_in_etm1', 'funnel_apss_in_etm2', 'funnel_apss_in_etm3', 'funnel_apss_in_etm4', 'funnel_apss_in_etm5', 'funnel_apss_in_etm6', 'funnel_apss_in_etm7', 'etm0_out_funnel_apss', 'etm1_out_funnel_apss', 'etm2_out_funnel_apss', 'etm3_out_funnel_apss', 'etm4_out_funnel_apss', 'etm5_out_funnel_apss', 'etm6_out_funnel_apss', 'etm7_out_funnel_apss', 'stm_out_funnel_in0', 'funnel_qatb_out_funnel_in0', 'funnel_qatb_in_tpda', 'funnel_qatb_in_funnel_dl_south_1', 'funnel_qatb_in_funnel_turing_1', 'funnel_dl_south_1_out_funnel_qatb', 'funnel_dl_south_1_in_tpdm_wcss', 'tpdm_lpass_out_funnel_in0', 'tpdm_wcss_out_funnel_dl_south_1', 'tpda_out_funnel_qatb', 'tpda_in_funnel_dl_mm', 'tpda_in_tpdm_dl_center', 'tpda_in_funnel_dl_south', 'tpda_in_funnel_turing', 'tpda_in_funnel_ddr_0', 'tpda_in_funnel_gfx', 'tpda_in_tpdm_vsense', 'tpda_in_tpdm_prng', 'tpda_in_tpdm_north', 'tpda_in_tpdm_qm', 'tpda_in_tpdm_pimem', 'tpda_in_tpdm_npu', 'tpda_in_tpdm_center', 'tpda_in_tpdm_qdss', 'tpdm_qdss_out_tpda', 'funnel_dl_mm_out_tpda', 'funnel_dl_mm_in_tpdm_dl_mm', 'tpdm_dl_mm_out_funnel_dl_mm', 'tpdm_dl_center_out_tpda', 'funnel_dl_south_out_tpda', 'funnel_dl_south_in_tpdm_dl_south', 'tpdm_dl_south_out_funnel_dl_south', 'funnel_turing_out_tpda', 'funnel_turing_in_tpdm_turing', 'funnel_turing1', 'funnel_turing_1_out_funnel_qatb', 'funnel_turing_1_in_turing_etm0', 'turing_etm0_out_funnel_turing_1', 'tpdm_turing_out_funnel_turing', 'funnel_ddr_0_out_tpda', 'funnel_ddr_0_in_tpdm_ddr', 'tpdm_ddr_out_funnel_ddr_0', 'funnel_gfx_out_tpda', 'funnel_gfx_in_tpdm_gfx', 'tpdm_gfx_out_funnel_gfx', 'tpdm_vsense_out_tpda', 'tpdm_prng_out_tpda', 'tpdm_north_out_tpda', 'tpdm_qm_out_tpda', 'tpdm_pimem_out_tpda', 'tpdm_center_out_tpda', 'hwevent', 'cti0_apss', 'cti1_apss', 'cti2_apss', 'cti0_ddr0', 'cti1_ddr0', 'cti0_ddr1', 'cti1_ddr1', 'cti2_ddr1', 'cti0_dlmm', 'cti1_dlmm', 'cti0_dlct', 'cti1_dlct', 'cti0_wcss', 'cti1_wcss', 'cti2_wcss', 'cti_mss_q6', 'cti_turing', 'cti0_swao', 'cti1_swao', 'cti2_swao', 'cti3_swao', 'cti_aop_m3', 'cti_titan', 'cti_venus_arm9', 'cti0', 'cti1', 'cti2', 'cti3', 'cti4', 'cti5', 'cti6', 'cti7', 'cti8', 'cti9', 'cti10', 'cti11', 'cti12', 'cti13', 'cti14', 'cti15', 'ipcb_tgu', 'tpdm_npu_out_tpda', 'usb0', 'qusb_phy0', 'usb_qmp_dp_phy', 'usb_nop_phy', 'modem_pa', 'modem_proc', 'modem_current', 'modem_skin', 'modem_vdd', 'adsp_vdd', 'cdsp_vdd', 'cxip_cdev', 'pcm0', 'routing', 'compr', 'pcm1', 'pcm2', 'pcm_noirq', 'trans_loopback', 'compress', 'voip', 'voice', 'stub_codec', 'afe', 'dai_hdmi', 'dai_hdmi_ms', 'dai_dp', 'loopback1', 'pcm_dtmf', 'msm_dai_mi2s', 'dai_mi2s0', 'dai_mi2s1', 'dai_mi2s2', 'dai_mi2s3', 'dai_mi2s4', 'dai_mi2s5', 'dai_meta_mi2s0', 'dai_meta_mi2s1', 'msm_dai_cdc_dma', 'wsa_cdc_dma_0_rx', 'wsa_cdc_dma_0_tx', 'wsa_cdc_dma_1_rx', 'wsa_cdc_dma_1_tx', 'wsa_cdc_dma_2_tx', 'va_cdc_dma_0_tx', 'va_cdc_dma_1_tx', 'va_cdc_dma_2_tx', 'rx_cdc_dma_0_rx', 'rx_cdc_dma_1_rx', 'rx_cdc_dma_2_rx', 'rx_cdc_dma_3_rx', 'rx_cdc_dma_4_rx', 'rx_cdc_dma_5_rx', 'rx_cdc_dma_6_rx', 'rx_cdc_dma_7_rx', 'tx_cdc_dma_0_tx', 'tx_cdc_dma_1_tx', 'tx_cdc_dma_2_tx', 'tx_cdc_dma_3_tx', 'tx_cdc_dma_4_tx', 'tx_cdc_dma_5_tx', 'lsm', 'sb_0_rx', 'sb_0_tx', 'sb_1_rx', 'sb_1_tx', 'sb_2_rx', 'sb_2_tx', 'sb_3_rx', 'sb_3_tx', 'sb_4_rx', 'sb_4_tx', 'sb_5_tx', 'sb_5_rx', 'sb_6_rx', 'sb_7_rx', 'sb_7_tx', 'sb_8_rx', 'sb_8_tx', 'sb_9_rx', 'sb_9_tx', 'bt_sco_rx', 'bt_sco_tx', 'int_fm_rx', 'int_fm_tx', 'afe_pcm_rx', 'afe_pcm_tx', 'afe_proxy_rx', 'afe_proxy_tx', 'incall_record_rx', 'incall_record_tx', 'incall_music_rx', 'incall_music_2_rx', 'usb_audio_rx', 'usb_audio_tx', 'hostless', 'audio_apr', 'msm_audio_ion', 'q6core', 'bolero', 'va_macro', 'tx_macro', 'rx_macro', 'wsa_macro', 'sm6150_snd', 'dai_pri_auxpcm', 'dai_sec_auxpcm', 'dai_tert_auxpcm', 'dai_quat_auxpcm', 'dai_quin_auxpcm', 'dai_sen_auxpcm', 'hdmi_dba', 'tdm_pri_rx', 'dai_pri_tdm_rx_0', 'tdm_pri_tx', 'dai_pri_tdm_tx_0', 'tdm_sec_rx', 'dai_sec_tdm_rx_0', 'tdm_sec_tx', 'dai_sec_tdm_tx_0', 'tdm_tert_rx', 'dai_tert_tdm_rx_0', 'tdm_tert_tx', 'dai_tert_tdm_tx_0', 'tdm_quat_rx', 'dai_quat_tdm_rx_0', 'tdm_quat_tx', 'dai_quat_tdm_tx_0', 'tdm_quin_rx', 'dai_quin_tdm_rx_0', 'tdm_quin_tx', 'dai_quin_tdm_tx_0', 'tdm_sen_rx', 'dai_sen_tdm_rx_0', 'tdm_sen_tx', 'dai_sen_tdm_tx_0', 'dai_pri_spdif_rx', 'dai_pri_spdif_tx', 'dai_sec_spdif_rx', 'dai_sec_spdif_tx', 'afe_loopback_tx', 'lpass_core_hw_vote', 'pil_gpu', 'msm_bus', 'gpu_bw_tbl', 'gpubw', 'msm_gpu', 'kgsl_msm_iommu', 'gfx3d_user', 'gfx3d_secure', 'gmu', 'gmu_user', 'gmu_kernel', 'msm_npu', 'aliases', 'energy_costs', 'CPU_COST_0', 'CPU_COST_1', 'CLUSTER_COST_0', 'CLUSTER_COST_1', 'firmware', 'android', 'shared_meta', 'reserved_memory', 'hyp_region', 'xbl_aop_mem', 'sec_apps_mem', 'smem_region', 'removed_region', 'pil_camera_mem', 'pil_modem_mem', 'pil_video_mem', 'pil_cdsp_mem', 'pil_adsp_mem', 'wlan_msa_mem', 'npu_mem', 'pil_ipa_fw_mem', 'pil_ipa_gsi_mem', 'pil_gpu_mem', 'qseecom_mem', 'cdsp_sec_mem', 'qseecom_ta_mem', 'secure_display_memory', 'cont_splash_memory', 'disp_rdump_memory', 'dfps_data_memory', 'dump_mem']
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
        # ---- task1: FDT header fields (big-endian) ----
        dtb212 = dec.unused_data
        fh212 = struct.unpack_from(">10I", dtb212, 0)
        print(f"KDTB hdr={[hex(x) for x in fh212]} len={len(dtb212)}")
        print("KDTB-VERDICT plainly: appended DTB header magic d00dfeed, totalsize 388050 == unused-data length, struct@56, strings@352328, rsvmap@40, version 17, last_comp 16, cpuid 0, strings size 0x8b8a, struct size 0x56010")
        ck(fh212 == KDTBHDR_EXPECT and fh212[1] == len(dtb212) == 388050, "kernel DTB header verbatim (@unused_data, totalsize==len)")
        # ---- task2: block layout tiling ----
        _mg, _tot, offstr212, offstrings212, offrsv212, _v, _lv, _cpu, szstrings212, szstruct212 = fh212
        tiling212 = (offrsv212, 16, offstr212, offstr212 + szstruct212, offstrings212, offstrings212 + szstrings212,
                     dtb212[offrsv212:offrsv212 + 16], struct.unpack_from(">QQ", dtb212, offrsv212))
        print(f"KDTBLAY rsv@{offrsv212} struct@{offstr212}+{szstruct212} strings@{offstrings212}+{szstrings212} rsv_entry={tiling212[7]}")
        print("KDTBLAY-VERDICT plainly: 40B header + 16B mem-reserve terminator (0,0) + struct block + strings block tile totalsize exactly with no gaps")
        ck(tiling212 == KDTBLAY_EXPECT and offrsv212 == 40 and offstr212 == 56 and szstrings212 + offstrings212 == fh212[1],
           "kernel DTB layout tiling verbatim (header/rsv/struct/strings)")
        # ---- task3: struct token head/tail ----
        sb212 = dtb212[offstr212:offstr212 + szstruct212]
        head212 = struct.unpack_from(">8I", sb212, 0)
        tail212 = struct.unpack_from(">4I", sb212, len(sb212) - 16)
        print(f"KDTBTOK head={[hex(x) for x in head212]} tail={[hex(x) for x in tail212]}")
        print("KDTBTOK-VERDICT plainly: struct starts BEGIN_NODE with empty root name then PROP len4 nameoff0 data2 (#address-cells), second PROP follows; struct ends with FDT_END token 9")
        ck(head212 == KDTBHEAD_EXPECT and tail212[-1] == 9 and tail212 == KDTBTAIL_EXPECT, "kernel DTB struct tokens head/tail verbatim")
        # ---- task4: strings block ----
        strs212 = dtb212[offstrings212:offstrings212 + szstrings212].split(bytes([0]))
        strnames212 = [s212.decode("ascii", "replace") for s212 in strs212[:-1]]
        print(f"KDTBSTR n={len(strnames212)} first8={strnames212[:8]} last={strnames212[-1]}")
        print("KDTBSTR-VERDICT plainly: 2155 NUL-terminated strings; first are #address-cells/#size-cells/model/compatible/qcom,msm-id/...; block ends with final NUL")
        ck(strnames212 == KDTBSTRINGS_EXPECT and strs212[-1] == b"", "kernel DTB strings verbatim x2155")
        # ---- task5: baseline + fuzz ----
        pt = panel_tokens(pe); spt = sp_tokens(pe)
        print(f"BASELINE sha={sha(pe)} bodies_n={len(bodies)} panel_distinct={len(pt)} kdtb_total={fh212[1]} "
              f"nstrings={len(strnames212)}")
        ck(sha(pe) == DD_PE_SHA and bodies == BODIES_EXPECT and len(pt) == 68
           and fh212 == KDTBHDR_EXPECT and strnames212 == KDTBSTRINGS_EXPECT and spt == SP_TOKENS_EXPECT,
           "unmutated baseline (scratch copy) reproduces PE sha+token counts verbatim")
        master = random.Random(0xD212)
        print(f"FUZZ-START Random(0xD212)=Random({0xD212}) cases=12 per-case-timeout=2s wall<=45s region=173700-250000 scratch={SCRATCH}")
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
        print(f"FUZZ-SUMMARY cases=12 ok={ok_cases} violations={len(violations)} records={violations} elapsed={elapsed:.3f}s budget<=45s master=Random(0xD212)")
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
        print(f"IMG_SHA={IMG_SHA} DD_PE={DD_PE_SHA} DD_PE_LEN={len(pe)} BODIES_N={len(bodies)} PANEL_DISTINCT={len(pt)} FUZZMASTER=Random(0xD212)")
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
