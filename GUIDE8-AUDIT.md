# GUIDE8-AUDIT — GUIDE7 fix spec applied to TEST-GUIDE.md (lane GUIDE8)

Host-only docs edit. Only `TEST-GUIDE.md` edited (plus this audit,
`scripts/test-guide8.py`, `logs/phase-guide8-*.log`). No device ops,
no git ops. Scratch only `tmp/phase-guide8/`, removed at lane end
(see Cleanup). Old harnesses `test-guide2/3/4.py`, `test-isospec.py`
NOT edited this lane.

Start sha verified unchanged: `TEST-GUIDE.md` live sha256
`36a5f6dd62f819e9a7a90eff76be30439a5096ffeddb6e7301d0e552e292732e`
matches `GUIDE7-AUDIT.md` snapshot token exactly
(`logs/phase-guide8-start-sha.log`); no drift, no STOP.
Lines 555 → 610.

New sha256 (post-edit): `939ca9dd426afe08d4afa3ef3d5e8d85a96c6fde4a8575f3cebc248152ff2920`
(`logs/phase-guide8-new-sha.log`); asserted in `scripts/test-guide8.py`.
Full diff: `logs/phase-guide8-diff.log` (hunks only at intro, Step 3
touch, Troubleshooting, §1 pointer+reflash, §4 drivers, §5 table).

Live shas re-checked this lane match spec values: bisect
`c4ff708b…c82`, pristine `d6fb941a…be7`, boot12 `81fbd008…3e5`,
boot11 `592331d9…c17`, live windows11 FD `b6444567…a82`.

## Row → edit mapping (GUIDE7 R1–R18, applied in G8 order)

| Row | Sev | GUIDE7 spec | Edit applied to TEST-GUIDE.md |
|---|---|---|---|
| R1 | blocks-user | G8-1 §1 reflash → BISECT order, FD2 first, do-not-reflash-for-photo | §1 tail replaced: `"Stage 0 skipped — phone already off"` + `do not reflash boot10/boot11 just to recreate Stage 0` (BISECT Stage 0 verbatim); old boot10/boot11 cmds retained only in a `Do not run … to reproduce the frozen screen for the photo` prohibition (see Ambiguity 2); Stage 1 FD2 bisect first (`heimdall flash --BOOT out/Mu-a71-boot-bisect.img`), photograph+classify (A)/(B)/(C); Stage 1.5 pristine only class (A); Stage 2 boot12 only class (B); stop+report between stages. Photo rule above (90×100, candidates) unchanged |
| R2 | blocks-user | G8-1: verify shas first, `heimdall detect` positive-only, BOOT-overwrite/AP-absent warning | §1: `sha256sum out/Mu-a71-boot-bisect.img out/Mu-a71-boot-pristine.img out/Mu-a71-boot12.img` first (stop on mismatch); `Continue only on a positive heimdall detect`; `BOOT overwrite risk — stock AP is absent:` … `is **not present locally yet**` … `the phone may not boot Android after a bisect flash` (BISECT Safety verbatim tokens) |
| R3 | blocks-user | G8-2 §5: live FD sha `b6444567…a82`, old FD sha not presented as live | §5 boot11 row: old FD `5989059b…50da1` marked prior-FD, `is **not** the live FD (standalone old FD unavailable)`; new boot12 row carries live FD `out/SILICIUM_UEFI-windows11.fd` 3145728 B sha `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` |
| R4 | blocks-user | G8-1/G8-2/G8-6: boot11 superseded by boot12, flash gated FD2+photo first, `NOT a hang-fix` | §1 Stage 2 cmd is boot12 (`heimdall flash --BOOT out/Mu-a71-boot12.img`, **NOT a hang-fix**); §5 boot11 row marked superseded/historical (img sha kept), new boot12 row `81fbd008…982e3e5` 1564672 B canonical repack; pointer G8-6 appended (below). Equivalence note added (Ambiguity 1) |
| R5 | blocks-user | G8-3: AP-absent parenthetical in DXE Heap / assert / reboot-loop rows | Inserted spec parenthetical verbatim in all 3 rows: `(exact AP tarball named in §3 below must be downloaded first — it is not present on this host yet; until it arrives the phone may not boot Android after a \`--BOOT\` flash, recovery/Download Mode remain reachable)` — DXE Heap + assert rows after `stock boot reflash`; reboot-loop row after exact-variant stock firmware clause (Ambiguity 4) |
| R6 | stale-harmless | G8-2(c)(d): add bisect + pristine §5 rows | §5 rows added: bisect `c4ff708b…c82` 1517568 B `Stage 1 first`; pristine `d6fb941a…be7` 1488896 B `Stage 1.5 only if FD2 class (A), discrimination only, **not a fix**` |
| R7 | stale-harmless | G8-4 tas: build-then-stage, not present yet | §4: `build on the Windows host, then stage at vendor/drivers/tas256X_win/ (not present on this host yet) holding exactly …` (live dir absent, re-verified this lane) |
| R8 | stale-harmless | G8-4 uke: append reconcile note | §4 uke bullet appended: `(this host currently has only vendor/drivers/uke_ufs/README-STAGING.txt, no uke INF staged; reconcile the subdir name with WINDOWS-HOST-GUIDE before staging)` (live: `Storage/` and `Storage/UKEUFS/` absent, `uke_ufs/` README-only) |
| R9 | stale-harmless | G8-5 touch: no staged/proven driver, vendor trio ignored | Step 3: `No staged/proven Windows touch driver … (vendor holds an un-staged, allowlist-ignored fingertips556a trio; the touch patch is comment-only, documenting the absence of a staged/proven driver)` |
| R10 | stale-harmless | Intro framing predates boot10 device-flash evidence | Intro parenthetical added: `(boot10 was later device-flashed and hangs at the DxeCore Length ASSERT — see the 2026-12 update §5; that is still not a Windows boot)` — claim direction (`No Windows boot has been proven`) unchanged (Ambiguity 5) |
| R11–R18 | ok (8) | No-change list | No edits. Spot-preservation asserted in `test-guide8.py` (ISO export, ESP nowhere, WinPE sha, boot10 sha, release verify, PIT capture, `--drivers-dir`, SM-A715F only) and covered by old harnesses rc0 below |

