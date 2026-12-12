# GUIDE44-AUDIT — PHONEREADY2 stale S1+S2 folded into PHONE-READY.md in place

Lane GUIDE44. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO device
ops. Python harness only (`nice -n 10`, <=60s per run); git read-only.
Scratch ONLY `tmp/phase-guide44/` (seed copy, self-cleaned, verified
absent at end). Logs `logs/phase-guide44-*.log`. Harness
`scripts/test-guide44.py`. ONLY edited doc: `PHONE-READY.md`.
Deliverables only: edited `PHONE-READY.md`, this audit,
`scripts/test-guide44.py`, `logs/phase-guide44-*.log`.

Sources read live: `PHONEREADY2-AUDIT.md` (RUNBOOK-STALE S1/S2 §2,
rows 9-10), `PHONE-READY.md` live (52 lines, step 7 `:48-52`),
`STOCK-READY.md` L40 supply-source + L17-18 AP meta on-disk form,
`WEBSTOCK2-AUDIT.md` (exact CP/CSC/HOME_CSC `.tar.md5` tokens §1 S2),
`STOCKZIP1-AUDIT.md` (AP-PRESENT: YES, CP-PRESENT: NO tokens §4,
5853721210 B), old harnesses `scripts/test-phoneready2.py`,
`scripts/test-stockready.py`, `scripts/test-safety1.py`,
`scripts/test-devsess2.py` (cap asserts: PHONE `lines <=52` forms).

## Verdict in one line

S1+S2 folded in place at PHONE-READY `:48-52` only (5 lines replaced,
52 lines kept): supply-source-found + CP/CSC-still-absent tokens added,
stale AP-absent wording replaced with on-disk AP-PRESENT: YES form.
No gate loosening (BOOT gate + STOP tokens untouched, safety1 census
unchanged PASS).

## Live facts

```text
PHONE-READY.md before: 52 lines, sha256 a565ac1b30c39ffe257b226c48a376ad7618af451bf005ff05b067fc14a5009c (PHONEREADY2 §0)
PHONE-READY.md after: 52 lines, 4724 B, sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe
git diff --numstat: 5 5 PHONE-READY.md (lines 48-52 replaced in place; count unchanged)
lines <=52 (got 52)
```

## Fix S1 — CP/CSC supply-source-found + still-absent-on-disk

Before (`PHONE-READY.md:48-52`, PHONEREADY2 row 9 / §2 S1: step 7
quoted only AP; `SUPPLY-SOURCE-FOUND` count 0):

```text
7. **Stock restore needs AP tarball.** Exact file:
   `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
   It is not present locally yet; until it arrives the phone may not boot Android after a `--BOOT` flash. Recovery and Download Mode
   remain reachable. CSC/OJM-only or BL-only files cannot restore the boot partition.
   Do not invent restore steps — ask the agent.
```

After (`PHONE-READY.md:51-52`):

```text
Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates): `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` named at source — user download same-package needed.
Still absent on disk: `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, slot readiness 2/4. Do not invent restore steps — ask the agent.
```

Tokens match `STOCK-READY.md:40` full supply form verbatim and
WEBSTOCK2 §1 S2 exact CP/CSC/HOME_CSC names; still-absent tokens
match STOCKZIP1 §4 / `STOCK-READY.md:40` (`CP-PRESENT: NO`,
`slot readiness 2/4`). Supply source found ≠ files on disk: user
same-package download still needed; STOP/`Do not invent restore
steps` kept — no gate loosening.

## Fix S2 — AP present-on-disk (was: non-meta name + not-present)

Before (`PHONE-READY.md:49-50`, PHONEREADY2 row 10 / §2 S2):

