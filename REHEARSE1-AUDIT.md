# REHEARSE1-AUDIT — `scripts/rehearse-winpe-deploy.py` (end-to-end chain proof)

Verdict: **PASS (host-side, synthetic scratch images only).** Chain
make-gpt → deploy-winpe-pe → push-winpe-contents → production plan runs
end-to-end twice in fresh workdirs with identical final GPT entry table.
No emulation/QEMU, no builds, no real disk/device, stdlib only,
`nice -n 10`, each rehearsal well under 60 s.

Deliverables: `scripts/rehearse-winpe-deploy.py`,
`scripts/test-rehearse1.py`, this audit,
`logs/phase-rehearse1-{harness,seed,harness-postclean}.log`.
Scratch `tmp/phase-rehearse1/` removed by the harness; verified absent.

## Design choices (stated)

- **make-gpt via subprocess** (`sys.executable scripts/make-gpt.py`),
  not import — the rehearsal exercises real CLIs/rcs of every tool in
  the chain. GPT re-parse in step 4 reuses `scripts/deploy-winpe-pe.py`
  `load_gpt` by import (same parser push-winpe-contents.py reuses,
  WINPEPUSH1-AUDIT), so CRC/bounds checks are the proven ones.
- **Workdir rule:** `--workdir DIR` (default
  `tmp/phase-rehearse1/run1`) must resolve **under
  `tmp/phase-rehearse1/`**. Refused rc1 before creating anything:
  `/`, any path under real `out/`, any path outside that scratch tree.
- **Synthetic pe-image 65536 B (≤1 MiB), deterministic pattern**
  (`REHEARSE1-SYNTHETIC-PE\0` repeated), **not** the 41943040 B real
  `make-winpe-image.py` baseline: the push tool writes any regular
  file's bytes slice-only with sha-verify, so a small deterministic
  file proves the chain; a real WinPE image needs a PE tree (boot.wim
  etc.) + FAT tooling and proves nothing extra about GPT deploy/push,
  at 40 MiB and build risk. Synthetic contents only — no FAT/boot claim.
- **ISO floor:** `524288001` B = `MIN_ISO_BYTES` in
  `scripts/make-production-image.py`, source PRODIMG1-AUDIT.md §2
  (ISOHUNT `>524288000` B class; no repo builder minimum exists).
  Synthetic ISO is a sparse `truncate` to exactly that size.
- Existing `disk.img` in workdir is **not** rebuilt (step 1 notes it),
  so a rerun deterministically fails at the deploy step (pe exists).

## Chain table (actual, `logs/phase-rehearse1-harness.log`)

Synthetic shape: 1024 MiB image, ESP 128 MiB → ESP [34,262177],
userdata [262178,2097117] (1834940 sectors) before deploy.

| Step | Tool / action | rc | Proof quoted |
|---|---|---|---|
| 1 | `make-gpt.py --size-mib 1024 --esp-mib 128` subprocess; rename `Windows`→`userdata` (CRCs fixed, prim+backup); 5 sentinels written | 0 | `ESP=[34,262177] Windows=[262178,2097117]`, `STEP1-PASS` |
| 2 | `deploy-winpe-pe.py --execute` | 0 | shrink 1638332 s = 838825984 B; backup written 22016 B; `pe created` |
| 3 | `push-winpe-contents.py --execute` 65536 B synthetic pe-image | 0 | slice [234898432,234963968) sha256 `8a2b4bbe…6190f` == pe-image sha256 (tool verify + independent rehearsal re-read) |
| 4 | Re-parse GPT via deploy `load_gpt`; entry table + sentinels | 0 | final table below; 5 sentinels (ESP, userdata-first, before-slice, after-write, pe-tail) unchanged |
| 5 | `make-production-image.py --iso synth.iso --out prod.img --dry-run` | 0 | full PLAN printed (32 GiB default), `DRY-RUN … NOTHING written`, no prod.img created |

`REHEARSAL-PASS steps=5` printed only when all steps pass; any failure
prints `REHEARSAL-FAIL stepN rc=<subcommand rc or 1> …` and exits 1.

## Final GPT table (both fresh runs identical)

```
ENTRY idx=0 name=ESP first=34 last=262177 sectors=262144
ENTRY idx=1 name=userdata first=262178 last=458785 sectors=196608
ENTRY idx=2 name=pe first=458786 last=2097117 sectors=1638332
ENTRYTABLE-HASH sha256=15604720fdd3302374f782443dfc13d8af26c19443710604b5fae77e64971244
```

pe = 1638332 sectors = 838825984 B at offset 458786×512 = 234898432
(WINPEDEPLOY1/WINPEPUSH1 synthetic math). Entry-table hash is over
`idx:name:first:last` lines only — per-run random GPT unique GUIDs
(make-gpt/deploy uuid4) are excluded, so unequal raw images still hash
equal when the layout matches. That is the idempotence claim, no more.

## Tests (harness `scripts/test-rehearse1.py`, 30 checks PASS)

- **Fresh run1 + run2:** both rc0, `REHEARSAL-PASS`, STEP1–5-PASS,
  backup+image exist, prod dry-run wrote nothing; entry-table hash
  and ENTRY lines equal (idempotence above).
- **Rerun same workdir (run1):** rc1, clean
  `REHEARSAL-FAIL step2 rc=1` — deploy: `` `pe` partition already
  exists `` — no traceback, no REHEARSAL-PASS.
- **Workdir refusal:** `--workdir out/phase-rehearse1-refuse-probe` →
  rc1 `REHEARSAL-FAIL step0`, path not created.
- **Missing-prereq PATH test: SKIPPED (stated).** Tools are resolved by
  `ROOT/scripts` path + `sys.executable`, so stripping PATH cannot
  remove them without renaming real scripts — artificial/destructive.
  Not faked; absence would instead surface as step1/step4 FAIL rc1.
- **Seed (`--seed`):** rehearsal script copied into scratch,
  token `458786`→`458787` flipped, run fresh → rehearsal rc1
  (`REHEARSAL-FAIL step3 rc=1 slice sha256 != pe-image sha256`),
  harness expect-success assert fires, harness rc1 as designed
  (`logs/phase-rehearse1-seed.log`); scratch removed.
- **Post-cleanup rerun PASS** (`logs/phase-rehearse1-harness-postclean.log`,
  30 checks, same entry-table hash); scratch verified absent after.

## Source states read live (this lane)

- `scripts/make-gpt.py` sha256 `703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0`
- `scripts/deploy-winpe-pe.py` sha256 `20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`
- `scripts/make-winpe-image.py` sha256 `61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65` (interface only; 41943040 B baseline deliberately not used, see above)
- `scripts/push-winpe-contents.py`, `scripts/make-production-image.py` read live (CLI/plan/floor as used above).

## Limits

- **Synthetic contents only:** pe slice holds a deterministic byte
  pattern, not a FAT/WinPE image; nothing here proves bootability,
  FAT validity, or phone-side behaviour. Production step is dry-run
  plan only (its payload copy is an open IMPLEMENTATION-LIMIT per
  PRODIMG1-AUDIT, not claimed here).
- Regular files in scratch only; no real disk/device touched.
- Entry-table idempotence excludes GUIDs (layout equality, not
  byte-identical images — make-gpt/deploy GUIDs are random per run).
- Stdlib only, `nice -n 10`, ≤60 s/run cap (harness timeout 60 s/subrun).
