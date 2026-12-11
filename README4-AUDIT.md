# README4 audit — README.md status refresh v4 (lane README4)

Host-only docs edit, no device ops. Only existing project file edited:
`README.md` (surgical status refresh; headings/structure preserved).
New files: this audit, `scripts/test-readme4.py`,
`logs/phase-readme4-*.log`. Scratch only `tmp/phase-readme4/`
(deleted at end, see Cleanup). Git ops read-only only:
`git rev-parse HEAD` / `git status --porcelain` for snapshot facts;
no network, no push-state claim beyond `PUSH41-AUDIT.md`.
Full unified diff: `logs/phase-readme4-diff.log` (5 hunks;
README 344 -> 357 lines).
Pre-edit sha256
`60618b13ffbf7158ccbfece95c20475b5b41789a82f3fdc9ba021a019bd6be4c`
(= README3 post-edit sha); post-edit sha256
`fd4ae1ba8a4fd68fbbb1d0514b84835482306b95f98544024eb4d6c28782a98d`.

## Git snapshot facts (lane start, `logs/phase-readme4-snapshot.log`)

| Fact | Value |
|---|---|
| Snapshot time | `2026-12-11T23:26:54+02:00`, README line: `snapshot 23:26` |
| Local HEAD (`git rev-parse HEAD`) | `ca593b019faab9592979869b2de293ddab2fc382` |
| Last known pushed sha | same `ca593b0…` per `PUSH41-AUDIT.md` (push rc0, ls-remote == HEAD there); `PUSH42-AUDIT.md` absent at lane start — no newer snapshot claimed, no network check this lane |
| Dirty total (`git status --porcelain`) | 34 uncommitted lane files at lane start |
| Modified (7) | `acpi/ASSERTSCAN-AUDIT.md`, `scripts/fd-build-windows9.sh`, `scripts/stage-drivers.py`, `scripts/test-audint.py`, `scripts/test-boot11.py`, `scripts/test-fd11iasl.py`, `scripts/test-winpe-image.py` |
| Untracked (27) | audits (`FD11BUILD`, `PILPGMRECOVER`, `PRODREHEARSE`, `PUSH41`, `SCRIPTDIFF`, `SHAFIX1`, `SHAFIX2`, `acpi/AUDSTACK/BDSWIN/IMGATTR/PAGETBL/RTCSURYA/SURYACLONE`) + patches (`fd11-defaults`, `stage-drivers-audstack`) + tests (`test-audstack/bdswin/dsdtfix/fd11build/imgattr/pagetbl/pilpgmrecover/prodreh/push41/rtcsurya/scriptdiff/suryaclone`) |
| `DSDTFIX-AUDIT.md` | absent at lane start (snapshot-or-absent); live stage sha taken from `SHAFIX2-AUDIT.md` + re-sha'd here |
| Live re-checks | `scripts/stage-drivers.py` sha256 `7b45ef9c…54db39`; `out/Mu-a71-boot-pristine.img` 1488896 B sha256 `d6fb941a…23be7` (`logs/phase-readme4-snapshot.log`) |

## Stale claims list -> edit mapping

Pre-edit line numbers refer to the pre-edit README (344 lines).

