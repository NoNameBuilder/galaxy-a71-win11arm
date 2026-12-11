# TOUCHVENDOR audit — FingerTipS556A trio staged into `vendor/drivers/fingertips556a/`

Lane TOUCHVENDOR. Host-only copy from shallow clone, no device ops,
no git ops on project. Scratch only `tmp/phase-touchvendor/`,
deleted at lane end (verified empty). Deliverables: staged trio,
this file, `scripts/test-touchvendor.py`,
`logs/phase-touchvendor-*.log`.

Verdicts:

- **Trio staged verbatim** into `vendor/drivers/fingertips556a/`
  (pre-existing target absent; no overwrite). Byte-compare
  clone vs staged: all 3 `cmp OK`, sha256 equal.
- **`stage-drivers --verify` PASS rc=0 at run time** (snapshot,
  2026-12-11T19:45:16Z): `EXTRA-IGNORED
  fingertips556a/FingerTipS556A.inf`, `VERIFY PASS: 109 INFs`.
  Touchfix already integrated by sibling lane in live
  `scripts/stage-drivers.py` sha256
  `5471eb7cf50a22e2b7602ff591884784ae68deaa72bdb9d2c642f2285250e796`
  (:595 exact-path allowlist) — not the rc=1 EXTRA state
  TOUCHSTAGE recorded pre-integration. Recorded honestly;
  no scripts edited by this lane.

## 1. Source

- Repo: `https://github.com/Project-Aloha/windows_oem_samsung_a52sxq`
  (per `acpi/TOUCHSTAGE-AUDIT.md` §1 / `acpi/TOUCHHUNT-AUDIT.md` §2).
- Commit: `da4c28f26ea886c66691537d0c432cd2377d2309`
  (shallow clone, `git checkout` detached HEAD verified;
  `logs/phase-touchvendor-clone.log`).
- Source dir: `Drivers/Touch/` (exactly 3 files).

## 2. Trio inventory (clone, verified; `logs/phase-touchvendor-inventory.log`)

| File (exact case) | Size | sha256 |
|---|---|---|
| `FingerTipS556A.inf` | 4968 | `9a13578d526205a1ea85c194dbd7b8af11926780264ffdf2a0e4e68626d536d9` |
| `FingerTipS556A.sys` | 36400 | `6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7` |
| `fingertips556a.cat` | 11887 | `2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052` |

- `.sys` PE (stdlib `struct`): `MZ`, `PE\0\0` @e_lfanew 248,
  `Machine=0xAA64` (ARM64), PE32+ magic `0x20B`, 8 sections.
- `.cat`: present, PKCS#7 head `30 82 2e 6b 06 09 2a 86`
  (signing catalog; INF `CatalogFile = FingerTipS556A.cat` :22,
  on-disk lowercase name kept verbatim).
- INF (UTF-16LE+BOM, decoded): HardwareID line verbatim
  `%DeviceDesc% = FingerTipS556A, ACPI\STFT556A` (:40);
  `Class = HIDClass` (:18, `ACPI\STFT556A` binds merged8 TSC1
  `_HID "STFT556A"`), `ServiceBinary = %13%\FingerTipS556A.sys`
  (:72), `KmdfLibraryVersion = 1.15` (:78),
  `DriverVer = 06/03/2025,13.26.59.980` (:21).
  All values match `acpi/TOUCHSTAGE-AUDIT.md` §1 exactly.

## 3. Copy proof (`logs/phase-touchvendor-copy.log`)

Pre-existing check: `vendor/drivers/fingertips556a/` absent
(clone log, 2026-12-11T19:40:52Z) — no STOP, no overwrite.

Commands: `mkdir -p vendor/drivers/fingertips556a`,
`cp -a` of the 3 files from
`tmp/phase-touchvendor/a52sxq/Drivers/Touch/`.

Staged sha256 == clone sha256 for all 3 (table §2);
`cmp` clone vs staged: `cmp OK` ×3. Staged dir holds exactly
`FingerTipS556A.inf`, `FingerTipS556A.sys`, `fingertips556a.cat`.

## 4. `--verify` status snapshot (`logs/phase-touchvendor-verify.log`)

```
$ python3 scripts/stage-drivers.py --verify --out vendor/drivers \
    --manifest out/driver-manifest.json
  EXTRA-IGNORED fingertips556a/FingerTipS556A.inf (allowlisted tas256X_win)
VERIFY PASS: 109 INFs match .../out/driver-manifest.json hashes
verify rc=0
```

Live `scripts/stage-drivers.py` sha256
`5471eb7cf50a22e2b7602ff591884784ae68deaa72bdb9d2c642f2285250e796`
already carries :595
`rel in ("tas256X_win/tas256X_win.inf", "fingertips556a/FingerTipS556A.inf")`
(touchfix integrated by sibling lane concurrently). This lane
edited no scripts. Snapshot only — re-run `--verify` after any
further stage-drivers change.

## 5. Harness

`python3 scripts/test-touchvendor.py` (stdlib only): asserts
staged dir holds exactly the trio (exact case), per-file
size+sha256 vs §2, `.sys` PE `Machine=0xAA64` via `struct`,
`.cat` presence + PKCS#7 head, INF decoded tokens incl.
verbatim `ACPI\STFT556A` HardwareID line, and this audit's
commit/sha tokens. `--seed`: byte-flips a tmp copy of staged
`.sys` (`tmp/phase-touchvendor/seed-FingerTipS556A.sys`,
offset 128 XOR 0xFF) → sha assert FAIL, exit 1
(`logs/phase-touchvendor-seed.log`); normal mode also carries
an in-memory flip detector. Mandatory PASS post-cleanup
(`logs/phase-touchvendor-harness-postcleanup.log`): harness
reads only the staged vendor tree, never the clone.

Recreate scratch (deleted at lane end):

```sh
mkdir -p tmp/phase-touchvendor
git clone --depth 1 https://github.com/Project-Aloha/windows_oem_samsung_a52sxq tmp/phase-touchvendor/a52sxq
git -C tmp/phase-touchvendor/a52sxq checkout da4c28f26ea886c66691537d0c432cd2377d2309
cp -a tmp/phase-touchvendor/a52sxq/Drivers/Touch/FingerTipS556A.inf \
      tmp/phase-touchvendor/a52sxq/Drivers/Touch/FingerTipS556A.sys \
      tmp/phase-touchvendor/a52sxq/Drivers/Touch/fingertips556a.cat \
      vendor/drivers/fingertips556a/
```

## Evidence index

- Clone/HEAD + pre-existing-target check: `logs/phase-touchvendor-clone.log`.
- Trio sizes/sha256/PE/INF verbatim: `logs/phase-touchvendor-inventory.log`.
- Copy + byte-compare proof: `logs/phase-touchvendor-copy.log` (cmp OK ×3).
- `--verify` snapshot: `logs/phase-touchvendor-verify.log` (rc=0, EXTRA-IGNORED).
- Harness: `logs/phase-touchvendor-{harness,seed,harness-postcleanup}.log`.
- Cleanup: `logs/phase-touchvendor-cleanup.log` (scratch absent, verified).
