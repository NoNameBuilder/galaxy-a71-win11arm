# WIFI2 audit — firmware staging census follow-up to WIFI1 (phase-wifi2)

Lane WIFI2. Spec/census only. No staging writes, no builds, no device,
no network, no QEMU. Python stdlib census only (`nice -n 10`). Evidence:
`WIFI1-AUDIT.md`, `scripts/stage-drivers.py`, `scripts/test-wifi1.py`,
`vendor/drivers/Drivers/WLAN/qcwlan7150.inf` (UTF-16),
`qcsubsys7150.inf`, `qcpilEXT7150.inf`, `qcwlan7150.sys` strings,
`acpi/PILFW-AUDIT.md`, `INVENTORY.md:72-73`, stock DTS
`/home/signalss/a71-mainline/stock-a71.dts`, mainline
`/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/`
(`sm7150.dtsi`, `sm7150-samsung-a71.dts`, ath10k sources), hakios extract
`/home/signalss/a71/hakios/userland/fw-wifi/`. Harness:
`scripts/test-wifi2.py`. Logs: `logs/phase-wifi2-*.log`. Scratch only
`tmp/phase-wifi2/` (seed copy, self-cleaned, verified absent after).

## Verdict (answer first)

**WIFI2-GAP-NAMED.** Staged WLAN firmware on disk matches WIFI1 claims
exactly for the two files WIFI1 sized (`WLANMDSP.MBN`, `bdwlan.bin`),
and both are byte-identical to the Moorea pristine source. Gaps remain
exact: `bdwlan30.bin` absent (sys-hardcoded variant, §3) and
`regdb.bin` absent with no source file located in any scanned tree
(§4). Stock hakios-extract copies of both staged files exist but
**mismatch** staged hashes (§2). Exact missing files:
`Drivers/WLAN/bdwlan30.bin`, `regdb.bin` (any location).

## 1. Staged census vs WIFI1 claims

Staged tree location: WIFI1 quotes `vendor/drivers/Drivers/WLAN/`
(actual live path, dir holds exactly `Data.msc`, `WLANMDSP.MBN`,
`bdwlan.bin`, `qcwlan7150.cat`, `qcwlan7150.inf`, `qcwlan7150.sys`).
`scripts/stage-drivers.py` defaults differ: source
`tmp/phase-drivers2/moorea-pristine` (present live, HEAD
`3a2f39bc612f648c1e12c6dfa38821229b0e95c7` = script `EXPECTED_COMMIT`),
output staging `tmp/phase-drivers2/staging` (**absent live** — output
tree not persisted; the live staged copy is `vendor/drivers/`).
`vendor/firmware/` (named by `INVENTORY.md:72`) is absent live.

