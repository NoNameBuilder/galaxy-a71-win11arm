# WEBHAKIOS7-AUDIT - hakios a71/docs/bringup.md diff e16149a..85f10e23 vs our A71 Windows boot hang

Scope: LIGHT only. No emulation/QEMU, no builds, no clone (single-file
fetch per ref only, see section 1). Python stdlib harness only,
`nice -n 10`. Scratch only `tmp/phase-webhakios7/` (removed at lane
end, verified absent). Logs `logs/phase-webhakios7-*.log`.
Date: 2026-12-12.

Context read: `WEBHAKIOS6-AUDIT.md` (HEAD
`85f10e23b8185adf854df78f63a721a0012b6240`, 3 commits past
`e16149a92b6a666df0356ed06bb10ea2e389a557`, `NO-NEW-LEAD` code-wise,
only `a71/docs/bringup.md` touched), `BISECT-PROTOCOL.md` (FD2 first,
boot11 only if FD2 passes DxeCore; Stage 0 whole-screen photo first;
candidate ASSERT texts `MemoryProtectionSupport.c(529)` /
`Gcd.c(2791)`), `OUTCOME-AUDIT.md` rows skim (R02/R03 FD2 classes,
R07 DXE Heap lookup fail, terminal NO-FLASH rows). Our hang:
FD10/FD16 hang after DXE Heap, assert unphotographed.

## 1. Fetch proof (method + URLs)

HEAD verify: `git ls-remote https://github.com/NoNameBuilder/hakios.git HEAD`
returned `85f10e23b8185adf854df78f63a721a0012b6240	HEAD` rc0 -
HEAD still `85f10e23b8185adf854df78f63a721a0012b6240`, not moved.
Token: `HAKIOS-HEAD-FULL-85f10e23b8185adf854df78f63a721a0012b6240`.

Method: `curl -fsSL --max-time 30 -o <scratch> <raw URL>` per ref
(single file `a71/docs/bringup.md`, no clone, no API contents call):

- base: https://raw.githubusercontent.com/NoNameBuilder/hakios/e16149a92b6a666df0356ed06bb10ea2e389a557/a71/docs/bringup.md
- head: https://raw.githubusercontent.com/NoNameBuilder/hakios/85f10e23b8185adf854df78f63a721a0012b6240/a71/docs/bringup.md
- attribution intermediates (same method/pattern, refs from
  WEBHAKIOS6 section 2): `dbdce752edacfe72dd6304ac68dd23f1bab3d696`,
  `98866ceb1a42034d4f0aaa2bd1dcbdae3fd48eee` under
  `https://raw.githubusercontent.com/NoNameBuilder/hakios/<sha>/a71/docs/bringup.md`

| ref | blob sha256 | size B | lines |
|---|---|---|---|
| `e16149a92b6a666df0356ed06bb10ea2e389a557` | `6638bd8ddf10a7a3dfb1f214347c6b34110685366474ae46d2232dd482351eb6` | 48587 | 712 |
| `dbdce752edacfe72dd6304ac68dd23f1bab3d696` | `20578f687c9f28eb168e9b3d9bab78dcff926107fc87d59bf72fb576b314e3e1` | 50462 | 724 |
| `98866ceb1a42034d4f0aaa2bd1dcbdae3fd48eee` | `0856b3cc2597e79432df09109856ec6d67a8e6764e5664856fb2bd1ff365dbfa` | 50909 | 730 |
| `85f10e23b8185adf854df78f63a721a0012b6240` | `d7696ac5c83ad98880a3501053a45d15c1f425ee2b2504c71e4079e3e9644dbf` | 51804 | 737 |

Scratch copies saved under `tmp/phase-webhakios7/` during lane
(removed before delivery; harness re-fetches deterministically).
Raw evidence: `logs/phase-webhakios7-fetch.log` (ls-remote,
sha256sum, wc, unified diff).

