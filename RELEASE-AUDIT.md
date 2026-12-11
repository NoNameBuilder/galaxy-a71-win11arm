# RELEASE-AUDIT — v0.2.0 tag gate criteria spec (RELEASESPEC)

Lane RELEASESPEC. Host-only docs/spec from repo records. No tag, no push,
no device ops in this lane. Scratch only `tmp/phase-releasespec/`
(deleted at end). Logs `logs/phase-releasespec-*.log`.
Harness `scripts/test-releasespec.py` (stdlib). This file is the v0.2.0
gate spec; v0.1.0 record preserved in git at tag `v0.1.0-alpha`
(`e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`, subject
`docs: release audit for v0.1.0-alpha`).

GATE-CRITERIA: 7

## 0. Snapshot inventory (snapshot-or-absent, stated each)

| Input | Snapshot state |
|---|---|
| `v0.1.0-alpha` tag | PRESENT — `e5b8ea1` (`git cat-file -t` = `commit`, i.e. lightweight ref at that commit; `git tag -l` subject = commit subject) |
| HEAD | `797086d3226352dc66c4d9ce2e0663a824d25669` — `work: Hob169 reconciled dead, memmap-revert variant packed (82 desc), host-guide audit, push46 record` |
| `BISECT-PROTOCOL.md` outcome classes | PRESENT — Stages 0/1/1.5/2/3, classes A/B/C, A1/A2, A1a/A1b, B1/B2, D/D-later/D-different |
| `acpi/HANGSYNTH3-AUDIT.md` tree leaves | PRESENT — `TREE-LEAVES: 14` (DT-01..DT-14 carried, registry 29 DEAD=27 LIVE=2) |
| `FLASHREADY2-AUDIT.md` / bisect asset | PRESENT — `out/Mu-a71-boot-bisect.img` 1517568 B sha256 `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` (live-verified this lane) |
| `MEMMAPFD-AUDIT.md` / memmaprev asset | PRESENT — `out/Mu-a71-boot-memmaprev.img` 1564672 B sha256 `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` (live-verified) |
| `SECLOGFD-AUDIT.md` / seclog asset | PRESENT — `out/Mu-a71-boot-seclog.img` 1542144 B sha256 `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` (live-verified; HANGSYNTH3 snapshot had it ABSENT, now landed) |
| pristine control asset | PRESENT — `out/Mu-a71-boot-pristine.img` 1488896 B sha256 `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` (live-verified) |
| `STOCKAP-AUDIT.md` | PRESENT — BL zip present (sha `a6d6fa4a…`), AP tarball absent locally |
| Stock AP file `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` | **ABSENT** at recorded path in this lane (ls rc2, `logs/phase-releasespec-inventory.log`) |
| FD12+ fixed FD / boot image | **ABSENT** at spec time — no FD12+ artifact exists yet; G2/G3 below are future gates, nothing is pre-claimed |
| `TEST-GUIDE.md` current §recovery/troubleshooting | PRESENT — exact AP name in §3/"Downloads still needed", reboot-loop row: Download Mode + exact-variant stock, AP not present yet, recovery/Download remain reachable |

## 1. Gate criteria checklist — v0.2.0 (all 7 required)

Every row needs its evidence artifact recorded in the repo before tagging.
A row without its artifact = gate FAIL, no tag. Spec only: none of
G1–G7 is claimed satisfied by this lane (photo/fix/FD12+ do not exist yet).

