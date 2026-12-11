/*
 * IORT: FIXED-GROUP binary patched. Kept nodes: SMMU 0x15000000, SMMU 0x05040000,
 * \_SB.GPU0, \_SB.SDC2, \_SB.URS0, \_SB.UFS0, \_SB.URS0.USB0 (retargeted from \_SB.USB0).
 * Dropped: PCI RC node + JPGE/ARPC/IPA/USBA/NPU0/QDSS/ADSP.ADCM/QUP/GPU0.AVS0/AMSS.QWLN.
 * WARNING: iasl 20251212 template recompilation TRUNCATES Device Name fields in named-
 * component nodes (verified: \_SB.GPU0 -> \_S). Do NOT regenerate shipped IORT.aml from
 * this file; shipped IORT.aml is a byte patch of pristine. This file is the readable record.
 */
/*
 * Intel ACPI Component Architecture
 * AML/ASL+ Disassembler version 20251212 (64-bit version)
 * Copyright (c) 2000 - 2025 Intel Corporation
 * 
 * Disassembly of tmp/phase-moorea/Silicium-ACPI/Silicon/Qualcomm/Moorea/IORT.aml
 *
 * ACPI Data Table [IORT]
 *
 * Format: [HexOffset DecimalOffset ByteLength]  FieldName : FieldValue (in hex)
 */

[0004] Signature : "IORT"    [IO Remapping Table]
[0004] Table Length : 00000E2B
[0001] Revision : 00
[0001] Checksum : 7E
[0006] Oem ID : "QCOM  "
[0008] Oem Table ID : "QCOMEDK2"
[0004] Oem Revision : 00007150
[0004] Asl Compiler ID : "INTL"
[0004] Asl Compiler Revision : 20230628

[0004] Node Count : 00000007
[0004] Node Offset : 00000030
[0004] Reserved : 00000000

[0001] Type : 03
[0002] Length : 030C
[0001] Revision : 00
[0004] Reserved : 00000000
[0004] Mapping Count : 00000000
[0004] Mapping Offset : 00000000

[0008] Base Address : 0000000015000000
[0008] Span : 0000000000100000
[0004] Model : 00000003
[0004] Flags (decoded below) : 00000000
                               DVM Supported : 0
                               Coherent Walk : 0
[0004] Global Interrupt Offset : 0000003C
[0004] Context Interrupt Count : 00000050
[0004] Context Interrupt Offset : 0000004C
[0004] PMU Interrupt Count : 00000008
[0004] PMU Interrupt Offset : 000002CC

[0004] NSgIrpt : 00000061
[0004] NSgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[0004] NSgCfgIrpt : 00000000
[0004] NSgCfgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[0008] Context Interrupt : 0000000100000080
[0008] Context Interrupt : 0000000100000081
[0008] Context Interrupt : 0000000100000082
[0008] Context Interrupt : 0000000100000083
[0008] Context Interrupt : 0000000100000084
[0008] Context Interrupt : 0000000100000085
[0008] Context Interrupt : 0000000100000086
[0008] Context Interrupt : 0000000100000087
[0008] Context Interrupt : 0000000100000088
[0008] Context Interrupt : 0000000100000089
[0008] Context Interrupt : 000000010000008A
[0008] Context Interrupt : 000000010000008B
[0008] Context Interrupt : 000000010000008C
[0008] Context Interrupt : 000000010000008D
[0008] Context Interrupt : 000000010000008E
[0008] Context Interrupt : 000000010000008F
[0008] Context Interrupt : 0000000100000090
[0008] Context Interrupt : 0000000100000091
[0008] Context Interrupt : 0000000100000092
[0008] Context Interrupt : 0000000100000093
[0008] Context Interrupt : 0000000100000094
[0008] Context Interrupt : 0000000100000095
[0008] Context Interrupt : 0000000100000096
[0008] Context Interrupt : 00000001000000D5
[0008] Context Interrupt : 00000001000000D6
[0008] Context Interrupt : 00000001000000D7
[0008] Context Interrupt : 00000001000000D8
[0008] Context Interrupt : 00000001000000D9
[0008] Context Interrupt : 00000001000000DA
[0008] Context Interrupt : 00000001000000DB
[0008] Context Interrupt : 00000001000000DC
[0008] Context Interrupt : 00000001000000DD
[0008] Context Interrupt : 00000001000000DE
[0008] Context Interrupt : 00000001000000DF
[0008] Context Interrupt : 00000001000000E0
[0008] Context Interrupt : 000000010000015B
[0008] Context Interrupt : 000000010000015C
[0008] Context Interrupt : 000000010000015D
[0008] Context Interrupt : 000000010000015E
[0008] Context Interrupt : 000000010000015F
[0008] Context Interrupt : 0000000100000160
[0008] Context Interrupt : 0000000100000161
[0008] Context Interrupt : 0000000100000162
[0008] Context Interrupt : 0000000100000163
[0008] Context Interrupt : 0000000100000164
[0008] Context Interrupt : 0000000100000165
[0008] Context Interrupt : 0000000100000166
[0008] Context Interrupt : 0000000100000167
[0008] Context Interrupt : 0000000100000168
[0008] Context Interrupt : 0000000100000169
[0008] Context Interrupt : 000000010000016A
[0008] Context Interrupt : 000000010000016B
[0008] Context Interrupt : 000000010000016C
[0008] Context Interrupt : 000000010000016D
[0008] Context Interrupt : 000000010000016E
[0008] Context Interrupt : 000000010000016F
[0008] Context Interrupt : 0000000100000170
[0008] Context Interrupt : 0000000100000171
[0008] Context Interrupt : 0000000100000172
[0008] Context Interrupt : 0000000100000173
[0008] Context Interrupt : 0000000100000174
[0008] Context Interrupt : 0000000100000175
[0008] Context Interrupt : 0000000100000176
[0008] Context Interrupt : 0000000100000177
[0008] Context Interrupt : 00000001000001AE
[0008] Context Interrupt : 00000001000001AF
[0008] Context Interrupt : 00000001000001B0
[0008] Context Interrupt : 00000001000001B1
[0008] Context Interrupt : 00000001000001B2
[0008] Context Interrupt : 00000001000001B3
[0008] Context Interrupt : 00000001000001B4
[0008] Context Interrupt : 00000001000001B5
[0008] Context Interrupt : 00000001000001B6
[0008] Context Interrupt : 00000001000001B7
[0008] Context Interrupt : 00000001000001B8
[0008] Context Interrupt : 00000001000001B9
[0008] Context Interrupt : 00000001000001BA
[0008] Context Interrupt : 00000001000001BB
[0008] Context Interrupt : 00000001000001BC
[0008] Context Interrupt : 00000001000001BD
[0008] PMU Interrupt : 0000000100000064
[0008] PMU Interrupt : 0000000100000065
[0008] PMU Interrupt : 0000000100000066
[0008] PMU Interrupt : 0000000100000067
[0008] PMU Interrupt : 0000000100000068
[0008] PMU Interrupt : 0000000100000069
[0008] PMU Interrupt : 000000000000007E
[0008] PMU Interrupt : 000000000000007F