## 2. Line diff stats

`ADDED-25` `REMOVED-0` `CHANGED-0` (pure insert, no replace/delete):
`LINES-712-TO-737`, +3217 B (48587 -> 51804). Single insert hunk -
old lines 1-662 and old line 663 (`## Sources` follows) byte-identical;
new lines 663-687 inserted before `## Sources` (now line 688).
Per-adding-commit (intermediate blobs): `dbdce75` +12 lines (724),
`98866ce` +6 lines (730), `85f10e2` +7 lines (737); 12+6+7=25.
Subjects verbatim (WEBHAKIOS6 section 2):
`[DOC] bringup status panel/wifi/DSI/cand88`,
`[DOC] bringup cand88 landed update`,
`[DOC] bringup queue-closed cand89 gates-ready update`.

Keyword scan over the 25 added lines (case-insensitive substring;
`boot|hang|assert|heap|memmap|dxe|gcd|timer|photo|screen|windows|uefi|pit|download`):
`boot` 1 (line 672 `Next boot: B87b ... go pending` - XNU cand,
pending), `hang` 1 (line 665 `unchanged` substring - false
positive), `screen` 1 (line 683 `touchscreen` substring - false
positive); `assert|heap|memmap|dxe|gcd|timer|photo|windows|uefi|pit|download` = 0 hits.

Full text of all 25 added lines (737-line numbering; blank lines
included - under the 200-line quote cap, quoted in full):

```text
## Status 2026-12-12 (panel/wifi/DSI/cand88)

Update 2026-12-12 superseding cand83 stopping point above; `## Sources` below unchanged. Basis `tmp/bringupaudit/report.md` (0/6 stale tokens at devices `e16149a9`).

- Panel chain landed (xnu, local): dsiextra `b46254574f2e1b3ead598b15f82ef43a1ceaba44` `[PANEL]` DSI FIFO/packer API (`tmp/dsiextraexec/report.md`); board.h `00ad4ca9c7127f8d0ae67462d06241c7ace0f196` `[PANEL]` S6E3FA9 feature bit + panel struct (`tmp/boardpanelexec/report.md`).
- Platform landed (xnu, local): tlmm `767286e067f81c9a280dce36b7f445b53cb00ef8` `[PLATFORM]` tlmm TLMM_INTR defines+helpers (`tmp/tlmexec/report.md`; also `tmp/cand88plan/report.md` SS0); board_table `4593744bd73096d2ff2021063de27097361742e0` `[PLATFORM]` landed BUT generated/gitignored force-add caveat - durability trace `tmp/board-tablegen` pending main reset-vs-keep verdict, do not treat as resolved (`tmp/boardtableexec/report.md`, `tmp/statusnow/report.md` SS13).
- Wifi landed earlier (xnu, local): `33a9a598fb8b511536b0ca7ced619f6376d94ad3` `[WIFI]` wifi3990 board driver + scm/board deps (`tmp/wifiimportexec/report.md`).
- Hakios DSI-read v2: local `892324b76b2c6a59184343d2fbfea23f55f8e9d2` `[PANEL]`, ahead 1 vs `origin/common` `9892046e`, NOT pushed; syntax PASS, cand88 link + device proof pending (`tmp/dsireadv2exec/report.md`; push verdict NO `tmp/hakiospush/report.md`).
- cand88: Option A plan (`tmp/cand88plan/report.md`); build in flight, pins TBD - no `tmp/cand88pack/report.md` at write time, no image sha/size claimed.
- Next boot: B87b `1278998340ae2d7af57e7e444d7c805695105ea8b2ff6a02f317e8f46a3ed8e1` (9066496 B) - user exact-sha go pending (`tmp/flash87bprep/report.md`); cand88 separate go after, own exact sha.
- Queue (`tmp/statusnow/report.md` SS13): scm (held pending board_table verdict) -> sec_ts(+pdc) -> modemguard guard-only -> adreno inert.

