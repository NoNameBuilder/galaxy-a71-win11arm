# WINPEDEPLOY1-AUDIT — `scripts/deploy-winpe-pe.py` (pe partition creation)

Verdict: **PASS (host-side, synthetic images only).** Tool creates the
`pe` GPT partition by shrinking `userdata`, dry-run by default,
destructive `--execute` gated, partition contents never touched.
Contents push into `pe` is **NOT** done by this tool (see Limits).

Deliverables: `scripts/deploy-winpe-pe.py`, `scripts/test-winpedeploy1.py`,
this audit, `logs/phase-winpedeploy1-{harness,seed,harness-postclean}.log`.
Scratch `tmp/phase-winpedeploy1/` removed by the harness; verified absent.

## Spec compliance (per item)

1. **Parse GPT, bounds-checked, list partitions, verify CRCs, find
   userdata — DONE.** Header parsed with `struct` only after
   `len(raw) >= 92` check; entry geometry (`num`/`ent_size` from the
   header, generic — make-gpt.py writes 32×128), offsets, file size,
   sector alignment all checked before any read/unpack (FUZZ2 lesson:
   no unpack without a length check). Header CRC (crc32 over header
   with CRC field zeroed) and entries CRC verified for primary **and**
   backup; primary/backup entries must be byte-identical. Partitions
   listed (`PART [idx] name=... LBA [first,last] sectors=... bytes=...`).
   Target found by case-insensitive name `userdata`; if absent and
   exactly one `Windows` partition exists (the `scripts/make-gpt.py`
   synthetic shape), it is used with a loud `WARN` fallback line.
2. **Refusals (rc 1, clean `FAIL`, no traceback) — DONE:**
   - `pe` partition already exists (checked in dry-run and execute).
   - `userdata` smaller than shrink+minimum. Stated rule:
     `old_sectors >= 1638332 + 2048 = 1640380` sectors (839874560 B),
     i.e. userdata must keep ≥2048 sectors (1 MiB) after the shrink.
   - No writable GPT backup area: backup header/entries must exist,
     parse, CRC-verify, fit in the file; image must carry write bits;
     non-regular files (devices) refused outright.
   - Any `--whole`/`--whole-*`/`--whole=...` token refused rc 1 before
     argparse — whole-image deployment is not implemented at all.
   - Also: `--dry-run`+`--execute` together, pre-existing
     `IMAGE.bak-gpt`, bad `--pe-image`, missing/non-regular image.
3. **Plan — DONE, printed as a table.** Shrink 1638332 sectors;
   arithmetic verified in code (`assert 1638332*512 == 838825984`).
4. **Dry-run default / execute — DONE.** Default (and `--dry-run`):
   plan printed, nothing written, exit 0. `--execute`: writes GPT
   backup copy to `IMAGE.bak-gpt` (derived: `str(IMAGE)+".bak-gpt"`;
   primary GPT area + backup entries/header concatenated), then
   patches userdata `last_lba`, adds the `pe` entry, recomputes
   entries CRC and both header CRCs, writes primary+backup entry
   tables and headers. Only GPT sectors are ever seeked/written —
   partition contents untouched (sentinel-proven in test b).

## LBA math (quoted from TEST-GUIDE.md Step 2)

- Shrink: "1638332 sectors = 838825984 B (≈800 MiB, 799.967 MiB), **not**
  4 GiB" — and `1638332*512 = 838825984` (asserted in tool + harness).
- Phone deploy (`parted`, TEST-GUIDE step 4): `mkpart userdata ext4
  <U0s> <U0e-1638332>`; `mkpart pe fat32 <U0e-1638331> <U0e>` — 1638332
  sectors exactly, where `<U0e>` = old userdata end = last usable LBA
  (total−34), not disk end. Tool implements exactly this:
  `new_userdata_last = U0e-1638332`, `pe = [U0e-1638331, U0e]`.
- Host carrier image (for the later contents/slice step, **not** this
  tool): ESP LBA 34–1638433, `pe` LBA 1638434–3276765, byte offset
  838878208; slice extraction `dd bs=512 skip=1638434 count=1638332`.
  Whole-image `dd` of the carrier is PROHIBITED (TEST-GUIDE Step 2).
- Synthetic example (harness): 1024 MiB image, ESP [34,262177],
  userdata [262178,2097117] (1834940 sectors) → userdata shrinks to
  [262178,458785] (196608 sectors), `pe` [458786,2097117] (1638332
  sectors, 838825984 B, offset 234898432).

## Tests a–e (actual, `logs/phase-winpedeploy1-harness.log`, 37 checks PASS, ~6.5 s/run, `nice -n 10`)

Synthetic GPTs built live by `scripts/make-gpt.py` in scratch, with the
harness renaming `Windows`→`userdata` (entries+CRCs fixed in both GPT
copies). Re-parse after execute is independent harness code.

- **(a)** Dry-run on 2-partition synthetic ≥ spec: rc 0, plan table
  printed with pe [458786,2097117]/838825984 B, file sha256 unchanged,
  no `.bak-gpt`.
- **(b)** Execute: rc 0; `.bak-gpt` written (22016 B = 5120 primary
  area + 16896 backup area for the 32×128 geometry); re-parse: pe
  exists at correct LBA/size, userdata shrunk by exactly 1638332,
  ESP entry bytes byte-identical, userdata entry identical except
  `last_lba`, primary==backup entries, both CRC sets valid, and
  sentinel bytes inside ESP/userdata/pe-tail contents unchanged.
- **(c)** Pe-exists image (post-execute): dry-run rc 1 and execute
  rc 1, both "already exists", file sha256 unchanged.
- **(d)** Undersize (700 MiB image, userdata 1171388 sectors <
  1640380 required): execute rc 1 stating the shrink+minimum rule,
  sha256 unchanged, no `.bak-gpt`.
- **(e)** Truncated GPT (file cut to 1500 B): rc 1, clean `FAIL`
  (sector-alignment check), no `Traceback` in output.
- Extra: `--whole` refused rc 1. Seed mode (`--seed`): token flipped
  in a scratch copy (`Windows`→`userdatX`, CRCs stale) → tool rc 1
  (`FAIL primary entries CRC mismatch`), harness expect-success
  assert fires, harness rc 1 as designed
  (`logs/phase-winpedeploy1-seed.log`); post-cleanup rerun PASS
  (`logs/phase-winpedeploy1-harness-postclean.log`).

## Source states read live (this lane)

- `scripts/make-gpt.py` sha256
  `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`
  (GPT geometry/header format as parsed above).
- `scripts/make-winpe-image.py` sha256
  `61d55170d74d03366d2fcc08368f1952949447a7196344a72c30e14660ae5b65`
  (read live; may land mid-lane from FUZZFIX4 — interface used is only
  its `PE_TYPE` basic-data GUID and name-`pe` convention, confirmed in
  the live file).

## Limits

- **Partition creation only. Contents push NOT done:** `--pe-image`
  is accepted for information (existence/regular-file/size printed)
  and is never copied; no FAT formatting, no `dd`, no file push.
  The new `pe` region bytes are whatever the old userdata tail held;
  the TEST-GUIDE step-5 contents-push / slice-`dd` (skip=1638434
  count=1638332 on the host carrier) remains a separate manual step
  and is not performed here.
- Regular files only; no real device/disk operations performed or
  tested (synthetic GPT files in scratch only, per lane caps).
- `Windows`-name fallback exists for make-gpt.py-shaped synthetics;
  on a real phone image the `userdata` name is expected.
- Stdlib only, `nice -n 10`, ~7 s per harness run (≤60 s cap).
