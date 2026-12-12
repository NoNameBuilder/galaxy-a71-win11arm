# WINPEPUSH1-AUDIT — `scripts/push-winpe-contents.py` (pe contents push)

Verdict: **PASS (host-side, synthetic files in scratch only).** Tool writes
a pe-image's bytes ONLY into the `pe` partition slice of an
already-deployed GPT image (one where `scripts/deploy-winpe-pe.py
--execute` has created `pe`), dry-run by default. No whole-image write
exists in the tool.

Deliverables: `scripts/push-winpe-contents.py`, `scripts/test-winpepush1.py`,
this audit, `logs/phase-winpepush1-{harness,seed,harness-postclean}.log`.
Scratch `tmp/phase-winpepush1/` removed by the harness; verified absent.

## Spec compliance (per item)

1. **Parse GPT, bounds-checked, require `pe`, slice from LBA×512 — DONE.**
   `pe` found by case-insensitive name; exactly one required. Byte offset
   `pe_offset = pe_first_lba * SECTOR`, partition size
   `(pe_last-pe_first+1) * SECTOR`. Sector-size source quoted:
   `scripts/deploy-winpe-pe.py` line 28 `SECTOR = 512`, its docstring
   "GPT format matches scripts/make-gpt.py (512 B sectors, 128-byte
   entries, header crc32 + entries crc32)"; `scripts/make-gpt.py` line 10
   likewise `SECTOR = 512`. All header/entry bounds, CRCs, backup-GPT
   consistency are the reused parser's checks (below).
2. **Refusals (rc 1, clean `FAIL`, no traceback) — DONE:**
   - no partition named `pe` (stated; "run deploy-winpe-pe.py first");
   - pe-image size > pe partition size, message states BOTH sizes;
   - pe-image size 0;
   - IMAGE == pe-image path (resolved-path and `samefile` check);
   - non-regular image or pe-image (devices refused outright);
   - also: more than one `pe`, slice past EOF, `--execute` without write
     bits, `--dry-run`+`--execute`, any `--whole*` token (refused before
     argparse, rc 1), missing files. Last-resort catch-all prints clean
     `FAIL`, never a traceback.
3. **Dry-run default — DONE.** No flag (or `--dry-run`): prints plan —
   pe LBA range, byte offset, partition bytes, bytes to write, write
   range, remainder-untouched bytes/range — writes NOTHING, exit 0.
4. **--execute — DONE.** Opens IMAGE `r+b`, seeks to `pe_offset`, streams
   the pe-image in 1 MiB chunks (never beyond
   `[pe_offset, pe_offset+len)`), flush + `os.fsync`, then re-reads the
   slice and compares sha256 against the pe-image sha256; mismatch is a
   clean FAIL rc 1. No whole-image mode exists by design.

## Reuse statement

GPT parsing is **imported, not forked**: the push tool loads its sibling
`scripts/deploy-winpe-pe.py` by path (`importlib.util`) and calls its
`load_gpt` / `parse_header` / `parse_entries` / `read_at` / `crc` /
`Fail` and `SECTOR` constant, with an `INFO GPT parse reused: imported
scripts/deploy-winpe-pe.py (GPT parse reused, not forked)` line printed
on every run. If that sibling is missing/unimportable the tool fails
clean rc 1 rather than silently using a copy. Live sibling shas:
deploy-winpe-pe.py
`20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`,
make-winpe-image.py
`61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65`
(post-FUZZFIX4; interface used is only the pe-image file it produces —
a 41943040 B baseline output fits the 838825984 B `pe` partition),
make-gpt.py
`703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`.

## Slice math (quoted)

- `pe` partition: 1638332 sectors = 838825984 B
  (`1638332*512 == 838825984`, asserted in deploy tool and harness).
- Synthetic deployed image (harness, 1024 MiB, ESP 128 MiB): userdata
  shrunk to [262178,458785], `pe` [458786,2097117], byte offset
  `458786*512 = 234898432`, partition bytes 838825984 (WINPEDEPLOY1 plan).
- Host carrier (TEST-GUIDE Step 2 step 5, for reference only):
  `dd bs=512 skip=1638434 count=1638332`, offset 838878208 — the carrier's
  own `pe` LBA range, not the deployed image's; this tool computes the
  range from the target image's GPT every run, never hardcodes it.

## Tests a–e (actual, `logs/phase-winpepush1-harness.log`, 48 checks PASS,
~12 s/run, `nice -n 10`)

Synthetics built live by the harness: `make-gpt.py` → rename
`Windows`→`userdata` (CRCs fixed) → `deploy-winpe-pe.py --execute` →
push with a 12345 B synthetic pe-image. Re-parse is independent harness
code.

- **(a)** Dry-run: rc 0; plan printed (`pe [458786,2097117]`,
  `byte_offset=234898432`, `bytes_to_write=12345`,
  `write_range=[234898432,234910777)`,
  `remainder_untouched_bytes=838813639`); IMAGE sha256 unchanged; slice
  does not yet equal pe-image.
- **(b)** Execute: rc 0; slice bytes == pe-image; prefix
  `[0,234898432)` sha256 unchanged; suffix `[234910777,EOF)` sha256
  unchanged (covers pe remainder, backup GPT, everything after);
  sentinels unchanged in ESP, userdata, just-before-slice,
  just-after-written, pe-tail; GPT entries byte-identical (ESP/userdata/
  pe entries untouched, CRCs valid); tool's own verify line reports
  slice sha256 == pe-image sha256.
- **(c)** Oversize (838826496 B = pe+512, sparse): rc 1, clean FAIL
  stating both sizes ("838826496 B exceeds `pe` partition size
  838825984 B"), no Traceback, IMAGE sha256 unchanged.
- **(d)** No-pe image (make-gpt+rename, no deploy): rc 1, clean FAIL
  "no partition named `pe`", no Traceback, IMAGE sha256 unchanged.
- **(e)** Truncated GPT (file cut to 1500 B): rc 1, clean `FAIL`
  ("not a whole number of 512 B sectors"), no Traceback.
- Extra: zero-size pe-image rc 1; IMAGE==pe-image rc 1; `--whole` rc 1;
  IMAGE sha unchanged after all refusals.
- Seed mode (`--seed`): token flipped in a scratch copy (`pe`→`pX`,
  CRCs stale) → tool rc 1, harness expect-success assert fires, harness
  rc 1 as designed (`logs/phase-winpepush1-seed.log`); scratch removed.
  Post-cleanup rerun PASS (`logs/phase-winpepush1-harness-postclean.log`,
  48 checks).

## Limits

- Pushes raw pe-image bytes only; it does not format FAT, mount, or
  copy a file tree — the pe-image must already be a FAT image/slice
  (e.g. from `scripts/make-winpe-image.py`), per TEST-GUIDE step 5.
- Requires the sibling `scripts/deploy-winpe-pe.py` for its GPT parser
  (stated reuse, above); copied alone, the tool refuses cleanly.
- Regular files only; no real device/disk operations performed or
  tested (synthetic files in scratch only, per lane caps).
- Stdlib only, `nice -n 10`, ~12 s per harness run (≤60 s cap).
