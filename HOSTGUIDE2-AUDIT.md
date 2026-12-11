# HOSTGUIDE2 audit — WINDOWS-HOST-GUIDE.md F1–F12 applied

Lane HOSTGUIDE2. Host-only docs edit (only `WINDOWS-HOST-GUIDE.md`),
no device ops, no git ops. Scratch only `tmp/phase-hostguide2/`
(deleted at lane end). Fix spec: `HOSTGUIDE-AUDIT.md` section 4
(F1–F12). All 10 replacement sites asserted count=1 before write.

- Pre-edit guide sha256:
  `c1ad30d827d14045ee7d6c6d482044140a7de9b40a047aabae97eccb909817c1`
- Post-edit guide sha256:
  `24f3d5891e4fa61af9e9267aa03a1177a2144bd851dfa89bf434169da457262d`
- Live allowlist cross-check: `scripts/stage-drivers.py:630` verbatim
  `"tas256X_win/tas256X_win.inf"`, `"fingertips556a/FingerTipS556A.inf"`,
  `"uke_ufs/uke_ufs.inf"` — F2 spec tokens match live file exactly.

## F → edit mapping

| F | Guide location (post-edit) | Edit applied |
|---|---|---|
| F1 (R01) | §4 uke bullet | Canonical `vendor/drivers/uke_ufs/` + `README-STAGING.txt` placeholder; hand-manifest sentence deleted; `EXTRA-IGNORED uke_ufs/uke_ufs.inf` stated; verdict stays `NO-INF-INBOX-STORAGE` |
| F2 (R02–R04) | §4 head + sh comment | `cmd_stage` Moorea-only / `cmd_verify` allowlists 3 exact paths (EXTRA-IGNORED, before-or-after OK); sh comment now `# verify Moorea tree (allowlisted trios EXTRA-IGNORED)` |
| F3 (R05) | §1a | `lane-spec minimum: VS2022` deleted; do-NOT-assume-VS2022 + `Test-Path "$env:UKE_MSVC_DIR\Hostx64\arm64\cl.exe"` must be `True` |
| F4 (R06) | §1a | `UKE_WDK_ROOT` = *extracted* NuGet layout (`microsoft.windows.wdk.arm64/c` + `.x64/c`, build.py:20-21); `Windows Kits\10` MSI alone rejected; tas toolset contrast kept |
| F5 (R07) | §2a clone block | Full `git clone` + checkout pinned SHA; shallow alternative = fetch-by-SHA + `checkout FETCH_HEAD` (comments) |
| F6 (R08) | §2a + §2b blocks | `$repo = "<absolute path to your galaxy-a71-win11arm clone>"` defined; all 8 patch lines `<galaxy-a71-win11arm>\patches\…` → `$repo\patches\…` |
| F7 (R09) | §2b build block | Developer Prompt context + full-path `MSBuild.exe` form (`…\2022\<edition>\MSBuild\Current\Bin\MSBuild.exe`) |
| F8 (R10) | §3 sign block | `New-SelfSignedCertificate` + trust step + WDK `signtool.exe` path; sign `.sys` first, regenerate `.cat` (Inf2Cat), sign `.cat`; tas DriverSign-order caution; `signtool verify`; admin + Secure Boot off for `bcdedit` |
| F9 (R11) | §4 PowerShell block | `$out = "<dir holding tas256X_win.inf/.sys/.cat from the WDK build>"` defined before `Copy-Item` |
| F10 (R12) | §4, before sh block | Linux §4a / Windows §4b split: trios return to Linux host first, cwd = repo root per host |
| F11 (R22) | Preamble sources | Added `UKESTAGE`, `UKEINT`, `TASWIMINT`, `DSDTFIX`; note no UKEWINBUILD2 in-tree, uke strings are UKEWINBUILD §3 verbatim |
| F12 (R13) | §4 sh stage command | Explicit `--dsdt acpi/merged8/a71-merged8.dsl` |

Ok rows untouched (R13–R21, R23, R24): §1b tas spec, §2 stacks/outputs,
§3 production blocker, §5 tokens unchanged except where F1–F12 landed.

## Choices on ambiguity (spec vs live sources)

1. F1 historical note: exactly one `vendor/drivers/Storage/UKEUFS/`
   occurrence kept, on a line marked `is superseded`, so the old
   `test-hostguide.py` guide-token assert stays green within spec
   intent (task-3 adjustment). Canonical instruction is `uke_ufs/`.
2. F6: `$repo` defined in both §2a and §2b blocks (spec heading:
   "once per block"); each block copy-pastes standalone.
3. F7: Developer Prompt short form `msbuild tas256X_win.sln …` kept
   as a comment line scoped to the Developer Prompt, plus the
   full-path form — preserves `test-hostguide.py` token, no bare
   plain-PowerShell instruction remains.
4. F10 `§4a`/`§4b` labels kept verbatim from spec text (no §4
   subheadings exist); placement immediately before the sh block.
5. F3/F4 junction: line rewrap only (Test-Path sentence break).
6. F11 list follows spec exactly (`TASWIMINT` included, `TASWIMFIX`
   not listed by spec — not added).

## Superseded-token grep (post-edit, in evidence log)

- `Storage/UKEUFS`: 1 hit, superseded historical-note line only.
- `<galaxy-a71-win11arm>\patches`, `verify BEFORE adding tas`,
  `minimum: VS2022`, `/s My /n`, `test-cert-name`,
  `entry for the INF by hand`, `no uke handling`,
  `C++ Desktop development`: 0 hits each.

Worst row R01 resolved: YES — canonical staging is
`vendor/drivers/uke_ufs/` (`uke_ufs/uke_ufs.inf` allowlist-verbatim);
`Storage/` path survives only as a marked-superseded note.

## Harness results

Pre-edit baseline (`logs/phase-hostguide2-evidence.log`): all rc=0.

| Harness | Pre rc | Post rc |
|---|---|---|
| `scripts/test-hostguide.py` | 0 | 0 |
| `scripts/test-winhostspec.py` | 0 | 0 |
| `scripts/test-guide2.py` (Storage token targets TEST-GUIDE.md) | 0 | 0 |
| `scripts/test-guide8.py` (ditto) | 0 | 0 |
| `scripts/test-push13.py` | 0 | 0 |
| `scripts/test-readme2.py` | 0 | 0 |
| `scripts/test-ukestage.py` | 0 | 0 |
| `scripts/test-hostguide2.py` static | — | 0 |
| `scripts/test-hostguide2.py --seed` | — | 1 (expected FAIL) |

No old-harness assert became unfixable: the two edit-caused risks
(`Storage/UKEUFS`, `msbuild tas256X_win.sln` tokens in
`test-hostguide.py`) were absorbed by choices 1 and 3 above.
New harness seed: guide copy in `tmp/phase-hostguide2/` with
`vendor/drivers/uke_ufs/` stripped to `Storage/UKEUFS/` → 3 FAILs
(2 uke-path tokens + historical-note check), rc=1; copy removed
by harness. Static re-run after scratch cleanup: PASS (see
`logs/phase-hostguide2-harness-postcleanup.log`).

Logs: `logs/phase-hostguide2-{evidence,harness,seed,oldharness,harness-postcleanup}.log`.
