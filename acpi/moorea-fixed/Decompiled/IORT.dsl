/*
 * Intel ACPI Component Architecture
 * AML/ASL+ Disassembler version 20251212 (64-bit version)
 * Copyright (c) 2000 - 2025 Intel Corporation
 * 
 * Disassembly of /home/signalss/galaxy-a71-win11arm/acpi/moorea-fixed/IORT.aml
 *
 * ACPI Data Table [IORT]
 *
 * Format: [HexOffset DecimalOffset ByteLength]  FieldName : FieldValue (in hex)
 */

[000h 0000 004h]                   Signature : "IORT"    [IO Remapping Table]
[004h 0004 004h]                Table Length : 00000781
[008h 0008 001h]                    Revision : 00
[009h 0009 001h]                    Checksum : 23
[00Ah 0010 006h]                      Oem ID : "QCOM  "
[010h 0016 008h]                Oem Table ID : "QCOMEDK2"
[018h 0024 004h]                Oem Revision : 00007150
[01Ch 0028 004h]             Asl Compiler ID : "INTL"
[020h 0032 004h]       Asl Compiler Revision : 20230628

[024h 0036 004h]                  Node Count : 00000007
[028h 0040 004h]                 Node Offset : 00000030
[02Ch 0044 004h]                    Reserved : 00000000

[030h 0048 001h]                        Type : 03
[031h 0049 002h]                      Length : 030C
[033h 0051 001h]                    Revision : 00
[034h 0052 004h]                    Reserved : 00000000
[038h 0056 004h]               Mapping Count : 00000000
[03Ch 0060 004h]              Mapping Offset : 00000000

[040h 0064 008h]                Base Address : 0000000015000000
[048h 0072 008h]                        Span : 0000000000100000
[050h 0080 004h]                       Model : 00000003
[054h 0084 004h]       Flags (decoded below) : 00000000
                               DVM Supported : 0
                               Coherent Walk : 0
[058h 0088 004h]     Global Interrupt Offset : 0000003C
[05Ch 0092 004h]     Context Interrupt Count : 00000050
[060h 0096 004h]    Context Interrupt Offset : 0000004C
[064h 0100 004h]         PMU Interrupt Count : 00000008
[068h 0104 004h]        PMU Interrupt Offset : 000002CC

