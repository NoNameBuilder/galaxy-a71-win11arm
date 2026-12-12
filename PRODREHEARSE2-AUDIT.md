# PRODREHEARSE2-AUDIT — `scripts/rehearse-production.py` (end-to-end chain)

Verdict: **INTEGRATION-SEAM (steps 1-3, 5-6 pass; step4 seam by design).**
Chain prodimg(payload) → deploy → push runs on synthetic scratch images:
prodimg payload + GPT plan verify, deploy refuses (prodimg pre-creates
`pe`), push then works on prodimg's `pe` slice. No REHEARSAL-PASS printed;
final line `REHEARSAL-FAIL step4 rc=1 INTEGRATION-SEAM ...`, exit 1.
LIGHT only, stdlib only, `nice -n 10`, ≤60 s/run, streaming copies,
scratch only `tmp/phase-prod-rehearse2/` (removed, verified absent).

Deliverables: `scripts/rehearse-production.py`,
`scripts/test-prod-rehearse2.py`, this audit,
`logs/phase-prod-rehearse2-{harness,seed,harness-postclean}.log`.

## prodimg sha start/end (concurrent FUZZFIX8 lane rule)

- Start: `edd8c0ea1639acb01c67588a120d763cbd40ff40b3e9194e9b9222bcdaf475c5`
  (matches PRODPAYLOAD1 end sha; that lane's `_Parser` preserved).
- End: `edd8c0ea1639acb01c67588a120d763cbd40ff40b3e9194e9b9222bcdaf475c5`
  — unchanged throughout this lane (re-checked after harness, seed, and
  post-clean runs). No flip. deploy-winpe-pe.py
  `20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`,
  push-winpe-contents.py
  `b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`
  (read-only use; none edited).

## Layout math (stated)

Prodimg floor forces >1 GiB logical even for tiny ISO: 34 front + ESP
1048576 sectors (536870912 B) + Windows 10240 + pe 1638332 (838825984 B)
+ userdata_min 2048 + 34 tail = 2699264 sectors = 1382023168 B. Chosen
`--size-bytes 1382023168` = that minimum (userdata exactly 2048 sectors).
Image is sparse `truncate`; only GPT/marker/ISO/sentinel/pe bytes written,
no fake pattern beyond real streamed synthetic bytes (ISO 5242880 B
deterministic pattern, pe-image 65536 B ≤1 MiB). `--allow-small-iso` used
(synthetic only, per PRODPAYLOAD1).

Window rule used (quoted from prodimg/PRODPAYLOAD1): `window = min(ISO
size, Windows capacity); an ISO larger than the Windows capacity is
REFUSED rc1 in preflight (never a truncated copy), so every successful
execute copies window = whole ISO`. Here window=min(5242880,5242880)=
5242880, capacity==ISO size, so windows-slice sha256 == ISO sha256 with
zero pad.

## Chain table (actual, both fresh runs identical; harness log)

| Step | Action | rc | Proof |
|---|---|---|---|
| 0 | workdir refusal test (harness) | 1 | `REHEARSAL-FAIL step0 rc=1 workdir refused: .../out/phase-prod-rehearse2-refuse-probe`, not created |
| 1 | synthetic ISO+pe-image, layout math | 0 | ISO sha256 `23259340a448dd45797a15d6da66e545ebe3d80056b23f9711d2df63f1e7a2df`, STEP1-PASS |
| 2 | `make-production-image.py --execute --iso SYN --out IMG --size-bytes 1382023168 --allow-small-iso` | 0 | `PAYLOAD windows offset=536888320 window_bytes=5242880 capacity_bytes=5242880 sha256=23259340… slice-verify=OK`, STEP2-PASS |
| 3 | GPT re-parse (deploy `load_gpt`) vs plan + slice sha | 0 | entries match EXPECTED; `STEP3-SHA windows_slice_sha256=23259340… == iso_sha256`; ESP marker present |
| 4 | `deploy-winpe-pe.py --execute` | 1 SEAM | exact: ``FAIL `pe` partition already exists; refusing (idempotency guard)`` |
| 5 | sentinels written, `push-winpe-contents.py --execute` 65536 B | 0 | `STEP5-SHA pe_slice_sha256=ca287d019e7b5a78868eeb3386d6a28ab817e4c0bb82ce7de0feedfa383f001e == pe_image_sha256`; 4 sentinels (esp_tail, userdata_first, pe_after_write, pe_tail) unchanged; windows slice unchanged |
| 6 | final GPT re-parse + table print | 0 | table below, matches plan, STEP6-PASS |

Seam handling (stated, not forced): on step4 rc1 + "already exists" + `pe`
present in GPT, rehearsal prints `STEP4-SEAM`/`INTEGRATION-SEAM`, continues
steps 5-6 diagnostically (proving push works on prodimg's pe), then exits 1
`REHEARSAL-FAIL step4 rc=1 INTEGRATION-SEAM ...`. Fix belongs to an
integration lane (prodimg should not pre-create `pe`, or deploy should
accept existing matching `pe`) — not done here (read-only rule).

## Final GPT table (both fresh runs identical)

```
ENTRY idx=0 name=ESP first=34 last=1048609 sectors=1048576
ENTRY idx=1 name=Windows first=1048610 last=1058849 sectors=10240
ENTRY idx=2 name=pe first=1058850 last=2697181 sectors=1638332
ENTRY idx=3 name=userdata first=2697182 last=2699229 sectors=2048
ENTRYTABLE-HASH sha256=df8bdc07e13e87eedc069ccc0f4bc9898ef6733fe4f7c5b3e8aacc620cc20f70
```

Offsets: Windows 536888320, pe 542131200 (1058850×512), pe written range
[542131200,542196736). Entry-table hash excludes per-run GPT GUIDs.

## Tests (harness `scripts/test-prod-rehearse2.py`, 36 checks PASS)

- Fresh run1+run2: both SEAM verdict (rc1, REHEARSAL-FAIL step4,
  INTEGRATION-SEAM, no REHEARSAL-PASS), STEP1/2/3/5/6-PASS, slice shas
  match (above), ENTRY lines + hash equal, img size 1382023168.
  (`logs/phase-prod-rehearse2-harness.log`)
- Rerun run1: rc1 clean `REHEARSAL-FAIL step2` — prodimg:
  ``FAIL --out ... already exists (pass --force to overwrite); no output written``
  (no `--force` ever passed). No traceback.
- Workdir outside `tmp/phase-prod-rehearse2/`: rc1 step0, not created.
- Seed (`--seed`): token `1058850`→`1058851` flipped in scratch copy →
  `REHEARSAL-FAIL step3 rc=1 GPT entries [...] != expected plan [...]`,
  harness expect-success assert fires, harness rc1 as designed
  (`logs/phase-prod-rehearse2-seed.log`).
- Post-cleanup rerun PASS, 36 checks, same hash
  (`logs/phase-prod-rehearse2-harness-postclean.log`); scratch absent after.

## Limits

Synthetic contents only: raw ISO bytes in Windows slice, placeholder ESP
marker, 64 KiB pattern in pe slice — no FAT/NTFS/WIM/boot claim. Deploy
step unverified on prodimg images because of the seam above (deploy's own
path is covered by REHEARSE1). Regular files in scratch only.
