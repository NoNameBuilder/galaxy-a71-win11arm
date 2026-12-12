# SHAFIX81-AUDIT — scripts/test-assets166.py HEALTH165 FAIL already resolved, no edit

Lane SHAFIX81 (report only first, no edits unless proven stable bug).
Python harness only (`nice -n 10 timeout 60`, ≤60s each, sequential).
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix81/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-assets166.py`,
`ASSETS166-AUDIT.md`, `HEALTH165-AUDIT.md` untouched — no stable bug).
Logs: `logs/phase-shafix81-*.log`.
Deliverables: `SHAFIX81-AUDIT.md`, `scripts/test-shafix81.py`,
`logs/phase-shafix81-*.log`.

HEAD: HEALTH165 turns `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
HEAD current this lane `9a483dfe1cec786fc26dc355e25907ff7e03d99b`
(prerun→poll→reruns identical).

## Verdict

`scripts/test-assets166.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-80 pattern).
HEALTH165 ran the subject while its audit lane was still editing the audit:
script ABSENT at HEALTH165 prerun → PRESENT 6239 B at turn/endprobe;
`ASSETS166-AUDIT.md` 18910 B at HEALTH165 headstart → 19013 B at endprobe (HEALTH165 verbatim).
The HEALTH165-turn audit version lacked tokens the settled script demands
(FAIL list verbatim below); settled audit now carries each of them
(lines 110, 150; prerun log `TOKEN_IN_AUDIT ... True` ×6).
Audit mtime is after the HEALTH165-turn log (timeline below).
Stable reruns rc0 twice now at HEAD
`9a483dfe1cec786fc26dc355e25907ff7e03d99b`.
Bug NOT stable/proven in settled harness+audit, no edit. Settled audits never edited.

Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.

## HEALTH165 claims (verbatim)

`scripts/test-assets166.py` rc1 (`logs/phase-health165-test-assets166.py.log`):

`TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']`
`RESULT FAIL`

HEALTH165 table verbatim (`HEALTH165-AUDIT.md` line 75):
`| scripts/test-assets166.py | 1 | TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913'] | logs/phase-health165-test-assets166.py.log |`
HEALTH165 classification verbatim: `FAIL-STATE: 1` — `scripts/test-assets166.py` rc1
this sweep, one run, no retry.
HEALTH165 subject line verbatim: script ABSENT at prerun, PRESENT 6239 B at turn/endprobe (appeared in-flight after prerun, before turn); `ASSETS166-AUDIT.md` PRESENT 19013 B at endprobe (18910 B at headstart, drift during sweep); `RESULT FAIL`; fail asserts verbatim `TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']`.
HEALTH165 in-flight note verbatim: ASSETS166 script appeared in-flight after prerun: ABSENT at prerun → PRESENT 6239 B at turn/endprobe; executed once at turn, FAIL rc1, no retry.

## Repro now (verbatim, twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-assets166.py` | 1 | 0 | `logs/phase-shafix81-rerun1.log` | `RESULT PASS` |
| `scripts/test-assets166.py` | 2 | 0 | `logs/phase-shafix81-rerun2.log` | `RESULT PASS` |

Rerun timing: rerun1 `elapsed_ns=88435970` (start_ns `1797053395913155199`),
rerun2 `elapsed_ns=89725035` (start_ns `1797053396075735112`); both rc0 ≤60 s.
Rerun logs `415 B` (rerun1), `415 B` (rerun2); sha256
`a7d7159571b1f0b8bda5835b09e80a24468c0aa4976479001a4963a04ff9ec29` (rerun1),
`3e767dce5926633ea9272b5bcd6a5112706ebd46681260bb7541a24a9f23027f` (rerun2).
Rerun2 live `DF_FREE_LIVE 7783227392` vs rerun1 `7783395328` volatile, printed only, not hard-asserted by subject.
rc1/FAIL does NOT reproduce on stable files + current HEAD `9a483dfe1cec786fc26dc355e25907ff7e03d99b`.

## Diagnosis: in-flight audit tail (stable poll)

Stable settled files (`logs/phase-shafix81-prerun.log`,
`logs/phase-shafix81-poll.log` 3 polls ~1 s apart; sha/size/mtime
identical prerun→poll→reruns, HEAD identical):