[06Ch 0108 004h]                     NSgIrpt : 00000061
[070h 0112 004h] NSgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[074h 0116 004h]                  NSgCfgIrpt : 00000000
[078h 0120 004h] NSgCfgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[07Ch 0124 008h]           Context Interrupt : 0000000100000080
[084h 0132 008h]           Context Interrupt : 0000000100000081
[08Ch 0140 008h]           Context Interrupt : 0000000100000082
[094h 0148 008h]           Context Interrupt : 0000000100000083
[09Ch 0156 008h]           Context Interrupt : 0000000100000084
[0A4h 0164 008h]           Context Interrupt : 0000000100000085
[0ACh 0172 008h]           Context Interrupt : 0000000100000086
[0B4h 0180 008h]           Context Interrupt : 0000000100000087
[0BCh 0188 008h]           Context Interrupt : 0000000100000088
[0C4h 0196 008h]           Context Interrupt : 0000000100000089
[0CCh 0204 008h]           Context Interrupt : 000000010000008A
[0D4h 0212 008h]           Context Interrupt : 000000010000008B
[0DCh 0220 008h]           Context Interrupt : 000000010000008C
[0E4h 0228 008h]           Context Interrupt : 000000010000008D
[0ECh 0236 008h]           Context Interrupt : 000000010000008E
[0F4h 0244 008h]           Context Interrupt : 000000010000008F
[0FCh 0252 008h]           Context Interrupt : 0000000100000090
[104h 0260 008h]           Context Interrupt : 0000000100000091
[10Ch 0268 008h]           Context Interrupt : 0000000100000092
[114h 0276 008h]           Context Interrupt : 0000000100000093
[11Ch 0284 008h]           Context Interrupt : 0000000100000094
[124h 0292 008h]           Context Interrupt : 0000000100000095
[12Ch 0300 008h]           Context Interrupt : 0000000100000096
[134h 0308 008h]           Context Interrupt : 00000001000000D5
[13Ch 0316 008h]           Context Interrupt : 00000001000000D6
[144h 0324 008h]           Context Interrupt : 00000001000000D7
[14Ch 0332 008h]           Context Interrupt : 00000001000000D8
[154h 0340 008h]           Context Interrupt : 00000001000000D9
[15Ch 0348 008h]           Context Interrupt : 00000001000000DA
[164h 0356 008h]           Context Interrupt : 00000001000000DB
[16Ch 0364 008h]           Context Interrupt : 00000001000000DC
[174h 0372 008h]           Context Interrupt : 00000001000000DD
[17Ch 0380 008h]           Context Interrupt : 00000001000000DE
[184h 0388 008h]           Context Interrupt : 00000001000000DF
[18Ch 0396 008h]           Context Interrupt : 00000001000000E0
[194h 0404 008h]           Context Interrupt : 000000010000015B
[19Ch 0412 008h]           Context Interrupt : 000000010000015C
[1A4h 0420 008h]           Context Interrupt : 000000010000015D
[1ACh 0428 008h]           Context Interrupt : 000000010000015E
[1B4h 0436 008h]           Context Interrupt : 000000010000015F
[1BCh 0444 008h]           Context Interrupt : 0000000100000160
[1C4h 0452 008h]           Context Interrupt : 0000000100000161
[1CCh 0460 008h]           Context Interrupt : 0000000100000162
[1D4h 0468 008h]           Context Interrupt : 0000000100000163
[1DCh 0476 008h]           Context Interrupt : 0000000100000164
[1E4h 0484 008h]           Context Interrupt : 0000000100000165
[1ECh 0492 008h]           Context Interrupt : 0000000100000166
[1F4h 0500 008h]           Context Interrupt : 0000000100000167
[1FCh 0508 008h]           Context Interrupt : 0000000100000168
[204h 0516 008h]           Context Interrupt : 0000000100000169
[20Ch 0524 008h]           Context Interrupt : 000000010000016A
[214h 0532 008h]           Context Interrupt : 000000010000016B
[21Ch 0540 008h]           Context Interrupt : 000000010000016C
[224h 0548 008h]           Context Interrupt : 000000010000016D
[22Ch 0556 008h]           Context Interrupt : 000000010000016E
[234h 0564 008h]           Context Interrupt : 000000010000016F
[23Ch 0572 008h]           Context Interrupt : 0000000100000170
[244h 0580 008h]           Context Interrupt : 0000000100000171
[24Ch 0588 008h]           Context Interrupt : 0000000100000172
[254h 0596 008h]           Context Interrupt : 0000000100000173
[25Ch 0604 008h]           Context Interrupt : 0000000100000174
[264h 0612 008h]           Context Interrupt : 0000000100000175
[26Ch 0620 008h]           Context Interrupt : 0000000100000176
[274h 0628 008h]           Context Interrupt : 0000000100000177
[27Ch 0636 008h]           Context Interrupt : 00000001000001AE
[284h 0644 008h]           Context Interrupt : 00000001000001AF
[28Ch 0652 008h]           Context Interrupt : 00000001000001B0
[294h 0660 008h]           Context Interrupt : 00000001000001B1
[29Ch 0668 008h]           Context Interrupt : 00000001000001B2
[2A4h 0676 008h]           Context Interrupt : 00000001000001B3
[2ACh 0684 008h]           Context Interrupt : 00000001000001B4
[2B4h 0692 008h]           Context Interrupt : 00000001000001B5
[2BCh 0700 008h]           Context Interrupt : 00000001000001B6
[2C4h 0708 008h]           Context Interrupt : 00000001000001B7
[2CCh 0716 008h]           Context Interrupt : 00000001000001B8
[2D4h 0724 008h]           Context Interrupt : 00000001000001B9
[2DCh 0732 008h]           Context Interrupt : 00000001000001BA
[2E4h 0740 008h]           Context Interrupt : 00000001000001BB
[2ECh 0748 008h]           Context Interrupt : 00000001000001BC
[2F4h 0756 008h]           Context Interrupt : 00000001000001BD
[2FCh 0764 008h]               PMU Interrupt : 0000000100000064
[304h 0772 008h]               PMU Interrupt : 0000000100000065
[30Ch 0780 008h]               PMU Interrupt : 0000000100000066
[314h 0788 008h]               PMU Interrupt : 0000000100000067
[31Ch 0796 008h]               PMU Interrupt : 0000000100000068
[324h 0804 008h]               PMU Interrupt : 0000000100000069
[32Ch 0812 008h]               PMU Interrupt : 000000000000007E
[334h 0820 008h]               PMU Interrupt : 000000000000007F

[33Ch 0828 001h]                        Type : 03
[33Dh 0829 002h]                      Length : 0094
[33Fh 0831 001h]                    Revision : 00
[340h 0832 004h]                    Reserved : 00000000
[344h 0836 004h]               Mapping Count : 00000000
[348h 0840 004h]              Mapping Offset : 00000000

[34Ch 0844 008h]                Base Address : 0000000005040000
[354h 0852 008h]                        Span : 0000000000010000
[35Ch 0860 004h]                       Model : 00000001
[360h 0864 004h]       Flags (decoded below) : 00000000
                               DVM Supported : 0
                               Coherent Walk : 0
