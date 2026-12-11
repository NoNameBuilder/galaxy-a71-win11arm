# ASSERTSCANFIX audit — test-assertscan FD11 sha + Gcd label (lane ASSERTSCANFIX)

Host-only harness edit, no device ops, no git ops.
Only project file edited: `scripts/test-assertscan.py`.
Scratch only `tmp/phase-assertscanfix/` (seed copy, deleted at end,
verified absent; `tmp/phase-assertscan/` also absent, never created).

## 1. Repro (pre-fix)

`python3 scripts/test-assertscan.py` → **72 PASS / 1 FAIL, rc1**
(`logs/phase-assertscanfix-repro-pre.log`), as swept in
`BISECTFIX-AUDIT.md` §4 (`test-assertscan.py:78` label only, FD11 sha
FAIL unrelated):

```
FAIL  FD11 sha256 == recorded  b6444567515dec19
RESULT: FAIL (1 failed: FD11 sha256 == recorded)
```

| Assert | Expected (harness, pre-fix) | Actual (live) |
|---|---|---|
| `FD11 sha256 == recorded` | `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` |
| `Gcd.c:2791 (FD10 tree)` token label | binary literal `Length >= MinimalMemorySizeNeeded` ×1 | PASS — label only, asserted literal unchanged, count=1 both FDs |

All other 72 checks PASS pre-fix, including every FD11 census count.

## 2. Ground truth

`logs/phase-assertscanfix-ground-truth.log`:

| Artifact | sha256 (live) | Size |
|---|---|---|
| `out/SILICIUM_UEFI-windows10.fd` (FD10) | `11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd` — unchanged, matches harness `FD10_SHA` | 3145728 B |
| `out/SILICIUM_UEFI-windows11.fd` (FD11) | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` — matches `FD11BUILD2-AUDIT.md` new sha and `BOOT12PACK-AUDIT.md` embedded-FD sha (`81fbd008…` boot12 img contains this FD byte-equal) | 3145728 B |

Old FD11 sha `5989059b…50da1` is the pre-FD11BUILD2 build
(`FD11IASL-AUDIT.md` era, carried in harness line 66).

`acpi/ASSERTSCAN-AUDIT.md` sha mentions: **no FD11 sha text at all** —
only FD10 truncated (`11e99730...dd`, line 43) and DxeCore truncated
(`12426a8d...`, line 70). So the audit itself carries no stale FD11
sha to sync; its FD11 census tables (§2/§4) were measured on the
old build but re-verify unchanged on the live build (§4 below). Audit
not edited in this lane, per scope.

Gcd numbering: ASSERTSCAN-AUDIT lines 26/39/179–180/188 give binary
immediate **2518** (`0x9d6`, FD10+FD11 verified) and note prior
`2791` = FD10-tree source numbering only. Same correction as
BISECTFIX in `test-bisectproto.py` (GAP529 §5).

## 3. Fix (`scripts/test-assertscan.py` only)

1. Line 66: `FD11_SHA` `5989059b…50da1` → live
   `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`.
2. Line 78 (`TOP` Gcd entry): label `Gcd.c:2791 (FD10 tree)` →
   `Gcd.c:2518 (binary immediate; 2791 = FD10-tree source numbering)`.
   Asserted binary literal, offsets, and counts untouched.
3. Seed confinement (lines 378–382): `apply_seed` allowlist extended
   with `tmp/phase-assertscanfix/` alongside existing
   `tmp/phase-assertscan/` (default `--seed-fd` path unchanged), so
   this lane's seed run stays inside its own scratch dir.

No census constant changed (see §4).

## 4. Census counts on live FD11 — unchanged

Pre-fix repro already PASSes every count on the live `b6444567…`
build; consistent with FD11BUILD2 (8-byte inner PcdDxe diff,
97 modules identical, LZMA cascade only) — no REPRO8-inconsistent
drift, so no count adjustment made or needed:

| FD11 census assert | Expected | Live |
|---|---|---|
| Inner FFS count | 97 | 97 |
| RAW Length hits (SEC-only) | 12 | 12 |
| INNER ASCII / UTF-16 Length hits | 1420 / 0 | 1420 / 0 |
| DxeCore assert-like Length set vs FD10 | identical | identical (10 == 10) |
| Specific set (CheckSum16 ×2, PILDxe Sum32/64 ×1 ea, Acpi ×1, Hii ×1, UiApp ×1) | as ASSERTSCAN §2 | all match, same modules |
| Boilerplate `(DestinationLength …)` | ×44 | ×44 |
| FD11-only Length strings | 43, all in XhciDxe/XhciPciEmulation | 43, same modules |
| Inner FV `HeaderLength` | `0x48` | `0x48` |

FD10 census likewise unchanged (1377/0, 95 FFS, ×42 DestinationLength).

## 5. Runs

| Run | Result | Log |
|---|---|---|
| Pre-fix `python3 scripts/test-assertscan.py` | FAIL rc1, 72 PASS / 1 FAIL (FD11 sha) | `logs/phase-assertscanfix-repro-pre.log` |
| Post-fix harness | **PASS rc0, 73/73** | `logs/phase-assertscanfix-harness.log` |
| `--seed --seed-fd tmp/phase-assertscanfix/seed.fd` (existing seed mode: zeroes Gcd literal at blob 0x1dbc4 in tmp FD10 copy, recompresses 1107375→1101247 B) | FAIL rc1 as required, 4 fails: FD10 sha, INNER ASCII 1377 (got 1376), Gcd token ×1 (got 0), Gcd blob offset (ABSENT) | `logs/phase-assertscanfix-seed.log` |
| Post-cleanup harness rerun | **PASS rc0, 73/73** | `logs/phase-assertscanfix-harness-postclean.log` |

## 6. Cleanup / deliverables

`tmp/phase-assertscanfix/` (seed fd) removed, verified absent
(`logs/phase-assertscanfix-cleanup.log`); `tmp/phase-assertscan/`
absent before and after. Post-cleanup harness PASS rc0 above.
Deliverables: edited `scripts/test-assertscan.py`, this audit,
`logs/phase-assertscanfix-*.log`. No device ops, no git ops.