- `scripts/test-assets166.py` sha256
  `4b64b47b2230d71e1e9ef6ba7768b5342b7ca53f5213f59f110866d990cda9f4`,
  size `6239 B`, mtime_ns `1797053286098179379`.
- `ASSETS166-AUDIT.md` sha256
  `06e19eafe4e99c5f2fc63ff034e7fc8ea742aeef045a582eef5cd30480ef57df`,
  size `19013 B`, mtime_ns `1797053330073613962`.
- `HEALTH165-AUDIT.md` sha256
  `14e0619ac1794a6a254604ed2ebd687af07b12abcda650579838946f9d75fbef`,
  size `20610 B`, mtime_ns `1797053356750877763`.
- `logs/phase-health165-test-assets166.py.log` sha256
  `4e23b234408f101a06e736b10854bec0b66b0a9d54163befb264b193f5b30085`,
  size `638 B`, mtime_ns `1797053286516183508`.

Timeline: script mtime_ns `1797053286098179379`, HEALTH165-turn log
`1797053286516183508` (`418004129` ns after script), settled audit
`1797053330073613962` (`43557430454` ns after HEALTH165-turn log,
`43975434583` ns after script), HEALTH165 audit
`1797053356750877763` (`26677263801` ns after settled audit).
HEALTH165 itself notes audit `18910 B` at headstart → `19013 B` at endprobe (drift during sweep)
and script ABSENT at prerun → PRESENT 6239 B at turn.
HEALTH165 therefore executed the settled script against a still-being-edited audit whose
token set lacked the 6 FAIL tokens above; settled audit added them (lines 110, 150)
and passes rc0 twice. No stable token-logic bug proven, so no edit.
Note: briefed stale-token hypothesis (`b0ba53a8` vs actual HEAD token) rejected — actual HEAD
`9a483dfe1cec786fc26dc355e25907ff7e03d99b` unchanged HEALTH165→now, and settled audit carries
both `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` (ancestor chain line 150) and HEAD tokens.

## Harness

- `scripts/test-shafix81.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-80 pattern)`,
  decision token
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `scripts/test-assets166.py` token, HEALTH165 token form as found
  (`TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']` verbatim above),
  HEALTH165 table row verbatim above,
  `RESULT FAIL`, `RESULT PASS`,
  HEAD SHA `9a483dfe1cec786fc26dc355e25907ff7e03d99b`,
  timing tokens `88435970`, `89725035`, `1797053395913155199`, `1797053396075735112`,
  stable sha256/size/mtime_ns of subject script+audit,
  HEALTH165-AUDIT.md and its subject log (shas/sizes/mtimes above),
  timeline deltas `418004129`, `43557430454`, `43975434583`, `26677263801`,
  sizes `6239 B`, `19013 B`, `20610 B`, `638 B`, `415 B`, `18910 B`,
  sha256 `4b64b47b2230d71e1e9ef6ba7768b5342b7ca53f5213f59f110866d990cda9f4`,
  `06e19eafe4e99c5f2fc63ff034e7fc8ea742aeef045a582eef5cd30480ef57df`,
  `14e0619ac1794a6a254604ed2ebd687af07b12abcda650579838946f9d75fbef`,
  `4e23b234408f101a06e736b10854bec0b66b0a9d54163befb264b193f5b30085`,
  `a7d7159571b1f0b8bda5835b09e80a24468c0aa4976479001a4963a04ff9ec29`,
  `3e767dce5926633ea9272b5bcd6a5112706ebd46681260bb7541a24a9f23027f`,
  log paths `logs/phase-shafix81-rerun1.log`,
  `logs/phase-shafix81-rerun2.log`, `logs/phase-shafix81-prerun.log`,
  `logs/phase-shafix81-poll.log`, `logs/phase-shafix81-seed.log`,
  `logs/phase-shafix81-postcleanup.log`, `logs/phase-shafix81-cleanup.log`,
  `logs/phase-health165-test-assets166.py.log`,
  `tmp/phase-shafix81/`, `SCRATCH_ABSENT_OK`, `SHAFIX81-AUDIT.md`,
  `scripts/test-shafix81.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix81/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix81-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix81-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix81/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix81-cleanup.log`).
Deliverables only: `SHAFIX81-AUDIT.md`, `scripts/test-shafix81.py`,
`logs/phase-shafix81-*.log`.