[364h 0868 004h]     Global Interrupt Offset : 0000003C
[368h 0872 004h]     Context Interrupt Count : 00000008
[36Ch 0876 004h]    Context Interrupt Offset : 0000004C
[370h 0880 004h]         PMU Interrupt Count : 00000001
[374h 0884 004h]        PMU Interrupt Offset : 0000008C

[378h 0888 004h]                     NSgIrpt : 00000107
[37Ch 0892 004h] NSgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[380h 0896 004h]                  NSgCfgIrpt : 00000105
[384h 0900 004h] NSgCfgIrpt Flags (decoded below) : 00000000
                              Edge Triggered : 0
[388h 0904 008h]           Context Interrupt : 000000010000018C
[390h 0912 008h]           Context Interrupt : 000000010000018D
[398h 0920 008h]           Context Interrupt : 000000010000018E
[3A0h 0928 008h]           Context Interrupt : 000000010000018F
[3A8h 0936 008h]           Context Interrupt : 0000000100000190
[3B0h 0944 008h]           Context Interrupt : 0000000100000191
[3B8h 0952 008h]           Context Interrupt : 0000000100000192
[3C0h 0960 008h]           Context Interrupt : 0000000100000193
[3C8h 0968 008h]               PMU Interrupt : 00000001000000E1

[3D0h 0976 001h]                        Type : 01
[3D1h 0977 002h]                      Length : 0259
[3D3h 0979 001h]                    Revision : 00
[3D4h 0980 004h]                    Reserved : 00000000
[3D8h 0984 004h]               Mapping Count : 0000001B
[3DCh 0988 004h]              Mapping Offset : 0000003D

[3E0h 0992 004h]                  Node Flags : 00000000
[3E4h 0996 008h]           Memory Properties : [IORT Memory Access Properties]
[3E4h 0996 004h]             Cache Coherency : 00000000
[3E8h 1000 001h]       Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[3E9h 1001 002h]                    Reserved : 0000
[3EBh 1003 001h] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[3ECh 1004 001h]           Memory Size Limit : 28
[3EDh 1005 00Ah]                 Device Name : "\_SB.GPU0"
[3F7h 1015 016h]                     Padding : 49 4F 52 54 81 07 00 00 00 23 51 43 4F 4D 20 20 /* IORT.....#QCOM   */\
/* 407h 1031   6 */                            51 43 4F 4D 45 44                               /* QCOMED */\