| ID | Criterion | Evidence artifact required |
|---|---|---|
| G1 | (a) Device photo text identified: full-screen photo transcribed, last line named verbatim, outcome class recorded per `BISECT-PROTOCOL.md` (A/B/C family, hex verbatim) | Photo file + full transcription report (all visible lines, last line first); class letter recorded |
| G2 | (b) Fix patch landed in canonical fd-build script: patch file under `patches/` plus its `apply_patch` step in canonical `scripts/fd-build-windows11.sh` (the script that builds the FD11-class stack). A `tmp/` scratch-copy edit (MEMMAPFD/SECLOGFD pattern) does **not** count | `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy |
| G3 | (c) FD12+ built, sha recorded: a post-FD11 FD built from the canonical script with G2 landed, packed boot image, both shas+sizes recorded | Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+ |
| G4 | (d) Device boot passes DxeCore on photo: photo shows `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` line (earliest full-GCD-pass proof per `BISECT-PROTOCOL.md` photo rule / `acpi/DXESEQ-AUDIT.md`). `MemoryProfileInit` alone is **not** a pass (outcome C priming window) | Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded |
| G5 | (e) `TEST-GUIDE.md` and `BISECT-PROTOCOL.md` updated: new FD12+ sha/size/order/gate wording in both; no stale "boot11 only" or absent-AP wording contradicting the new state | Edited docs in tree + their harnesses pass (tokens for new sha/order present) |
| G6 | (f) Harness sweep, no-new-fails delta: full `scripts/test-*.py` sweep re-run at gate time; fail set must be a subset of the baseline fail set (no new failing harness names vs baseline) | Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob (`HARNSWEEP-AUDIT.md`, drift noted) |
| G7 | (g) Stock recovery path documented (STOCKAP snapshot-or-absent): exact-variant AP filename, Download Mode + stock-restore path, and the absent-AP warning stated consistently in `TEST-GUIDE.md` §recovery/`BISECT-PROTOCOL.md` Safety, citing `STOCKAP-AUDIT.md` | Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead |

## 2. Tag procedure spec (SPEC ONLY — nothing created here)

Recommendation: **`v0.2.0-alpha`** (not `v0.2.0`).

Repo evidence: the only prior tag is `v0.1.0-alpha` at `e5b8ea1` — alpha
suffix at a point where (per its own audit) no Windows/device boot was
proven. v0.2.0 reaches only the G4 DxeCore-pass line, not a proven
Windows boot (see §4), so the alpha suffix carries over by the same
logic. A bare `v0.2.0` would claim a stability level no repo record
supports.

Tag mechanics precedent: `v0.1.0-alpha` is a lightweight ref
(`git cat-file -t v0.1.0-alpha` = `commit`) pointing at the
release-audit commit `e5b8ea1` (`docs: release audit for v0.1.0-alpha`),
not an annotated tag object. Spec: follow that precedent — lightweight
tag at the v0.2.0 release-audit commit. If an annotated tag is wanted
instead, that is a deliberate deviation from precedent and must be
stated as such at gate time; do not silently claim precedent for it.

Message template (current HEAD style, from `git log -1`):

```text
797086d work: Hob169 reconciled dead, memmap-revert variant packed (82 desc), host-guide audit, push46 record
```

Style = `work: <summary>, <summary>, <summary>, pushNN record`. Release
commit subject template for the v0.2.0 tag target:

```text
work: <fix summary>, FD12+ <sha-prefix>, photo <outcome-class> pass, pushNN record
```

Procedure spec (for the gate lane, NOT executed here; mirrors
`RELEASE-AUDIT.md` v0.1 §"How to cut the next release"):

1. Verify G1–G7 artifacts all recorded in tree; stop on any missing.
2. Regenerate `SHA256SUMS.txt` from the FD12+ assets; verify
   `(cd out && sha256sum -c ../SHA256SUMS.txt)`.
3. Commit source only (never `git add -f` ignored `tmp/`/`out/`/`logs/*.log`).
4. `git tag v0.2.0-alpha` at the release-audit commit (lightweight,
   precedent above).
5. Push branch + tag; create GitHub release from the §3 notes skeleton;
   upload FD12+ boot image + FD + `SHA256SUMS.txt` (read-only from `out/`).
6. Verify with the release harness (remote sizes/digests vs local);
   `--seed` must FAIL rc1.

This lane created no tag and pushed nothing: `git tag -l` still lists
only `v0.1.0-alpha` (inventory log).

## 3. Release notes skeleton (fill at gate time)

### Assets (snapshot at spec time; FD12+ row is the gate deliverable)

| Asset | Size (bytes) | SHA256 | State |
|---|---:|---|---|
| `Mu-a71-boot-bisect.img` (FD2 bisect) | 1517568 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | present, FLASH-READY (`FLASHREADY2-AUDIT.md`) |
| `Mu-a71-boot-pristine.img` (pristine control) | 1488896 | `d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7` | present, Stage 1.5 only on class A |
| `Mu-a71-boot-memmaprev.img` (82 desc) | 1564672 | `731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4` | present, outcome-B branch asset only |
| `Mu-a71-boot-seclog.img` (seclog A1-branch) | 1542144 | `75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3` | present, branch asset only, kills FB diagnostics |
| `Mu-a71-boot11.img` (FD11 historical) | 1564672 | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | present, superseded by boot12 |
| `Mu-a71-boot12.img` (FD11 canonical repack) | 1564672 | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` | present, NOT a hang-fix |
| `Mu-a71-boot10.img` (FD10) | 1533952 | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` | present, device hang record |
| `Mu-a71-boot.img` (v0.1.0-alpha asset) | 1519616 | `f2cd324ddc4b9f31d82a714c1dbb8d537ef8d952a1d4a81a4e3757bf076ef5aa` | present, FD8 host-verified |
| `SILICIUM_UEFI-windows11.fd` (FD11) | 3145728 | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` | present |
| `SILICIUM_UEFI-windows8.fd` (FD8, v0.1 asset) | 3145728 | `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` | present |
| FD12+ asset (boot img + FD) | TBD at gate | TBD at gate | **absent at spec time — filled from G3 evidence only** |

### Known-dead RTC/clock (1 line each, from audits)

- RTCUEFI (`acpi/RTCUEFI-AUDIT.md`): `RealTimeClock` dispatched but Null lib — `GetTime` dummy 2019-01+uptime, `SetTime`/`SetWakeupTime` `EFI_UNSUPPORTED`; Windows wall-clock UNKNOWN, alarm dead.
- RTCSURYA (`acpi/RTCSURYA-AUDIT.md`): NO known WoA RTC driver in records — sister DSDTs ship `ACPI000E` PRTC but no INF/`.sys` binds it (Moorea 0/110, A52sxq clone 0/23); time/alarm dead without a client.

### Harness health line

harness health (snapshot): 117/187 pass, 70 fail, 11 skip (198 glob, drift noted, `HARNSWEEP-AUDIT.md`); no re-sweep claimed by this spec — G6 sweep at gate time supersedes this line.

## 4. Explicit non-gates

- **Windows full boot is NOT required for the alpha tag.** Justification
  from the `v0.1.0-alpha` precedent words (`RELEASE-AUDIT.md` v0.1,
  §"What works / what is NOT proven", preserved at `e5b8ea1`): "NOT
  proven: no Windows/device boot on SM7150-A71 yet; Windows needs user
  ISO/WinPE ESP (`bootmgfw.efi`+BCD); UFS driver port incomplete;
  touch/charger drivers absent" — and that release was still tagged
  `v0.1.0-alpha` with host-verified-only assets (FD8 `Mu-a71-boot.img`
  "host-verified, **not device-tested**", `TEST-GUIDE.md`). The alpha
  suffix, not a Windows boot, carried the honesty. Same applies here:
  G4 stops at the DxeCore-pass line; everything past it is post-alpha.
- Also non-gates (must be documented as not-proven, not waited on):
  WinPE/full-Windows boot, UFS/touch/charger drivers, working RTC
  wall-clock/alarm (§3), stock AP file presence (G7 requires the
  documented path + snapshot state, not arrival of the file).
- Gates are exactly G1–G7. Adding a non-gate as a requirement at tag
  time contradicts the alpha precedent above.

## 5. Harness / seed / logs

- `scripts/test-releasespec.py` (stdlib only): criteria count token vs
  G1–G7 rows sequential, criterion tokens (MemoryBaseAddress in G4,
  `v0.1.0-alpha`/`e5b8ea1` precedent, `v0.2.0-alpha` recommendation,
  canonical `scripts/fd-build-windows11.sh`, FD12+, `117/187`, RTCUEFI/
  RTCSURYA verdict tokens, asset sha prefixes `c4ff708b`/`d6fb941a`/
  `731d8033`/`75bfa64c`, STOCKAP absent snapshot), live sha spot-check
  of the four named present assets.
- Seed `--seed`: copies this audit to `tmp/phase-releasespec/`, flips
  the criterion token (`MemoryBaseAddress` → mangled) in the tmp
  copy; seeded verify must FAIL rc1; production audit untouched.
- Cleanup: `tmp/phase-releasespec/` removed; harness re-run PASS
  post-cleanup. Logs: `logs/phase-releasespec-*.log`.