| # | Stale / missing claim | Evidence | Edit |
|---|---|---|---|
| 1 | Device-status FD2 paragraph (pre L59-66) named FD2 bisect only; pristine control image absent entirely, no Stage 1.5 / A1/A2 gate in the next-step sentence | `PRISTINEBUILD-AUDIT.md` (`out/Mu-a71-boot-pristine.img` 1488896 B, `d6fb941a…`, control only, flash gated FD2 outcome-A); `BISECT-PROTOCOL.md` Stage 1.5 (GUIDE6 A1/A2) | Added pristine control sentence (size/full sha, **not a fix**, outcome-A-only gate, Stage 1.5 A1/A2) + next-step clause "pristine Stage 1.5 only on outcome-A"; FD2-first + phone-pending-download-mode + photo-needed tokens kept |
| 2 | `stage-drivers.py` pinned as live `db6c118e…645831` (pre L91-93, L153-155, closing L334-335 shorthand `live db6c118e…`) | `SHAFIX2-AUDIT.md`: live sha `7b45ef9c…` since DSDTFIX merged8 landing (uncommitted); `PUSH41-AUDIT.md`: `db6c118e…` is the committed HEAD blob (pre-DSDTFIX worktree edits excluded) | Live sha now `7b45ef9c…54db39` with `(uncommitted)` on the same line (Release bullet, Quickstart, closing prefix); `db6c118e…` retained only labelled `committed HEAD blob` (`VERIFY3-AUDIT.md` / `PUSH41-AUDIT.md`) — satisfies `test-readme3.py` tokens truthfully, no harness edit |
| 3 | Vendor counts `109 INFs, 10 patched` as current (pre L88, L151) | `HARNSWEEP-AUDIT.md` live evidence: pilextrecover live dict `patched_inf_count 13`, SEC 20; `SHAFIX2-AUDIT.md`: 110 INFs on disk / 109 staged, SEC 20 | `109 INFs staged (110 on disk), 13 patched` (Release + Quickstart); closing `109 INFs staged`. Token `109 INFs` preserved for `test-readme2/3.py` |
| 4 | No harness-health status anywhere | `HARNSWEEP-AUDIT.md`: snapshot 117 pass / 187 run (198 glob, drift noted, live count moved during sweep); SHAFIX1/SHAFIX2 fixes since are uncommitted, no re-sweep this lane | One line in Release bullet: `harness health (snapshot): 117/187 pass (HARNSWEEP-AUDIT.md, drift noted); fixes since (SHAFIX lanes, uncommitted) not re-swept — no new pass count claimed` |
| 5 | No git snapshot / push-state status; a reader could take pinned shas as pushed state | Snapshot facts above (HEAD == PUSH41 pushed `ca593b0…`; 34 dirty) | Added intro **Git snapshot** paragraph: `snapshot 23:26, 34 uncommitted lane files at lane start`, HEAD full sha, `last known pushed` per `PUSH41-AUDIT.md`, `(no network check here)` |
| 6 | Closing next-step (pre L337-339) said FD2-first/photo with no pristine gate; closing live-sha shorthand stale (#2) | `BISECT-PROTOCOL.md` Stage 1.5 gate | Closing gains pristine control-only clause (`d6fb941a…`, outcome-A Stage 1.5 A1/A2), next step `pristine only on outcome-A`, live stage prefix `7b45ef9c…` `(uncommitted)` |

Preserved untouched: all headings/structure/order, Safety, Verdict,
Exact target, Boot model, Phase 2/3 dated history, Layout,
Host-side quick check body, Release-asset sha line, FD9/FD10/FD11/
boot12/FD2 shas and "Hang cause unknown" / GCD NEGATIVE /
Length-dead census wording, validator 74/0, `validate.py` sole FAIL
`iso-present`. No restructuring.

## Harness results

New `scripts/test-readme4.py` (stdlib only; tokens: pristine
prefix/full + artifact + 1488896 B + PRISTINEBUILD + control-only/
not-a-fix + outcome-A + Stage 1.5 + A1/A2, sweep 117/187 +
HARNSWEEP + drift noted, live stage prefix/full + `(uncommitted)` +
`committed HEAD blob` + HEAD-blob full sha, git snapshot 23:26 +
34 uncommitted + HEAD full + last-known-pushed + PUSH41,
13 patched + 110 on disk, regressions boot11/DXE Heap; plus
line rules: every `7b45ef9c` line carries `(uncommitted)`, every
`db6c118e` line carries `committed HEAD blob`):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme4.py` | **PASS rc0** | `logs/phase-readme4-harness.log` |
| `--seed` (pristine full sha stripped in `tmp/phase-readme4/seed/` copy, self-cleaned) | **FAIL rc1**, pristine-full-sha assert | `logs/phase-readme4-seed.log` |
| post-cleanup PASS / seed | **PASS rc0 / FAIL rc1** (same) | `logs/phase-readme4-harness-postclean.log`, `logs/phase-readme4-seed-postclean.log` |
| final PASS (after scratch parent removal) | **PASS rc0** | `logs/phase-readme4-harness-final.log` |

Existing harnesses (unmodified, report-only):

| Run | Result | Log |
|---|---|---|
| `test-readme-status.py` pre-edit | **PASS rc0** | `logs/phase-readme4-existing-status-pre.log` |
| `test-readme2.py` pre-edit | **PASS rc0** | `logs/phase-readme4-existing-readme2-pre.log` |
| `test-readme3.py` pre-edit | **PASS rc0** | `logs/phase-readme4-existing-readme3-pre.log` |
| `test-readme-status.py` post-edit | **PASS rc0** | `logs/phase-readme4-existing-status.log` |
| `test-readme2.py` post-edit | **PASS rc0** | `logs/phase-readme4-existing-readme2.log` |
| `test-readme3.py` post-edit | **PASS rc0** (`db6c118e…` kept as committed HEAD blob, `109 INFs` kept as staged) | `logs/phase-readme4-existing-readme3.log` |

No old harness broke; no wording compromise needed.

## Cleanup

- `tmp/phase-readme4/` (pre-edit README copy + seed subdir) deleted;
  verified absent (`logs/phase-readme4-cleanup.log`). Post-cleanup
  and final runs above re-verified after deletion.
- Logs: `logs/phase-readme4-{snapshot,existing-status-pre,existing-readme2-pre,existing-readme3-pre,diff,harness,seed,existing-status,existing-readme2,existing-readme3,harness-postclean,seed-postclean,cleanup,harness-final}.log`.
- Deliverables: `README.md` (edited), this audit,
  `scripts/test-readme4.py`, `logs/phase-readme4-*.log`. No device
  ops; git read-only snapshot only.