## Update 2026-12-12 (cand88 landed)

- cand88 LANDED BUILD+PACK PASS both passes EXIT:0 (`tmp/cand88pack/report.md` §3/§5); img `9454470f4bf9cb37cde935f02e612f7bed04f9e031090c1352de8023857ca79f` 9066496 B, kernel `951c249e7cef…074b` 18479688 B; kernel-only diff vs B87b.
- Unflashed; separate user exact-sha go required (`tmp/cand88pack/report.md` §7), no go carries over.
- Supersedes line 671 above: "build in flight, pins TBD" is stale.

## Update 2026-12-12 (queue closed / cand89 gates-ready)

- Queue closed: `767286e06` [PLATFORM] tlmm: TLMM_INTR defines+helpers (sec_ts prerequisite) -> `117c44e9b` [PLATFORM] scm: hakios_scm_io read/write (sec_ts prerequisite) -> `dd709e025` [TOUCH] sec_ts: Samsung sec touchscreen IRQ/polling + pdc.h (src87 lineage) -> `ecd9e28fb` [MODEM] guard modem init for SM7325 || SM7150 -> `c9faff69f` [GPU] adreno_profile: Adreno-618 refusal (`tmp/queueclosed/report.md`); link/device NONE.
- Remaining delta only: generated `board_table.h`/`kconfig.h` (+ `wlfw_wcn3990.h` absent-real/src87-disk-only) / keep-real ft trio differ expected / `drivers.c` modemguard-ahead-of-src87 intentional.
- cand89 real-lineage build gates-ready (`tmp/cand89gates`), unflashed; separate own-go exact-sha required, no go carries over.
- Hakios ahead1 NO-push (DSI-read v2, line 670 pin); device `panel:id` pending.

```

## 3. Changed sections - relevance verdicts vs FD10/FD16 hang

| section (HEAD lines) | adding commit | verdict | why (discriminated) |
|---|---|---|---|
| `## Status 2026-12-12 (panel/wifi/DSI/cand88)` (663-674) | `dbdce752edacfe72dd6304ac68dd23f1bab3d696` | `DARWIN-ONLY` | XNU-local panel/tlmm/wifi commits (`(xnu, local)` lines 667-669), DSI-read v2 local not pushed with `cand88 link + device proof pending` (670), B87b `user exact-sha go pending` (672). Zero heap/memmap/DXE/GCD/assert/photo content. Our hang is pre-OS UEFI (post DXE Heap, DxeCore GCD/memprot window per BISECT-PROTOCOL); XNU DSI/panel progress cannot rename a bisect split or a photo duty. |
| `## Update 2026-12-12 (cand88 landed)` (675-680) | `98866ceb1a42034d4f0aaa2bd1dcbdae3fd48eee` | `DARWIN-ONLY` | Host BUILD+PACK PASS for a 9066496 B XNU cand image, kernel-only vs B87b; line 678 verbatim `Unflashed; separate user exact-sha go required`. Explicitly no device boot claimed. No FD-stack (3 MiB FD) or photo-protocol input. |
| `## Update 2026-12-12 (queue closed / cand89 gates-ready)` (681-687) | `85f10e23b8185adf854df78f63a721a0012b6240` | `DARWIN-ONLY` | XNU driver queue (tlmm/scm/sec_ts/modemguard/adreno) closed, line 683 ends `link/device NONE`; cand89 `unflashed` (685); `device panel:id pending` (686). Traps discriminated: `sec_ts` = Samsung touchscreen driver, not SEC phase / `Sec.c:62` window; `SM7150` = XNU modem-guard condition, not a UEFI memmap descriptor change. |

