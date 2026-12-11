# REPRO8 audit — 8-byte inner-FV diff, old FD11 (boot11) vs rebuilt FD11 (boot12)

Lane REPRO8. Host-only binary parse, no device ops, no rebuild, no git ops.
Scratch only `tmp/phase-repro8/` (deleted at end, verified absent).
Sources: `FD11BUILD2-AUDIT.md`, `BOOT11-AUDIT.md`, `BOOT12PACK-AUDIT.md`,
harness patterns in `scripts/test-fd11build2.py` / `scripts/test-boot12pack.py`.
Evidence logs: `logs/phase-repro8-innerdiff.log`, `-harness.log`, `-seed.log`,
`-harness-postclean.log`, `-seed-postclean.log`, `-harness-final.log`, `-cleanup.log`.

## Verdict

**Confirmed: exactly 8 differing bytes in the decompressed inner FV, single
run at inner offsets 247560–247567, all inside PcdDxe. Field is the first
8 bytes of the PE32 CodeView PDB70 GUID (lld PDB build-id: xxHash64 of the
PDB contents, LE), not a timestamp and not the PE checksum (both are 0 in
both builds). Inner FV is otherwise byte-identical (97 FFS table, all
code/data/DSDT identical); raw FD differs by 1057976 bytes solely by LZMA
cascade in the compressed FV_IMAGE. Fix spec: stamp/strip deterministic
PDB GUID before GenFv (1 line, below); `SOURCE_DATE_EPOCH` alone cannot
fix it.**

## 1. Extraction (embedded FDs + inner FV)

Method per BOOT11/BOOT12PACK audits: Android boot header v1 (page 2048),
kernel = gzip stream + DTB; gzip decompresses to EOF; plain payload =
BootShim 464 B + FD 3145728 B; FD = plain[464:].

| Artifact | Size | sha256 | gzip consumed |
|---|---|---|---|
| `out/Mu-a71-boot11.img` | 1564672 B | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | 1171173 B |
| embedded OLD FD | 3145728 B | `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` | — |
| `out/Mu-a71-boot12.img` | 1564672 B | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` | 1170907 B |
| embedded NEW FD (= live `out/SILICIUM_UEFI-windows11.fd`, byte-equal) | 3145728 B | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` | — |

Inner FV extraction (per FD10FV/test-fd11build2 pattern): outer
FVMAIN_COMPACT FFS `9E21FD93-9C72-4C15-8C4B-E77F1DB2D792` (FV_IMAGE,
type 0x0B) at FD offset 499712, single GUID_DEFINED section (type 0x02,
LZMA GUID `EE4E5898-3914-4259-9D6E-DC7BD79403CF`, data offset 24);
LZMA-alone decompress yields the inner FV blob, 9232392 B
(FV base 8 + FvLength 9232384, `_FVH` intact), 97 FFS entries.

| Inner FV (decompressed) | OLD (boot11) | NEW (boot12) |
|---|---|---|
| Length | 9232392 B | 9232392 B |
| sha256 | `5b0613884a70e8cb14299e4149aa15e41726210a2d32517e4a505ec6f7ae3efd` | `e6b6c0edc6638b0a7a1f1fe66749e8a49c2d0b1b02fec4642c97c40b6df70bba` |
| Compressed FV_IMAGE FFS size | 1137523 B (section 1137499 B) | 1137306 B (section 1137282 B, −217 B) |

## 2. Inner byte-diff + offset mapping (confirm: single PcdDxe run)

Inner diff: **count 8, one run, offsets 247560–247567** (0-based in the
decompressed blob; 247561–247568 1-based). No other differing bytes.

| Level | Offset |
|---|---|
| Inner FV blob | 247560–247567 |
| Owning FFS | `80CF7257-87AB-47F9-A3FE-D50B76D89541`, UiName `PcdDxe`, type 0x07 (DXE_DRIVER), off 217440, size 91426; diff = FFS +30120 (0x7598) |
| FFS sections | RAW (0x19) @217464/220 B, DXE_DEPEX (0x13) @217684/22 B, **PE32 (0x10) @217708/91140 B**, USER_INTERFACE (0x15) @308848/18 B |
| PE32 section | payload @217712; diff = section +29852, payload +29848 (0x7498) |
| PE section | `.rdata` (VA 0x7000, RawPtr 0x5E00): diff = raw +0x1698, **RVA 0x8698** |
| CodeView record | `RSDS` @ inner 247556 (payload 0x7494 / RVA 0x8694); diff = record +4 = **GUID bytes 0–7 of 16** |
| CodeView record rest | GUID bytes 8–15 @247568–247575, Age (u32 = 1) @247576, PDB path (143 B incl. NUL, ends `…/Pcd/DEBUG/PcdDxe.pdb`) @247580; SizeOfData 167 B total |

Inner FFS table (97 entries: offset/GUID/UiName/size/type) is identical
old vs new. RSDS scan corroboration: 45 CodeView records in the inner FV,
44 with the `LLD PDB.` GUID tail; the only differing record is PcdDxe @247556.

## 3. Field identification (PE32 parse, both builds)

PcdDxe PE32+ header (MZ e_lfanew 0x78): machine 0xAA64 (AARCH64), 105
sections, optional magic 0x20B. DataDirectories in both builds, only:
[3] exception RVA 0xB000/0x270, [5] basereloc RVA 0x70000/0x74,
[6] debug RVA 0x8678/0x1C → fileoff 0x7478 in `.rdata`.
Debug entry @0x7478: Characteristics 0, TimeDateStamp 0, version 0.0,
Type 2 (CODEVIEW), SizeOfData 167, AddressOfRawData 0x8694,
PointerToRawData 0x7494. All identical old vs new except the GUID below.