Counts: blocks-user fixed 5/5 (R1–R5) · stale-harmless fixed 5/5
(R6–R10) · ok untouched 8/8 (R11–R18).

G8-6 pointer: `Full flash+photo bisect order: BISECT-PROTOCOL.md`
→ same line + `(Stages 0-3 incl. 1.5 pristine control; boot12
supersedes boot11 pending protocol update — see §1 equivalence note)`.

## Ambiguity choices (spec text with two readings)

1. **R4 boot11 vs boot12 (Stage 2).** GUIDE7 G8-1/G8-2 say boot12;
   `BISECT-PROTOCOL.md` Stage 2 verbatim still names boot11
   (`flash boot11 **only if FD2 passes DxeCore**`, artifacts table
   boot11). Chosen reading, consistent with `BOOT12PACK-AUDIT.md`
   (`boot11-class image only if FD2 passes DxeCore`; `functionally
   the same`, delta = embedded FD only) and `PRISTINEBUILD-AUDIT.md`
   (pack method/gates): TEST-GUIDE Stage 2 flash cmd = boot12, plus
   an explicit equivalence note quoting the BISECT boot11 gate
   verbatim. `BISECT-PROTOCOL.md` itself NOT edited (lane scope:
   only TEST-GUIDE.md); pointer flags `pending protocol update`.
2. **Old harnesses assert raw boot10/boot11 flash cmds.**
   `test-guide2.py` / `test-guide3.py` assert
   `heimdall flash --BOOT out/Mu-a71-boot10.img` and `…boot11.img`;
   GUIDE7 suggested updating guide2, but this lane's orders make
   old harnesses NOT editable and require rc0, wording-adjustable.
   Resolution within spec intent: both cmds appear only inside the
   explicit prohibition `Do not run … to reproduce the frozen
   screen for the photo` — token present, instruction negated, no
   instructive flash block for either. No assert left FAILing; no
   STOP needed. (Semantic guard is in `test-guide8.py`: old
   rationale phrases absent, do-not-run sentence present.)
3. **G8-6 / R3 branch choices.** Pointer: appended parenthetical
   after the unchanged prefix token (preserves guide3/guide4
   substring assert). R3: took spec's `marked prior-FD` branch
   (full old sha kept, labeled not-live/superseded) over removal.
4. **R5 reboot-loop row** has no `stock boot reflash` phrase (it
   says `exact-variant stock firmware` + Odin). Inserted the G8-3
   parenthetical after that clause instead — same row, same text,
   meaning unchanged.
5. **R10** has no exact old→new text in GUIDE7 §4. Applied only
   the factual clause from the R10 current-truth cell (boot10
   device-flashed, DxeCore Length ASSERT hang), no new claim.

## Harnesses

`scripts/test-guide8.py` (stdlib only, 49 checks): per-row present
tokens R1–R10 + G8-6, R5 AP-parenthetical count = 3, R11–R18 spot
preservation, 5 absent old-instruction phrases, live sha256 equals
new sha above. R1 tokens verbatim from BISECT-PROTOCOL: `do not
reflash boot10/boot11 just to recreate Stage 0`, `flash boot11
**only if FD2 passes DxeCore**`, `stock AP is absent` / `not
present locally yet` / `may not boot Android after a bisect flash`.

| Harness | Result | Log |
|---|---|---|
| `test-guide8.py` | rc0, PASS 49/49 | `logs/phase-guide8-harness.log` |
| `test-guide8.py --seed` (strip R1 token, tmp copy) | rc1, fails=1 (`R1 do-not-reflash verbatim` only), expectedFAIL=YES | `logs/phase-guide8-seed.log` |
| `test-guide2.py` (not edited) | rc0, 32/32 | `logs/phase-guide8-guide2.log` |
| `test-guide3.py` (not edited) | rc0, 37/37 | `logs/phase-guide8-guide3.log` |
| `test-guide4.py` (not edited) | rc0, 21/21 | `logs/phase-guide8-guide4.log` |
| `test-isospec.py` | rc0, 27/27 | `logs/phase-guide8-isospec.log` |

No old-harness FAIL to report; Ambiguity 2 wording kept all rc0.

Logs: `logs/phase-guide8-{start-sha,new-sha,diff,guide2,guide3,guide4,isospec,harness,seed,harness-postcleanup,seed-postcleanup,harness-final,cleanup}.log`.

## Cleanup

`tmp/phase-guide8/` (orig copy + seed copy) removed at lane end,
verified absent in `logs/phase-guide8-cleanup.log`; harness re-run
post-cleanup must PASS (`logs/phase-guide8-harness-postcleanup.log`,
final run `logs/phase-guide8-harness-final.log` after seed-postclean
cleanup). Deliverables only: `TEST-GUIDE.md` (edited, new sha
above), `GUIDE8-AUDIT.md`, `scripts/test-guide8.py`,
`logs/phase-guide8-*.log`.