[40Dh 1037 004h]                  Input base : 030A0000
[411h 1041 004h]                    ID Count : 00000000
[415h 1045 004h]                 Output Base : 00000002
[419h 1049 004h]            Output Reference : 0000033C
[41Dh 1053 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[421h 1057 004h]                  Input base : 03030000
[425h 1061 004h]                    ID Count : 00000001
[429h 1065 004h]                 Output Base : 00000000
[42Dh 1069 004h]            Output Reference : 0000033C
[431h 1073 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[435h 1077 004h]                  Input base : 03030002
[439h 1081 004h]                    ID Count : 00000000
[43Dh 1085 004h]                 Output Base : 00000004
[441h 1089 004h]            Output Reference : 0000033C
[445h 1093 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[449h 1097 004h]                  Input base : 03030003
[44Dh 1101 004h]                    ID Count : 00000000
[451h 1105 004h]                 Output Base : 00000005
[455h 1109 004h]            Output Reference : 0000033C
[459h 1113 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[45Dh 1117 004h]                  Input base : 00030000
[461h 1121 004h]                    ID Count : 00000000
[465h 1125 004h]                 Output Base : 00000800
[469h 1129 004h]            Output Reference : 00000030
[46Dh 1133 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[471h 1137 004h]                  Input base : 00030001
[475h 1141 004h]                    ID Count : 00000000
[479h 1145 004h]                 Output Base : 00000802
[47Dh 1149 004h]            Output Reference : 00000030
[481h 1153 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[485h 1157 004h]                  Input base : 000A0000
[489h 1161 004h]                    ID Count : 00000000
[48Dh 1165 004h]                 Output Base : 00000801
[491h 1169 004h]            Output Reference : 00000030
[495h 1173 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[499h 1177 004h]                  Input base : 06030000
[49Dh 1181 004h]                    ID Count : 00000000
[4A1h 1185 004h]                 Output Base : 00000C1C
[4A5h 1189 004h]            Output Reference : 00000030
[4A9h 1193 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[4ADh 1197 004h]                  Input base : 060A0000
[4B1h 1201 004h]                    ID Count : 00000000
[4B5h 1205 004h]                 Output Base : 00000C1D
[4B9h 1209 004h]            Output Reference : 00000030
[4BDh 1213 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[4C1h 1217 004h]                  Input base : 0C030000
[4C5h 1221 004h]                    ID Count : 00000001
[4C9h 1225 004h]                 Output Base : 00000434
[4CDh 1229 004h]            Output Reference : 00000030
[4D1h 1233 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[4D5h 1237 004h]                  Input base : 0C030002
[4D9h 1241 004h]                    ID Count : 00000001
[4DDh 1245 004h]                 Output Base : 00000424
[4E1h 1249 004h]            Output Reference : 00000030
[4E5h 1253 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[4E9h 1257 004h]                  Input base : 0C030004
[4EDh 1261 004h]                    ID Count : 00000000
[4F1h 1265 004h]                 Output Base : 0000043F
[4F5h 1269 004h]            Output Reference : 00000030
[4F9h 1273 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[4FDh 1277 004h]                  Input base : 0C030005
[501h 1281 004h]                    ID Count : 00000000
[505h 1285 004h]                 Output Base : 00000432
[509h 1289 004h]            Output Reference : 00000030
[50Dh 1293 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[511h 1297 004h]                  Input base : 0C030006
[515h 1301 004h]                    ID Count : 00000001
[519h 1305 004h]                 Output Base : 00000436
[51Dh 1309 004h]            Output Reference : 00000030
[521h 1313 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[525h 1317 004h]                  Input base : 0C030008
[529h 1321 004h]                    ID Count : 00000001
[52Dh 1325 004h]                 Output Base : 00000438
[531h 1329 004h]            Output Reference : 00000030
[535h 1333 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[539h 1337 004h]                  Input base : 0C03000A
[53Dh 1341 004h]                    ID Count : 00000001
[541h 1345 004h]                 Output Base : 00000426
[545h 1349 004h]            Output Reference : 00000030
[549h 1353 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[54Dh 1357 004h]                  Input base : 0C090000
[551h 1361 004h]                    ID Count : 00000000
[555h 1365 004h]                 Output Base : 0000043C
[559h 1369 004h]            Output Reference : 00000030
[55Dh 1373 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[561h 1377 004h]                  Input base : 0C090001
[565h 1381 004h]                    ID Count : 00000000
[569h 1385 004h]                 Output Base : 0000043D
[56Dh 1389 004h]            Output Reference : 00000030
[571h 1393 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[575h 1397 004h]                  Input base : 0C090002
[579h 1401 004h]                    ID Count : 00000000
[57Dh 1405 004h]                 Output Base : 0000043E
[581h 1409 004h]            Output Reference : 00000030
[585h 1413 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[589h 1417 004h]                  Input base : 0C090003
[58Dh 1421 004h]                    ID Count : 00000000
[591h 1425 004h]                 Output Base : 00000433
[595h 1429 004h]            Output Reference : 00000030
[599h 1433 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[59Dh 1437 004h]                  Input base : 04030000
[5A1h 1441 004h]                    ID Count : 00000000
[5A5h 1445 004h]                 Output Base : 00000C20
[5A9h 1449 004h]            Output Reference : 00000030
[5ADh 1453 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[5B1h 1457 004h]                  Input base : 04030001
[5B5h 1461 004h]                    ID Count : 00000000
[5B9h 1465 004h]                 Output Base : 00000C40
[5BDh 1469 004h]            Output Reference : 00000030
[5C1h 1473 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[5C5h 1477 004h]                  Input base : 04090000
[5C9h 1481 004h]                    ID Count : 00000000
[5CDh 1485 004h]                 Output Base : 00000C21
[5D1h 1489 004h]            Output Reference : 00000030
[5D5h 1493 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[5D9h 1497 004h]                  Input base : 04090001
[5DDh 1501 004h]                    ID Count : 00000000
[5E1h 1505 004h]                 Output Base : 00000C25
[5E5h 1509 004h]            Output Reference : 00000030
[5E9h 1513 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[5EDh 1517 004h]                  Input base : 040A0000
[5F1h 1521 004h]                    ID Count : 00000000
[5F5h 1525 004h]                 Output Base : 00000C23
[5F9h 1529 004h]            Output Reference : 00000030
[5FDh 1533 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[601h 1537 004h]                  Input base : 040B0000
[605h 1541 004h]                    ID Count : 00000000
[609h 1545 004h]                 Output Base : 00000C24
[60Dh 1549 004h]            Output Reference : 00000030
[611h 1553 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[615h 1557 004h]                  Input base : 040B0001
[619h 1561 004h]                    ID Count : 00000000
[61Dh 1565 004h]                 Output Base : 00000C44
[621h 1569 004h]            Output Reference : 00000030
[625h 1573 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[629h 1577 001h]                        Type : 01
[62Ah 1578 002h]                      Length : 0065
[62Ch 1580 001h]                    Revision : 00
[62Dh 1581 004h]                    Reserved : 00000000
[631h 1585 004h]               Mapping Count : 00000002
[635h 1589 004h]              Mapping Offset : 0000003D

[639h 1593 004h]                  Node Flags : 00000000
[63Dh 1597 008h]           Memory Properties : [IORT Memory Access Properties]
[63Dh 1597 004h]             Cache Coherency : 00000000
[641h 1601 001h]       Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[642h 1602 002h]                    Reserved : 0000
[644h 1604 001h] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[645h 1605 001h]           Memory Size Limit : 24
[646h 1606 00Ah]                 Device Name : "\_SB.SDC2"
[650h 1616 016h]                     Padding : 49 4F 52 54 81 07 00 00 00 23 51 43 4F 4D 20 20 /* IORT.....#QCOM   */\
/* 660h 1632   6 */                            51 43 4F 4D 45 44                               /* QCOMED */\

[666h 1638 004h]                  Input base : 86030000
[66Ah 1642 004h]                    ID Count : 00000000
[66Eh 1646 004h]                 Output Base : 00000080
[672h 1650 004h]            Output Reference : 00000030
[676h 1654 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[67Ah 1658 004h]                  Input base : 86030001
[67Eh 1662 004h]                    ID Count : 00000000
[682h 1666 004h]                 Output Base : 00000060
[686h 1670 004h]            Output Reference : 00000030
[68Ah 1674 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[68Eh 1678 001h]                        Type : 01
[68Fh 1679 002h]                      Length : 0051
[691h 1681 001h]                    Revision : 00
[692h 1682 004h]                    Reserved : 00000000
[696h 1686 004h]               Mapping Count : 00000001
[69Ah 1690 004h]              Mapping Offset : 0000003D

[69Eh 1694 004h]                  Node Flags : 00000000
[6A2h 1698 008h]           Memory Properties : [IORT Memory Access Properties]
[6A2h 1698 004h]             Cache Coherency : 00000000
[6A6h 1702 001h]       Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[6A7h 1703 002h]                    Reserved : 0000
[6A9h 1705 001h] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[6AAh 1706 001h]           Memory Size Limit : 24
[6ABh 1707 00Ah]                 Device Name : "\_SB.URS0"
[6B5h 1717 016h]                     Padding : 49 4F 52 54 81 07 00 00 00 23 51 43 4F 4D 20 20 /* IORT.....#QCOM   */\
/* 6C5h 1733   6 */                            51 43 4F 4D 45 44                               /* QCOMED */\

[6CBh 1739 004h]                  Input base : 80030000
[6CFh 1743 004h]                    ID Count : 00000000
[6D3h 1747 004h]                 Output Base : 00000540
[6D7h 1751 004h]            Output Reference : 00000030
[6DBh 1755 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[6DFh 1759 001h]                        Type : 01
[6E0h 1760 002h]                      Length : 0051
[6E2h 1762 001h]                    Revision : 00
[6E3h 1763 004h]                    Reserved : 00000000
[6E7h 1767 004h]               Mapping Count : 00000001
[6EBh 1771 004h]              Mapping Offset : 0000003D

[6EFh 1775 004h]                  Node Flags : 00000000
[6F3h 1779 008h]           Memory Properties : [IORT Memory Access Properties]
[6F3h 1779 004h]             Cache Coherency : 00000001
[6F7h 1783 001h]       Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[6F8h 1784 002h]                    Reserved : 0000
[6FAh 1786 001h] Memory Flags (decoded below) : 01
                                   Coherency : 1
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[6FBh 1787 001h]           Memory Size Limit : 24
[6FCh 1788 00Ah]                 Device Name : "\_SB.UFS0"
[706h 1798 016h]                     Padding : 49 4F 52 54 81 07 00 00 00 23 51 43 4F 4D 20 20 /* IORT.....#QCOM   */\
/* 716h 1814   6 */                            51 43 4F 4D 45 44                               /* QCOMED */\

[71Ch 1820 004h]                  Input base : 81030000
[720h 1824 004h]                    ID Count : 00000000
[724h 1828 004h]                 Output Base : 000000A0
[728h 1832 004h]            Output Reference : 00000030
[72Ch 1836 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

[730h 1840 001h]                        Type : 01
[731h 1841 002h]                      Length : 0051
[733h 1843 001h]                    Revision : 00
[734h 1844 004h]                    Reserved : 00000000
[738h 1848 004h]               Mapping Count : 00000001
[73Ch 1852 004h]              Mapping Offset : 0000003D

[740h 1856 004h]                  Node Flags : 00000000
[744h 1860 008h]           Memory Properties : [IORT Memory Access Properties]
[744h 1860 004h]             Cache Coherency : 00000000
[748h 1864 001h]       Hints (decoded below) : 00
                                   Transient : 0
                              Write Allocate : 0
                               Read Allocate : 0
                                    Override : 0
[749h 1865 002h]                    Reserved : 0000
[74Bh 1867 001h] Memory Flags (decoded below) : 00
                                   Coherency : 0
                            Device Attribute : 0
               Ensured Coherency of Accesses : 0
[74Ch 1868 001h]           Memory Size Limit : 24
[74Dh 1869 00Fh]                 Device Name : "\_SB.URS0.USB0"
[75Ch 1884 011h]                     Padding : 49 4F 52 54 81 07 00 00 00 23 51 43 4F 4D 20 20 /* IORT.....#QCOM   */\
/* 76Ch 1900   1 */                            51                                              /* Q */\

[76Dh 1901 004h]                  Input base : 80030000
[771h 1905 004h]                    ID Count : 00000000
[775h 1909 004h]                 Output Base : 00000540
[779h 1913 004h]            Output Reference : 00000030
[77Dh 1917 004h]       Flags (decoded below) : 00000000
                              Single Mapping : 0

Raw Table Data: Length 1921 (0x781)

    0000: 49 4F 52 54 81 07 00 00 00 23 51 43 4F 4D 20 20  // IORT.....#QCOM  
    0010: 51 43 4F 4D 45 44 4B 32 50 71 00 00 49 4E 54 4C  // QCOMEDK2Pq..INTL
    0020: 28 06 23 20 07 00 00 00 30 00 00 00 00 00 00 00  // (.# ....0.......
    0030: 03 0C 03 00 00 00 00 00 00 00 00 00 00 00 00 00  // ................
    0040: 00 00 00 15 00 00 00 00 00 00 10 00 00 00 00 00  // ................
    0050: 03 00 00 00 00 00 00 00 3C 00 00 00 50 00 00 00  // ........<...P...
    0060: 4C 00 00 00 08 00 00 00 CC 02 00 00 61 00 00 00  // L...........a...
    0070: 00 00 00 00 00 00 00 00 00 00 00 00 80 00 00 00  // ................
    0080: 01 00 00 00 81 00 00 00 01 00 00 00 82 00 00 00  // ................
    0090: 01 00 00 00 83 00 00 00 01 00 00 00 84 00 00 00  // ................
    00A0: 01 00 00 00 85 00 00 00 01 00 00 00 86 00 00 00  // ................
    00B0: 01 00 00 00 87 00 00 00 01 00 00 00 88 00 00 00  // ................
    00C0: 01 00 00 00 89 00 00 00 01 00 00 00 8A 00 00 00  // ................
    00D0: 01 00 00 00 8B 00 00 00 01 00 00 00 8C 00 00 00  // ................
    00E0: 01 00 00 00 8D 00 00 00 01 00 00 00 8E 00 00 00  // ................
    00F0: 01 00 00 00 8F 00 00 00 01 00 00 00 90 00 00 00  // ................
    0100: 01 00 00 00 91 00 00 00 01 00 00 00 92 00 00 00  // ................
    0110: 01 00 00 00 93 00 00 00 01 00 00 00 94 00 00 00  // ................
    0120: 01 00 00 00 95 00 00 00 01 00 00 00 96 00 00 00  // ................
    0130: 01 00 00 00 D5 00 00 00 01 00 00 00 D6 00 00 00  // ................
    0140: 01 00 00 00 D7 00 00 00 01 00 00 00 D8 00 00 00  // ................
    0150: 01 00 00 00 D9 00 00 00 01 00 00 00 DA 00 00 00  // ................
    0160: 01 00 00 00 DB 00 00 00 01 00 00 00 DC 00 00 00  // ................
    0170: 01 00 00 00 DD 00 00 00 01 00 00 00 DE 00 00 00  // ................
    0180: 01 00 00 00 DF 00 00 00 01 00 00 00 E0 00 00 00  // ................
    0190: 01 00 00 00 5B 01 00 00 01 00 00 00 5C 01 00 00  // ....[.......\...
    01A0: 01 00 00 00 5D 01 00 00 01 00 00 00 5E 01 00 00  // ....].......^...
    01B0: 01 00 00 00 5F 01 00 00 01 00 00 00 60 01 00 00  // ...._.......`...
    01C0: 01 00 00 00 61 01 00 00 01 00 00 00 62 01 00 00  // ....a.......b...
    01D0: 01 00 00 00 63 01 00 00 01 00 00 00 64 01 00 00  // ....c.......d...
    01E0: 01 00 00 00 65 01 00 00 01 00 00 00 66 01 00 00  // ....e.......f...
    01F0: 01 00 00 00 67 01 00 00 01 00 00 00 68 01 00 00  // ....g.......h...
    0200: 01 00 00 00 69 01 00 00 01 00 00 00 6A 01 00 00  // ....i.......j...
    0210: 01 00 00 00 6B 01 00 00 01 00 00 00 6C 01 00 00  // ....k.......l...
    0220: 01 00 00 00 6D 01 00 00 01 00 00 00 6E 01 00 00  // ....m.......n...
    0230: 01 00 00 00 6F 01 00 00 01 00 00 00 70 01 00 00  // ....o.......p...
    0240: 01 00 00 00 71 01 00 00 01 00 00 00 72 01 00 00  // ....q.......r...
    0250: 01 00 00 00 73 01 00 00 01 00 00 00 74 01 00 00  // ....s.......t...
    0260: 01 00 00 00 75 01 00 00 01 00 00 00 76 01 00 00  // ....u.......v...
    0270: 01 00 00 00 77 01 00 00 01 00 00 00 AE 01 00 00  // ....w...........
    0280: 01 00 00 00 AF 01 00 00 01 00 00 00 B0 01 00 00  // ................
    0290: 01 00 00 00 B1 01 00 00 01 00 00 00 B2 01 00 00  // ................
    02A0: 01 00 00 00 B3 01 00 00 01 00 00 00 B4 01 00 00  // ................
    02B0: 01 00 00 00 B5 01 00 00 01 00 00 00 B6 01 00 00  // ................
    02C0: 01 00 00 00 B7 01 00 00 01 00 00 00 B8 01 00 00  // ................
    02D0: 01 00 00 00 B9 01 00 00 01 00 00 00 BA 01 00 00  // ................
    02E0: 01 00 00 00 BB 01 00 00 01 00 00 00 BC 01 00 00  // ................
    02F0: 01 00 00 00 BD 01 00 00 01 00 00 00 64 00 00 00  // ............d...
    0300: 01 00 00 00 65 00 00 00 01 00 00 00 66 00 00 00  // ....e.......f...
    0310: 01 00 00 00 67 00 00 00 01 00 00 00 68 00 00 00  // ....g.......h...
    0320: 01 00 00 00 69 00 00 00 01 00 00 00 7E 00 00 00  // ....i.......~...
    0330: 00 00 00 00 7F 00 00 00 00 00 00 00 03 94 00 00  // ................
    0340: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 04 05  // ................
    0350: 00 00 00 00 00 00 01 00 00 00 00 00 01 00 00 00  // ................
    0360: 00 00 00 00 3C 00 00 00 08 00 00 00 4C 00 00 00  // ....<.......L...
    0370: 01 00 00 00 8C 00 00 00 07 01 00 00 00 00 00 00  // ................
    0380: 05 01 00 00 00 00 00 00 8C 01 00 00 01 00 00 00  // ................
    0390: 8D 01 00 00 01 00 00 00 8E 01 00 00 01 00 00 00  // ................
    03A0: 8F 01 00 00 01 00 00 00 90 01 00 00 01 00 00 00  // ................
    03B0: 91 01 00 00 01 00 00 00 92 01 00 00 01 00 00 00  // ................
    03C0: 93 01 00 00 01 00 00 00 E1 00 00 00 01 00 00 00  // ................
    03D0: 01 59 02 00 00 00 00 00 1B 00 00 00 3D 00 00 00  // .Y..........=...
    03E0: 00 00 00 00 00 00 00 00 00 00 00 00 28 5C 5F 53  // ............(\_S
    03F0: 42 2E 47 50 55 30 00 49 4F 52 54 27 0E 00 00 00  // B.GPU0.IORT'....
    0400: 00 51 43 4F 4D 20 20 51 43 4F 4D 45 44 00 00 0A  // .QCOM  QCOMED...
    0410: 03 00 00 00 00 02 00 00 00 3C 03 00 00 00 00 00  // .........<......
    0420: 00 00 00 03 03 01 00 00 00 00 00 00 00 3C 03 00  // .............<..
    0430: 00 00 00 00 00 02 00 03 03 00 00 00 00 04 00 00  // ................
    0440: 00 3C 03 00 00 00 00 00 00 03 00 03 03 00 00 00  // .<..............
    0450: 00 05 00 00 00 3C 03 00 00 00 00 00 00 00 00 03  // .....<..........
    0460: 00 00 00 00 00 00 08 00 00 30 00 00 00 00 00 00  // .........0......
    0470: 00 01 00 03 00 00 00 00 00 02 08 00 00 30 00 00  // .............0..
    0480: 00 00 00 00 00 00 00 0A 00 00 00 00 00 01 08 00  // ................
    0490: 00 30 00 00 00 00 00 00 00 00 00 03 06 00 00 00  // .0..............
    04A0: 00 1C 0C 00 00 30 00 00 00 00 00 00 00 00 00 0A  // .....0..........
    04B0: 06 00 00 00 00 1D 0C 00 00 30 00 00 00 00 00 00  // .........0......
    04C0: 00 00 00 03 0C 01 00 00 00 34 04 00 00 30 00 00  // .........4...0..
    04D0: 00 00 00 00 00 02 00 03 0C 01 00 00 00 24 04 00  // .............$..
    04E0: 00 30 00 00 00 00 00 00 00 04 00 03 0C 00 00 00  // .0..............
    04F0: 00 3F 04 00 00 30 00 00 00 00 00 00 00 05 00 03  // .?...0..........
    0500: 0C 00 00 00 00 32 04 00 00 30 00 00 00 00 00 00  // .....2...0......
    0510: 00 06 00 03 0C 01 00 00 00 36 04 00 00 30 00 00  // .........6...0..
    0520: 00 00 00 00 00 08 00 03 0C 01 00 00 00 38 04 00  // .............8..
    0530: 00 30 00 00 00 00 00 00 00 0A 00 03 0C 01 00 00  // .0..............
    0540: 00 26 04 00 00 30 00 00 00 00 00 00 00 00 00 09  // .&...0..........
    0550: 0C 00 00 00 00 3C 04 00 00 30 00 00 00 00 00 00  // .....<...0......
    0560: 00 01 00 09 0C 00 00 00 00 3D 04 00 00 30 00 00  // .........=...0..
    0570: 00 00 00 00 00 02 00 09 0C 00 00 00 00 3E 04 00  // .............>..
    0580: 00 30 00 00 00 00 00 00 00 03 00 09 0C 00 00 00  // .0..............
    0590: 00 33 04 00 00 30 00 00 00 00 00 00 00 00 00 03  // .3...0..........
    05A0: 04 00 00 00 00 20 0C 00 00 30 00 00 00 00 00 00  // ..... ...0......
    05B0: 00 01 00 03 04 00 00 00 00 40 0C 00 00 30 00 00  // .........@...0..
    05C0: 00 00 00 00 00 00 00 09 04 00 00 00 00 21 0C 00  // .............!..
    05D0: 00 30 00 00 00 00 00 00 00 01 00 09 04 00 00 00  // .0..............
    05E0: 00 25 0C 00 00 30 00 00 00 00 00 00 00 00 00 0A  // .%...0..........
    05F0: 04 00 00 00 00 23 0C 00 00 30 00 00 00 00 00 00  // .....#...0......
    0600: 00 00 00 0B 04 00 00 00 00 24 0C 00 00 30 00 00  // .........$...0..
    0610: 00 00 00 00 00 01 00 0B 04 00 00 00 00 44 0C 00  // .............D..
    0620: 00 30 00 00 00 00 00 00 00 01 65 00 00 00 00 00  // .0........e.....
    0630: 00 02 00 00 00 3D 00 00 00 00 00 00 00 00 00 00  // .....=..........
    0640: 00 00 00 00 00 24 5C 5F 53 42 2E 53 44 43 32 00  // .....$\_SB.SDC2.
    0650: 49 4F 52 54 27 0E 00 00 00 00 51 43 4F 4D 20 20  // IORT'.....QCOM  
    0660: 51 43 4F 4D 45 44 00 00 03 86 00 00 00 00 80 00  // QCOMED..........
    0670: 00 00 30 00 00 00 00 00 00 00 01 00 03 86 00 00  // ..0.............
    0680: 00 00 60 00 00 00 30 00 00 00 00 00 00 00 01 51  // ..`...0........Q
    0690: 00 00 00 00 00 00 01 00 00 00 3D 00 00 00 00 00  // ..........=.....
    06A0: 00 00 00 00 00 00 00 00 00 00 24 5C 5F 53 42 2E  // ..........$\_SB.
    06B0: 55 52 53 30 00 49 4F 52 54 27 0E 00 00 00 00 51  // URS0.IORT'.....Q
    06C0: 43 4F 4D 20 20 51 43 4F 4D 45 44 00 00 03 80 00  // COM  QCOMED.....
    06D0: 00 00 00 40 05 00 00 30 00 00 00 00 00 00 00 01  // ...@...0........
    06E0: 51 00 00 00 00 00 00 01 00 00 00 3D 00 00 00 00  // Q..........=....
    06F0: 00 00 00 01 00 00 00 00 00 00 01 24 5C 5F 53 42  // ...........$\_SB
    0700: 2E 55 46 53 30 00 49 4F 52 54 27 0E 00 00 00 00  // .UFS0.IORT'.....
    0710: 51 43 4F 4D 20 20 51 43 4F 4D 45 44 00 00 03 81  // QCOM  QCOMED....
    0720: 00 00 00 00 A0 00 00 00 30 00 00 00 00 00 00 00  // ........0.......
    0730: 01 51 00 00 00 00 00 00 01 00 00 00 3D 00 00 00  // .Q..........=...
    0740: 00 00 00 00 00 00 00 00 00 00 00 00 24 5C 5F 53  // ............$\_S
    0750: 42 2E 55 52 53 30 2E 55 53 42 30 00 00 00 00 00  // B.URS0.USB0.....
    0760: 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 03  // ................
    0770: 80 00 00 00 00 40 05 00 00 30 00 00 00 00 00 00  // .....@...0......
    0780: 00                                               // .