```text
`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
It is not present locally yet; until it arrives the phone may not boot Android after a `--BOOT` flash.
```

After (`PHONE-READY.md:48-50`):

```text
7. **Stock restore needs AP tarball.** Exact file on disk now (`AP-PRESENT: YES`):
`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
It is present locally now (5853721210 B); until same-package CP+CSC arrive the phone may not boot Android after a `--BOOT` flash. Recovery and Download Mode remain reachable. CSC/OJM-only or BL-only files cannot restore the boot partition.
```

Meta `_meta_OS13` name + `AP-PRESENT: YES` + 5853721210 B match
`STOCK-READY.md:17-18,30` and STOCKZIP1 §1/§4. Stale tokens
`It is not present locally yet` and the non-meta AP name removed.
`may not boot Android after a --BOOT flash` + recovery-reachable +
CSC/OJM-only warnings preserved (now keyed to CP+CSC arrival);
BOOT `≤` gate lines `:33-34,:42` untouched.

## Old harnesses (run pre + post, NOT edited)

| Harness | Pre rc | Post rc | Note |
|---|---|---|---|
| `scripts/test-phoneready2.py` | 0 PASS | 1 FAIL (4 fails) | Post fails are exactly its stale live asserts: `SUPPLY-SOURCE-FOUND count 0`, `CP_A715F count 0`, AP_NONMETA token, `It is not present locally yet` token — GUIDE44 intentionally flips all 4; its audit-token asserts (85 passes) still pass. Recorded rc1, harness not edited. |
| `scripts/test-stockready.py` | 0 PASS | 0 PASS | STOCK-READY untouched. |
| `scripts/test-safety1.py` | 0 PASS | 0 PASS | Proves no gate loosening: PHONE 52 lines + census `PHONE-READY.md: 17` token lines unchanged (new step-7 lines add no heimdall/fastboot/flash/Odin/dd token lines beyond the pre-existing `--BOOT` flash line). |
| `scripts/test-devsess2.py` | 0 PASS | 0 PASS | Audit-token harness, unaffected. |

Logs: `logs/phase-guide44-old-phoneready2-pre.log` (rc0),
`logs/phase-guide44-old-phoneready2-post.log` (rc1, 4 fails),
`logs/phase-guide44-old-stockready-{pre,post}.log` (rc0),
`logs/phase-guide44-old-safety1-{pre,post}.log` (rc0),
`logs/phase-guide44-old-devsess2-{pre,post}.log` (rc0).

## New harness / seed / cleanup

- `scripts/test-guide44.py` (stdlib only, `nice -n 10` <=60s):
  asserts PHONE-READY tokens `SUPPLY-SOURCE-FOUND` (full form),
  exact CP/CSC/HOME_CSC tokens, `CP-PRESENT: NO` / `CSC-PRESENT: NO`
  / `HOME_CSC-PRESENT: NO` / `slot readiness 2/4`, `AP-PRESENT: YES`
  as written + meta AP name + `5853721210`, stale AP_NONMETA +
  `It is not present locally yet` absent, preserved gate tokens,
  cap `lines <=52 (got 52)` + `==52`, plus this audit's tokens.
  Env `GUIDE44_PHONE=<path>` overrides phone path.
- Seed `--seed`: copies PHONE-READY.md to `tmp/phase-guide44/`,
  flips `SUPPLY-SOURCE-FOUND` -> `SUPPLY-SOURCE-LOST` in the copy,
  validates copy -> FAIL rc1 expected; production untouched;
  scratch self-cleaned every exit.
- Logs: `logs/phase-guide44-harness.log` (PASS rc0),
  `logs/phase-guide44-seed.log` (FAIL rc1 expected), post-cleanup
  reruns `logs/phase-guide44-postclean.log` /
  `logs/phase-guide44-seed-postclean.log`, and
  `logs/phase-guide44-cleanup.log` (scratch absent).

Deliverables only: edited `PHONE-READY.md`, this audit
(`GUIDE44-AUDIT.md`), `scripts/test-guide44.py`,
`logs/phase-guide44-*.log`. No other doc edited.