| File (staged path) | Size B | sha256 (live, re-hashed) | WIFI1 claim | Status |
|---|---|---|---|---|
| `vendor/drivers/Drivers/WLAN/WLANMDSP.MBN` | 3983056 | `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` | 3983056 B staged | MATCH |
| `vendor/drivers/Drivers/WLAN/bdwlan.bin` | 26328 | `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` | 26328 B staged | MATCH |
| `vendor/drivers/Drivers/WLAN/bdwlan30.bin` | — | — | not staged (gap #2) | ABSENT (confirmed) |
| `vendor/drivers/Drivers/WLAN/regdb.bin` | — | — | absent (gap #6) | ABSENT (confirmed) |
| `vendor/firmware/wlan/qca_cld/{bdwlan.bin,regdb.bin}` | — | — | named, tree absent | ABSENT (confirmed) |
| `tmp/phase-drivers2/moorea-pristine/Drivers/WLAN/WLANMDSP.MBN` | 3983056 | `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` | stage-drivers source | MATCH staged |
| `tmp/phase-drivers2/moorea-pristine/Drivers/WLAN/bdwlan.bin` | 26328 | `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` | stage-drivers source | MATCH staged |

Other `*.mbn` under `vendor/drivers/` (none wifi-adjacent beyond
WLANMDSP; pristine tree holds the identical 12-file set with identical
hashes): `Drivers/Graphics/DXKM/qcdxkmsuc7150.mbn` (14272,
`7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771`),
`Drivers/Graphics/DXKM/qcvss7150.mbn` (1159200,
`da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d`),
`Drivers/SOC/TrEE/fingerpr.mbn` (5364384,
`56ad3ed47e687f728e218f0595fe0768961cc48502ef6927c17961948b2680ea`),
`Drivers/SOC/TrEE/hdcp1.mbn` (45124,
`2b7c6e200878871d4a4a20971cabfbcf11c1dd531a9437fe3867644bdca64065`),
`Drivers/SOC/TrEE/hdcp2p2.mbn` (115462,
`4a9d964b6a271d012de0b8c383b8c29cfc607d3eb8c7b6c5c80db4ee9c3f6023`),
`Drivers/SOC/TrEE/hdcpsrm.mbn` (36610,
`b97b3d04b60b88b8043a909a6e64a378263faf822cde0282edbc64e3ce716ab4`),
`Drivers/SOC/TrEE/rtic.mbn` (304543,
`0f1e7d1bd986067ecc289c11e881cc33a3352a4bf0fb99bac9611b087b210e48`),
`Extensions/Subsystems/Audio/qcadsp7150.mbn` (14934572,
`f80f33852d7d6df9af419b27fe7b83eefcda1713eb8ad78b80692c8f27f5852b`),
`Extensions/Subsystems/Compute/qccdsp7150.mbn` (2922004,
`fad57be6adc65453fb24ff33ae8158b35bff3adcf97c79192d7d413b3d2ec911`),
`Extensions/Subsystems/Modem/qcmpss7150.mbn` (60827184,
`591e44b0793bcc6c06d92dd65e464f50dd25c7a9791c90af6cb52444da9aa1c5`).
No other `bdwlan*`/`regdb*` file exists anywhere under `vendor/`.

INF tokens (live decode): `qcwlan7150.inf` (28484 B) —
`CopyFiles = QcWlan.CopyFiles, bdwlanFiles, WlanFWFiles`,
`HKR,, Local,, %13%\WLANMDSP.MBN`, file lists `wlanmdsp.mbn` +
`bdwlan.bin` only; counts: `WLANMDSP.MBN` 1, `bdwlan.bin` 2,
`bdwlan30` 0, `regdb` 0. `qcsubsys7150.inf`:
`HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`.
`qcpilEXT7150.inf`: `SubsystemLoad\WCNSS, MemoryReservation … 0x00180000`.
WIFI1 §3/§4 INF claims reproduced exactly.

## 2. Stock-side comparison (read-only)

Stock extract located (not `STOCK-UNAVAILABLE`): WIFI1 §5 names the
hakios tree `/home/signalss/a71/hakios` (different-OS lane). Its phone
extract dir `/home/signalss/a71/hakios/userland/fw-wifi/` holds exactly
two same-named files. Provenance per
`/home/signalss/a71/hakios/userland/README.md:96-101`: pulled from the
phone's Android (`adb pull /vendor/firmware_mnt/image/wpss.… fw-wifi/`).

| File | Stock path | Stock size / sha256 | Staged size / sha256 | Result |
|---|---|---|---|---|
| `wlanmdsp.mbn` | `/home/signalss/a71/hakios/userland/fw-wifi/wlanmdsp.mbn` | 3813376 / `b31f58cadb9eed493a5f5450c5d7b0969656e8f7375d019ffe3a79b8ed41fdb2` | 3983056 / `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` | MISMATCH (size+sha) |
| `bdwlan.bin` | `/home/signalss/a71/hakios/userland/fw-wifi/bdwlan.bin` | 26328 / `a82ac8190f8e7f7ca814b50a900005546a602d36978ec3bc1b4e2e1dc8d079ca` | 26328 / `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` | MISMATCH (sha; size equal) |
| `bdwlan30.bin` | — | not located in any scanned tree | absent staged | NOT-LOCATED (both sides) |
| `regdb.bin` | — | not located in any scanned tree | absent staged | NOT-LOCATED (both sides) |

Interpretation (no guessing): staged copies are Windows/Moorea BSP
builds (byte-identical to Moorea pristine); stock copies are the
Android phone's builds. Mismatch is expected across those provenances
and is **not** by itself a staging defect — but staged ≠ stock, so no
stock-equality claim can be made for either file.

Scanned scope (filename walk, exact names `wlanmdsp.mbn`/`bdwlan.bin`/
`bdwlan30.bin`/`regdb.bin`, case-insensitive): `/home/signalss/a71-mainline`
(whole tree incl. `linux-mainline`, `linux-android` 75021 files) 0 hits;
`/home/signalss/a71/uefi` excl. `Build`/`.git` (19064 files) 0 hits;
`/home/signalss/a71/hakios` (1813) the 2 hits above;
`/home/signalss/a71/hakios-devices` (1739) 0; `/home/signalss/a71/artifacts`
(5) 0; `/home/signalss/a71/UniXNU` (14212) 0; `/home/signalss/a71/UniXNU-sweet`
(62) 0; `/home/signalss/a71/xnu-12377-hakios` (11478) 0;
`/home/signalss/a71/xnu-12377-hakios-deps` (17628) 0. Not scanned:
`/home/signalss/a71/tmp` (15G scratch build trees, not a WIFI1-referenced
stock tree) — absence claims are scoped to the scanned trees.

## 3. bdwlan variant logic — staged matches A71? NO

Evidence tokens (live):

- `qcwlan7150.sys` (2604808 B, sha256
  `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`):
  ASCII `\SystemRoot\System32\DRIVERS\bdwlan30.bin` ×1; UTF-16LE
  `%sbdwlan.b%s` ×1 and `%sbdwlanu.b%s` ×1 (adjacent string `%02X`
  also present; adjacency only — selection format unproven statically);
  `bdwlan.bin` ×0 in both encodings; `regdb` ×0.
- INF stages generic `bdwlan.bin` only (§1); no `bdwlan30` token in any
  vendor INF (full INF scan: `bdwlan30`/`regdb` hits 0).
- Mainline ath10k (the `ath10k_snoc` driver for `qcom,wcn3990-wifi`,
  `sm7150.dtsi:2750-2751`): `WCN3990_BOARD_DATA_SZ 26328`
  (`targaddrs.h:494`) — exactly the staged `bdwlan.bin` size. Size
  matches the WCN3990 board-data payload; the *name/variant* question
  is separate.
- No A71 board/project token on disk names a numeric variant: stock
  DTS `qcom,board-id = <0x00 0x00>` (`stock-a71.dts:12`), no variant
  token in the stock `qcom,icnss@18800000` block (:4977-4997) or board
  `&wifi` block (`sm7150-samsung-a71.dts:2159-2166`); hakios (Android
  lane) names it generically: `.board_data = "bdwlan.bin"`
  (`board_table.h:40`).
- Prior verdicts preserved: PILFW UNKNOWN #3 "INF `bdwlan.bin` vs
  sys-hardcoded `\DRIVERS\bdwlan30.bin` + `%sbdwlan.b%s` pattern — A71
  variant UNKNOWN"; WIFI1 gap #2 "`bdwlan` variant UNKNOWN".

**Staged variant matches what A71 needs: NO (exact).** Only generic
`bdwlan.bin` is staged; the sys-hardcoded `bdwlan30.bin` is absent
staged and unlocated in every scanned stock tree. Whether the
`%sbdwlan.b%s`/`%sbdwlanu.b%s` pattern falls back to the generic file
on A71 (board-id→suffix mapping) has no on-disk proof. Spec only: a
future staging lane must either source a real `bdwlan30.bin` (stock
phone extract route, §4) or prove on device that the pattern resolves
to the staged generic file. This lane stages nothing.

## 4. regdb provenance (spec only)

- **Required by Windows driver? No on-disk evidence.** `regdb` count 0
  in `qcwlan7150.inf`, `qcsubsys7150.inf`, `qcpilEXT7150.inf`, all 110
  vendor INFs, and `qcwlan7150.sys` (ASCII+UTF-16). Nothing in the
  staged Windows pack names or copies a `regdb.bin`.
- **Required by mainline ath10k? No token.** `regdb`/`reg_db`/`REGDB`
  lines in `drivers/net/wireless/ath/ath10k/` (`linux-mainline`):
  0 hits. (ath10k fetches `board.bin`/`board-2.bin`/`eboard.bin`
  instead — different naming lane.)
- **Required by Android/hakios lane? Named, apparently optional.**
  `board_table.h:40`: `.board_data = "bdwlan.bin", .regdb = "regdb.bin",
  .msa_memory = 0x97500000, .msa_memory_size = 0x00180000`;
  `wlfw.c:577` sends it via QMI (`ATH11K_QMI_BDF_TYPE_REGDB`) with the
  comment (:572-576) "the regulatory database, whose fate qmi.c does
  not look at"; `wifi.c:3782` maps `regdb.bin` name → board file.
  Yet `fw-wifi/` contains no `regdb.bin` (only the two files in §2;
  the dir is gitignored/phone-pulled per README:107-108).
- **Source file located? NO.** No `regdb.bin` in `vendor/` (tree
  `vendor/firmware/wlan/qca_cld/` named by `INVENTORY.md:72` absent
  live), Moorea pristine, or any scanned stock tree (§2 scope).
  `INVENTORY.md:72` expectation (`vendor/firmware/wlan/qca_cld/regdb.bin`)
  is unmet on disk. Whether the Windows sys embeds its regulatory DB
  or needs none remains unproven — no token either way (§3 pattern:
  absence here is absence of evidence, stated as such).
- **Needed-spec (only if a future Windows device lane logs a regdb
  request/failure):** obtain the phone's own file via the documented
  extract route (`/vendor/firmware_mnt/image/…`, README:101 pattern)
  or an SM7150/WCN3990 CLD vendor drop, stage as `regdb.bin` beside
  `bdwlan.bin`, re-census hash. Do not invent contents. Until such a
  log exists, `regdb.bin` stays a named gap, not a proven blocker —
  the proven top blocker remains WIFI1's PIL load (gap #1), with
  DISM/WRST/IRQ+32 (WIFI1 gaps #3–#5) untouched by this census.

## 5. Harness

`scripts/test-wifi2.py` (stdlib only, `nice -n 10`, ≤30s/run): live
re-hash of staged `WLANMDSP.MBN` + `bdwlan.bin` (vendor + Moorea
pristine), hakios stock copies, and `qcwlan7150.sys`; asserts exact
sizes/shas from §1/§2 tables, live absence of `bdwlan30.bin` /
`regdb.bin` / `vendor/firmware/`, INF tokens (`Local %13%\WLANMDSP.MBN`,
`bdwlanFiles`, `WlanPathMapping` remote path), sys tokens
(`bdwlan30.bin`, `%sbdwlan.b%s`, `%sbdwlanu.b%s`, `regdb`×0), this
audit's tokens (verdict `WIFI2-GAP-NAMED`, all four sha256s, `NO`
variant verdict). `--seed` flips the staged `WLANMDSP.MBN` sha prefix
in a tmp copy of this audit under `tmp/phase-wifi2/` → token check
must FAIL rc1 (expected). Scratch removed on exit in all modes.
Logs: `logs/phase-wifi2-harness.log` (PASS rc0),
`logs/phase-wifi2-seed.log` (FAIL rc1, expected),
`logs/phase-wifi2-harness-postcleanup.log` (PASS rc0 after cleanup).