[0001] Type : 03
[0002] Length : 0094
[0001] Revision : 00
[0004] Reserved : 00000000
[0004] Mapping Count : 00000000
[0004] Mapping Offset : 00000000

[0008] Base Address : 0000000005040000
[0008] Span : 0000000000010000
[0004] Model : 00000001
[0004] Flags (decoded below) : 00000000
                               DVM Supported : 0
                               Coherent Walk : 0
[0004] Global Interrupt Offset : 0000003C
[0004] Context Interrupt Count : 00000008
[0004] Context Interrupt Offset : 0000004C
[0004] PMU Interrupt Count : 00000001
[0004] PMU Interrupt Offset : 0000008C

[0004] NSgIrpt : 00000107
[0004] NSgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[0004] NSgCfgIrpt : 00000105
[0004] NSgCfgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[0008] Context Interrupt : 000000010000018C
[0008] Context Interrupt : 000000010000018D
[0008] Context Interrupt : 000000010000018E
[0008] Context Interrupt : 000000010000018F
[0008] Context Interrupt : 0000000100000190
[0008] Context Interrupt : 0000000100000191
[0008] Context Interrupt : 0000000100000192
[0008] Context Interrupt : 0000000100000193
[0008] PMU Interrupt : 00000001000000E1

[0001] Type : 01
[0002] Length : 0259
[0001] Revision : 00
[0004] Reserved : 00000000
[0004] Mapping Count : 0000001B
[0004] Mapping Offset : 0000003D

[0004] Node Flags : 00000000
[0008] Memory Properties : [IORT Memory Access Properties]
[0004] Cache Coherency : 00000000
[0001] Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[0002] Reserved : 0000
[0001] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[0001] Memory Size Limit : 28
[000A] Device Name : "\_SB.GPU0"
[0016] Padding : 49 4F 52 54 2B 0E 00 00 00 7E 51 43 4F 4D 20 20 /* IORT+....~QCOM   */\
51 43 4F 4D 45 44                               /* QCOMED */