`RELEVANT-NEW-INFO-0`, `COSMETIC-0` (sections carry real XNU
progress, mislabelled as cosmetic would understate them - they are
simply Darwin-scoped). Sole process echo: upstream exact-sha go +
heimdall `--BOOT` prefix-readback discipline for their XNU cands -
already our BISECT-PROTOCOL flash/photo discipline, no new duty:
FD2-first order, Stage 0 whole-screen photo, whole-screen
last-line-first transcription unchanged (`OUTCOME-AUDIT` R02/R03
classes stand).

## 4. Full-device-boot claims at HEAD

Windows on A71 hardware at HEAD: `WINDOWS-MENTIONS-0` - zero
`windows|win11|microsoft` hits in the 737-line HEAD blob.
UEFI-PC track, pre-existing verbatim (present at both refs):

```text
Mu-Silicium/UEFI-PC:
user-tested black screen, track dropped. Linux mainline prep cancelled (user own test
```

XNU on A71 hardware at HEAD: pre-existing `BOOTED` claims present
at BOTH refs (15 lines containing `BOOTED` in each blob, byte-identical;
single-insert diff proves untouched by these 3 commits). Short
verbatim example (HEAD line 24):

```text
`0750f0f4...` flashed exact-sha (user DOWNLOAD), BOOTED
```

These are XNU cand kernels flashed via heimdall `--BOOT` (loader/
cmdline/ramdisk, launchd-era slack harvests) - not Windows, not our
UEFI FD images. Adding-commit sha: none in `e16149a..85f10e23` -
present at `e16149a92b6a666df0356ed06bb10ea2e389a557`, therefore
added at or before base; exact adding sha undetermined in this lane
(no history/blame fetch) and not needed: the 3-commit doc diff adds
no boot claim. `ADDED-DEVICE-BOOT-CLAIMS-0` - added lines assert
the opposite: `device proof pending` (670),
`Unflashed; separate user exact-sha go required` (678),
`link/device NONE` (683), `unflashed` cand89 (685),
`device `panel:id` pending` (686) - token `DEVICE-CLAIMS-PENDING-ONLY`.

## 5. Bottom line

`PLAN-CHANGE: N` - upstream doc change changes nothing in our next
device session. Bisect order stays FD2-first (Stage 1 bisect,
pristine only on class A, boot11 only on class B), photo duties
stay Stage 0 whole-screen/last-line-first with ASSERT verbatim,
FD stack choices unchanged. Reason: 25 added lines are
DARWIN-ONLY XNU status (host/local, unflashed, device NONE);
zero Windows-UEFI heap/memmap/DXE/GCD/assert/photo/pit content;
HEAD Windows/full-boot surface is a pre-existing dropped UEFI-PC
track plus pre-existing XNU BOOTED lineage, both untouched.

## 6. Harness / seed / logs

- `scripts/test-webhakios7.py` (stdlib only, `nice -n 10`): asserts
  audit tokens - both commit shas, both blob sha256s/sizes/line
  counts, intermediate attribution shas, `ADDED-25`/`REMOVED-0`
  stats, 3 section headers, pending-only claim fragments,
  section-4 quotes, `PLAN-CHANGE: N` verdict.
- Live re-fetch choice (stated): harness re-fetches BOTH raw blob
  URLs and the GitHub API HEAD (`commits?per_page=1`), each
  timeout 30 s, compare blob sha256/size + HEAD sha vs audit
  constants (deterministic post-cleanup; scratch copies deleted).
  Network/gh failure -> live checks `UNVERIFIED` skipped, harness
  asserts audit-internal tokens only (rc0 iff internal pass).
  Live mismatch -> FAIL rc1.
- Seed `--seed`: copies this audit to `tmp/phase-webhakios7/`,
  flips blob-sha token prefix `d7696ac5` -> `d7696acX` in the tmp
  copy; seeded verify must FAIL rc1; production audit untouched.
- Cleanup: `tmp/phase-webhakios7/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-webhakios7-*.log`.
- Deliverables only: this audit, `scripts/test-webhakios7.py`,
  `logs/phase-webhakios7-*.log`.