| Candidate | Evidence | Verdict |
|---|---|---|
| COFF `TimeDateStamp` | payload 0x80, value **0 both builds** | rejected (not the diff; already deterministic) |
| PE32+ `CheckSum` | payload 0xD0 (opt+64), value **0 both builds** | rejected |
| Debug-entry `TimeDateStamp` | @0x747C, value **0 both builds** | rejected |
| Timestamp decode of the 8 B | LE u32 halves: old `0xD0D2DEE5`→2081, `0xC98B225B`→2077; new `0x355D68B8`→1998, `0x2B6F63B6`→1993 (UTC) — incoherent | rejected |
| Random GUID slice | GUID-shaped, but deterministic by construction (below) | refined: **PDB70 build-id hash** |

Identification: the 8 bytes are the **first half of the 16-byte PDB70
CodeView GUID** (Data1/Data2/Data3) in the RSDS record. lld-link sets this
GUID to `xxHash64(PDB file contents)` stored little-endian in bytes 0–7,
with the literal `LLD PDB.` in bytes 8–15 (LLVM r342334; Age always 1 in
this mode). The fixed `LLD PDB.` tail, identical in both builds and in
44/45 RSDS records, is the fingerprint. Therefore the GUID changes iff
`PcdDxe.pdb` bytes change; the PE image code/data around it is unchanged,
so the PDB difference is debug-info-only (source-checksum/line/module
streams). Which PDB record differs cannot be identified from the FDs
alone (the PDB is not embedded; the old PDB is gone) — bounded claim.

| Build | 8 bytes (file order) | LE u64 | Full 16-byte GUID |
|---|---|---|---|
| OLD | `e5 de d2 d0 5b 22 8b c9` | `0xC98B225BD0D2DEE5` = 14522739201127145189 | `d0d2dee5-225b-c98b-4c4c-44205044422e` |
| NEW | `b8 68 5d 35 b6 63 6f 2b` | `0x2B6F63B6355D68B8` = 3129829900276295864 | `355d68b8-63b6-2b6f-4c4c-44205044422e` |

Tail bytes 8–15 both builds: `4c 4c 44 20 50 44 42 2e` = ASCII `LLD PDB.`

## 4. Outer diff (LZMA amplification)

Outer FVMAIN_COMPACT carries the inner FV as one GUID_DEFINED/LZMA
FV_IMAGE section (verified: type 0x02, LZMA GUID, doff 24, both builds).
An 8-byte change at inner offset 247560 perturbs the LZMA stream from that
point on, so the compressed bytes diverge almost everywhere after it —
1057976 raw FD bytes differ (first at FD offset 8413 = byte 8414 1-based)
and the compressed FFS shrinks by 217 B, while the decompressed diff stays 8 B.

## 5. Reproducibility verdict + fix spec

Reproducible except this field: **yes at decompressed-FV level** (inner
length, all 97 FFS offsets/sizes/GUIDs/UiNames, all PE code/data and DSDT
identical; only the PcdDxe PDB GUID hash prefix differs). **No at raw-FD
level**, because LZMA amplifies that 8 B into a 1057976 B raw diff.

Fix spec (1 line, spec only — no script edit in this lane): after lld-link/GenFw and before GenFv, stamp every module RSDS/PDB GUID+Age to a fixed deterministic GUID (or strip the debug directory); `SOURCE_DATE_EPOCH` alone does not fix it, because the build script already exports `SOURCE_DATE_EPOCH` and COFF/debug timestamps and PE CheckSum are already 0 in both FDs — the GUID is a hash of PDB contents, independent of timestamps.

## Harness / seed

`scripts/test-repro8.py` (stdlib): re-extracts both embedded FDs, verifies
audit SHAs, decompresses both inner FVs, asserts inner count == 8 at
247560–247567, FFS table identical (97), PcdDxe/PE32/RSDS mapping,
GUID bytes/tail/age, COFF ts == 0, CheckSum == 0, debug entry fields,
RSDS-only-diff, outer FV_IMAGE sizes, raw diff 1057976 @8413 (41 checks).

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-repro8.py` | **PASS rc0**, 41/41 | `logs/phase-repro8-harness.log` |
| `--seed` (byte flip at inner 248560 in tmp copy) | **FAIL rc1** expected: inner count 9 ≠ 8, offsets + extra 248560, new-inner sha; production untouched | `logs/phase-repro8-seed.log` |
| Post-cleanup harness | **PASS rc0** | `logs/phase-repro8-harness-postclean.log` |
| Post-cleanup seed | **FAIL rc1** expected, same asserts | `logs/phase-repro8-seed-postclean.log` |
| Final harness | **PASS rc0** | `logs/phase-repro8-harness-final.log` |

Seed copy self-cleans `tmp/phase-repro8/seed/` (and the parent dir if empty).

## Cleanup

`tmp/phase-repro8/` deleted and verified absent after post-cleanup seed
self-clean and final harness (`logs/phase-repro8-cleanup.log`).
Production artifacts untouched (harness asserts boot11/boot12/live-FD
SHAs before/after seed; seed operates only on a tmp inner copy).
Deliverables only: this audit, `scripts/test-repro8.py`,
`logs/phase-repro8-*.log`.
