# GPU13SUCALL1-AUDIT — SecureUcode token census across staged GPU driver binaries

Lane GPU13SUCALL1. LIGHT, read-only staged binaries, no builds/device/
network/QEMU/disassemblers. Python stdlib strings only (raw byte counts),
`nice -n 10`, ≤45s/run. Prior: `GPU12INFFW1-AUDIT.md`
(`vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf`, 77110 B,
sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`;
dests `qcvss7150.mbn` + `qcdxkmsuc7150.mbn` → DIRID 11 `system32` at
:310/:311, source declarations :60/:61), `GPU1-AUDIT.md` (staged binds:
DXKM `qcdx7150.inf`/`.sys`, `qciommu7150`, `qcsmmu7150`), `GPU4SUC1-AUDIT.md`
(DXKM suc window: `SecureUcodeLoad` @0x2a3ec8, `SecureUcodeAuthenticate`
@0x2a3ed8, suc table 850/8180/7180/8280 only, no 7150 entry).
Scratch only `tmp/phase-gpu13sucall1/` (removed, verified absent).
Logs: `logs/phase-gpu13sucall1-census.log` (+ harness logs §4).

## Verdict: GPU13SUCALL-NO-FILENAME-ANYWHERE

No staged Graphics binary references either 7150 `.mbn` filename, in
ASCII or UTF-16LE (§1–§2). The only `SecureUcode` hits in all 27 binaries
are the DXKM `.sys` control pair (`SecureUcodeLoad` x1 +
`SecureUcodeAuthenticate` x1, §3) — loader-role strings with no 7150
filename anywhere near them in any form counted here. The 7150 names
live in the INF dests and on disk as `.mbn` payloads (GPU12), not as
literals in any staged `.sys`/`.dll`.

## 1. Enumeration + per-file census (live, actuals)

Scope: `vendor/drivers/Drivers/Graphics/**/*.sys|*.dll` — sole subdir
`DXKM/`, **27 files** (1 `.sys` + 26 `.dll`), 106515064 B total.
Count 27 exceeds the task's 12-file cap note; all 27 were scanned and
are listed, so the anywhere basis is the full set, not a first-12 slice.

Hash method (stated): table hash is **full sha256 for the first 3
alphabetical files (†)** and **size + first-4KiB sha256 for files 4–27
(‡)**. DXKM `.sys` additionally full-sha256 verified as control in §3.
Live scan+hash elapsed <5s (census log), well under 45s — read-only.

Tokens counted per file (raw substring count Method): ASCII (A) `qcvss7150`,
`qcdxkmsuc7150`, `SecureUcode`, `.mbn`; plus UTF-16LE (U) `.mbn` and
U 7150-names (`qcvss7150`+`qcdxkmsuc7150` combined, each also individually
checked by harness). Counts order in table:
A `qcvss7150` | A `qcdxkmsuc7150` | A `SecureUcode` | A `.mbn` | U `.mbn` | U 7150-names.

| # | File (`.../Graphics/DXKM/`) | Size | Hash †full / ‡first4k | A qcvss7150 | A qcdxkmsuc7150 | A SecureUcode | A .mbn | U .mbn | U 7150-names |
|---|---|---|---|---|---|---|---|---|---|
| 1 | qcdx11arm32um7150.dll | 2003280 | bc89636220ad68e1629edbafa5821305bef71dd5c036183854dfb805f035cc58 † | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | qcdx11arm64xum7150.dll | 6601256 | 502b74ab64f0b4bf617de12c367553aa6e9470e9860c8723ec2e197836cc49b1 † | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | qcdx11chpeum7150.dll | 3649088 | 8d2d7c5fa0b46085ea69645902fe360034368370f953cf00d61069aa20d1f762 † | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | qcdx11x86um7150.dll | 2759432 | 36b8931dfeeade4d317a5671d807e297acf6b8e8265a4cc2b37e4b23e9b7689c ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | qcdx12arm32um7185.dll | 2811032 | 0883f10d5f0ef56ec17b0f9a1be713b247db4411c224a81a5ad379f531461942 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | qcdx12arm64xum7150.dll | 8472512 | 5fce132698399e130f5d17d5c7addb0a9f8e66278fe599d4c50e06c46343fdf5 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | qcdx12chpeum7150.dll | 4532280 | 5bf5853b86bf1d4b3ff183b97406431fbf32f4b19e053254b96c2cca998df143 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | qcdx12x86um7150.dll | 3703544 | 1462f0f794a5f7805464aa93e1cef89de06415672fd54f0405c72e54e83b771c ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | qcdxarm32compiler7150.dll | 8122248 | 5ff50e13dc8a14eaee3b0ab0f0b8f58c93c67d2af2844644e8fcd18497045a7d ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | qcdxarm64xcompiler7150.dll | 23046080 | f8a458ecc7b6735b6122df0673ff0c924c637e24db836e2234f7254d33a1f51e ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | qcdxchpecompiler7150.dll | 13517904 | b707d866b0d8c3abd4cb02a60f1e7f1c915b614a34281bea1413c289d325266e ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | qcdxkm7150.sys | 2875504 | cb37b79c9e82089095d943e59ca3a1a05acf8ff76f2ffc21b5b0d60be3757201 ‡ | 0 | 0 | 2 | 1 | 18 | 0 |
| 13 | qcdxsdarm32.dll | 912432 | bad71f21834fe7dcaf212477e888d527b54282395361278a3f5fed43928221b3 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | qcdxsdarm64x.dll | 5016600 | bea4415f81ef776235abb9326901b31aca82e0329323c68d468fe9a308ffbb6b ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | qcdxsdchpe.dll | 2920216 | 310eb0e0447bc1dc05def147cadd864db0867468b6fe6096e45f1c433a4585b0 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | qcdxsdx86.dll | 1278608 | ee8d13ac34a315d798a5a2da42811c12c1b147b1f26b9e3f21cfc40a0d77cda2 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | qcdxx86compiler7150.dll | 10083888 | ff9e28fbaae751449ca6a5f7c8d22efb5c55aba8688378f3f2f7e5f1a6734219 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 18 | qchdcpumd7150.dll | 72920 | b7b148e4d46e5cdc509a480f377ec6e6e9456db52e49bbc6c0d47ca184d9feec ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | qcvidencarm64xmfth2647150.dll | 1018584 | fdafd8e893c534045c1d9f05132ba0a1479a893af94ba901e8c26ff6f10b124e ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | qcvidencarm64xmfthevc7150.dll | 1018584 | e810b9aac0f58e5d389e3956db6ba8646144598be30db8751504102b60455b77 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | qcvidencarm64xum7150.dll | 202352 | 43b2b25c96e496563ca5d7f1d5685b96419a2b24d0bd6762aa831fda9be6106c ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | qcvidencmfth2647150.dll | 404696 | 16acac3b422175fb18ad872820c0e5d53621ee53a8244f417bcb528fcbb3ba62 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | qcvidencmfthevc7150.dll | 404696 | 5af2a4faac9c63c9a564d4cdfd63a374955b40b838895bf21573cf2679fbb9f0 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | qcvidencum7150.dll | 89816 | 0a0d26bb1396604557be2914b3d22b3b668d28386bf4c757200ec3748062aff9 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | qcvidencx86mfth2647150.dll | 449752 | d40f7a29bf2b3dfc8964c6adb0ad9acdcb4193a84dbd67b32da61832059c9527 ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 26 | qcvidencx86mfthevc7150.dll | 449752 | 1c7bfac0e6c81dd633fdbd6d6710d6c13c3e89a1abe8fdbcf8ada8bf1b7c67cc ‡ | 0 | 0 | 0 | 0 | 0 | 0 |
| 27 | qcvidencx86um7150.dll | 98008 | 9cf210855ca49244fa23c464bed35a1b8d346fc22dac08afe51c5e07e4e1be8d ‡ | 0 | 0 | 0 | 0 | 0 | 0 |

Summary: 7150-filename hits — `qcvss7150.mbn` core `qcvss7150` x0 and
`qcdxkmsuc7150.mbn` core `qcdxkmsuc7150` x0 in **every** file, ASCII and
UTF-16LE alike. `SecureUcode` top (only positive): `qcdxkm7150.sys` A x2;
other 26 files A x0 / U x0. `.mbn` positive only in DXKM `.sys`
(A x1, U x18, §3); all 26 DLLs x0/x0.

## 2. 7150-filename windows (±128 B, task 2)

None applicable: no file has any `qcvss7150` / `qcdxkmsuc7150` hit
(ASCII or UTF-16LE, §1), so there is no first-hit offset to window
(≤20-runs allowance unused). Contrast the INF, where the names are
present as UTF-16LE text (GPU12 :60/:61/:310/:311) — the reference is
INF/install-time only by this census, not a binary literal.

## 3. DXKM control re-verify (vs GPU4SUC1 / GPU12, no drift)

`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
full sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— **matches GPU4SUC1/GPU2SYS1 exactly, no drift headline**.

| Token (DXKM .sys) | Live actual | GPU4SUC1/GPU12 expected | Match |
|---|---|---|---|
| `SecureUcodeLoad` (A) | x1 @0x2a3ec8 | x1 @0x2a3ec8 | Y |
| `SecureUcodeAuthenticate` (A) | x1 @0x2a3ed8 | x1 @0x2a3ed8 | Y |
| `SecureUcode` (A total) | x2 | x2 (1+1) | Y |
| `qcvss7150` (A / U) | 0 / 0 | 0 / 0 | Y |
| `qcdxkmsuc7150` (A / U) | 0 / 0 | 0 / 0 | Y |
| `.mbn` (A / U) | 1 / 18 | A sampleap x1; U suc x4 + qcvss x13 + sampleap path x1 = 18 | Y |

Anchors re-found live: UTF-16LE `qcdxkmsuc850.mbn` @0x2a3e28 (first suc
table entry, GPU4 §1), UTF-16LE `qcvss8974.mbn` @0x2b6090 (first qcvss
entry). INF control: `qcdx7150.inf` 77110 B sha256
`f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b` matches
GPU12 (dests :310/:311 DIRID 11).

Supplemental (GPU1 binds, outside Graphics scope): `qciommu7150.sys`,
`qcsmmu7150.sys`, `qcsmmuti7150.sys` — all four tokens x0 ASCII and
UTF-16LE in each (harness-asserted). No SOC-side 7150/SecureUcode
reference either.

Reading: DXKM remains the only SecureUcode-string carrier (adjacent-to-
suc-table role per GPU4), but this census names **no loader for the
7150 filenames** — any 7150 load route would need a non-literal
(numeric/TZ-side or constructed-name) mechanism, which strings alone
neither evidence nor exclude. Not claimed beyond the counts.

## 4. Harness

`scripts/test-gpu13sucall1.py` (stdlib only, `nice -n 10`, ≤45s/run):
live Graphics enumeration (27 files, 106515064 B), per-file size +
table-hash (first-3 full / rest first-4KiB, §1) + ASCII/UTF-16LE counts
for all four tokens asserted against §1 actuals, DXKM full-sha +
`SecureUcodeLoad`/`Authenticate` offsets/counts + 7150 x0 + `.mbn`
A1/U18 anchors (§3), INF sha/size (GPU12), supplemental SOC sys zero
counts, this audit's tokens (verdict, DXKM/INF shas, all 27 table
hashes). `--seed` flips `02b3e5ab` DXKM sha prefix in a tmp copy under
`tmp/phase-gpu13sucall1/` → FAIL rc1 (expected). Scratch self-cleaned in
all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu13sucall1-census.log`,
`logs/phase-gpu13sucall1-harness.log`,
`logs/phase-gpu13sucall1-harness-seed.log`,
`logs/phase-gpu13sucall1-harness-postcleanup.log`.