[0004] Input base : 030A0000
[0004] ID Count : 00000000
[0004] Output Base : 00000002
[0004] Output Reference : 0000033C
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 03030000
[0004] ID Count : 00000001
[0004] Output Base : 00000000
[0004] Output Reference : 0000033C
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 03030002
[0004] ID Count : 00000000
[0004] Output Base : 00000004
[0004] Output Reference : 0000033C
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 03030003
[0004] ID Count : 00000000
[0004] Output Base : 00000005
[0004] Output Reference : 0000033C
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 00030000
[0004] ID Count : 00000000
[0004] Output Base : 00000800
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 00030001
[0004] ID Count : 00000000
[0004] Output Base : 00000802
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 000A0000
[0004] ID Count : 00000000
[0004] Output Base : 00000801
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 06030000
[0004] ID Count : 00000000
[0004] Output Base : 00000C1C
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 060A0000
[0004] ID Count : 00000000
[0004] Output Base : 00000C1D
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C030000
[0004] ID Count : 00000001
[0004] Output Base : 00000434
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C030002
[0004] ID Count : 00000001
[0004] Output Base : 00000424
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C030004
[0004] ID Count : 00000000
[0004] Output Base : 0000043F
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C030005
[0004] ID Count : 00000000
[0004] Output Base : 00000432
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C030006
[0004] ID Count : 00000001
[0004] Output Base : 00000436
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C030008
[0004] ID Count : 00000001
[0004] Output Base : 00000438
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C03000A
[0004] ID Count : 00000001
[0004] Output Base : 00000426
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C090000
[0004] ID Count : 00000000
[0004] Output Base : 0000043C
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C090001
[0004] ID Count : 00000000
[0004] Output Base : 0000043D
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C090002
[0004] ID Count : 00000000
[0004] Output Base : 0000043E
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 0C090003
[0004] ID Count : 00000000
[0004] Output Base : 00000433
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 04030000
[0004] ID Count : 00000000
[0004] Output Base : 00000C20
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 04030001
[0004] ID Count : 00000000
[0004] Output Base : 00000C40
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 04090000
[0004] ID Count : 00000000
[0004] Output Base : 00000C21
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 04090001
[0004] ID Count : 00000000
[0004] Output Base : 00000C25
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 040A0000
[0004] ID Count : 00000000
[0004] Output Base : 00000C23
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 040B0000
[0004] ID Count : 00000000
[0004] Output Base : 00000C24
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 040B0001
[0004] ID Count : 00000000
[0004] Output Base : 00000C44
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0001] Type : 01
[0002] Length : 0065
[0001] Revision : 00
[0004] Reserved : 00000000
[0004] Mapping Count : 00000002
[0004] Mapping Offset : 0000003D

[0004] Node Flags : 00000000
[0008] Memory Properties : [IORT Memory Access Properties]
[0004] Cache Coherency : 00000000
[0001] Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[0002] Reserved : 0000
[0001] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[0001] Memory Size Limit : 24
[000A] Device Name : "\_SB.SDC2"
[0016] Padding : 49 4F 52 54 2B 0E 00 00 00 7E 51 43 4F 4D 20 20 /* IORT+....~QCOM   */\
51 43 4F 4D 45 44                               /* QCOMED */

[0004] Input base : 86030000
[0004] ID Count : 00000000
[0004] Output Base : 00000080
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0004] Input base : 86030001
[0004] ID Count : 00000000
[0004] Output Base : 00000060
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0001] Type : 01
[0002] Length : 0051
[0001] Revision : 00
[0004] Reserved : 00000000
[0004] Mapping Count : 00000001
[0004] Mapping Offset : 0000003D

[0004] Node Flags : 00000000
[0008] Memory Properties : [IORT Memory Access Properties]
[0004] Cache Coherency : 00000000
[0001] Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[0002] Reserved : 0000
[0001] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[0001] Memory Size Limit : 24
[000A] Device Name : "\_SB.URS0"
[0016] Padding : 49 4F 52 54 2B 0E 00 00 00 7E 51 43 4F 4D 20 20 /* IORT+....~QCOM   */\
51 43 4F 4D 45 44                               /* QCOMED */

[0004] Input base : 80030000
[0004] ID Count : 00000000
[0004] Output Base : 00000540
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0001] Type : 01
[0002] Length : 0051
[0001] Revision : 00
[0004] Reserved : 00000000
[0004] Mapping Count : 00000001
[0004] Mapping Offset : 0000003D

[0004] Node Flags : 00000000
[0008] Memory Properties : [IORT Memory Access Properties]
[0004] Cache Coherency : 00000001
[0001] Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[0002] Reserved : 0000
[0001] Memory Flags (decoded below) : 01
                                   Coherency : 1
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[0001] Memory Size Limit : 24
[000A] Device Name : "\_SB.UFS0"
[0016] Padding : 49 4F 52 54 2B 0E 00 00 00 7E 51 43 4F 4D 20 20 /* IORT+....~QCOM   */\
51 43 4F 4D 45 44                               /* QCOMED */

[0004] Input base : 81030000
[0004] ID Count : 00000000
[0004] Output Base : 000000A0
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

[0001] Type : 01
[0002] Length : 0051
[0001] Revision : 00
[0004] Reserved : 00000000
[0004] Mapping Count : 00000001
[0004] Mapping Offset : 0000003D

[0004] Node Flags : 00000000
[0008] Memory Properties : [IORT Memory Access Properties]
[0004] Cache Coherency : 00000000
[0001] Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[0002] Reserved : 0000
[0001] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[0001] Memory Size Limit : 24
[000A] Device Name : "\_SB.URS0.USB0"
[0016] Padding : 49 4F 52 54 2B 0E 00 00 00 7E 51 43 4F 4D 20 20 /* IORT+....~QCOM   */\
51 43 4F 4D 45 44                               /* QCOMED */

[0004] Input base : 80030000
[0004] ID Count : 00000000
[0004] Output Base : 00000540
[0004] Output Reference : 00000030
[0004] Flags (decoded below) : 00000000
                              Single Mapping : 0

