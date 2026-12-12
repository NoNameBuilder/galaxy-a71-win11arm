# WIFI17HASHBLOCK1 audit — qcsubsys7150.inf [WLAN_Hashmapping] full span (phase-wifi17hashblock1)

Lane WIFI17HASHBLOCK1. Python stdlib read only, `nice -n 10`, ≤30s/run.
No builds, no device, no network, no QEMU. INF read-only (sha spot-checked
live + harness, identical). Scratch only `tmp/phase-wifi17hashblock1/`
(seed copy, removed, verified absent). Evidence read first:
`WIFI16HASHMAP1-AUDIT.md` (56 sections, family union 22 lines + comments
= 25 quoted, `:465` header / `:466` Remote
`\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`, gap: no `Local`
value-name in INF), `WIFI15INFPATH1-AUDIT.md` (440-490 read range,
`:465-:470` block verbatim).
Harness: `scripts/test-wifi17hashblock1.py`.
Logs: `logs/phase-wifi17hashblock1-*.log`.

Counting basis: decoded UTF-16LE lines, line numbers 1-based. Span =
header line through the line before the next section header.

## Verdict (answer first)

**WIFI17HASHBLOCK-FULL-NAMED** — INF live sha **MATCH** (§1).
`[WLAN_Hashmapping]` header at :465, next header `[Strings]` at :474:
span body **465-473 = 9 lines** (5 non-blank: 1 header + 1 HKR data +
3 comments; 4 blank) quoted verbatim in §1. Sole non-comment data line
:466 keys `WlanPathMapping / Remote` (§2). `Local` key token ×0 in span
and ×0 in whole INF (§2). Gaps: none for span/keys; no `Local`
counterpart to `Remote` in this INF (§2).

## 1. INF verify + full span verbatim (live, exact)

Staged path: `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`

| INF (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` |

MATCH (41340 B / `e1f7c403…c26ab`, identical to WIFI16 §1 / WIFI15 §1).
UTF-16LE BOM `fffe`, 509 lines, 56 sections. Header :465, next header
:474 `[Strings]` (terminator, outside span body). Span 465-473 every
line verbatim (audit `NNN:` prefix only; blank = empty after prefix;
comments marked `;`):

```
465: [WLAN_Hashmapping]
466: HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn
467:
468: ;***************************************************************************************************************************
469: ;    DONOT DELETE THE EMPTY PLACEHOLDERS BELOW. THEY WILL BE AUTOPOPULATED DURING BUILD TIME
470: ;***************************************************************************************************************************
471:
472:
473:
474: [Strings]
```

Counts (actuals, §1 block 465-473): total 9 lines; non-blank 5
(:465, :466, :468, :469, :470); blank 4 (:467, :471, :472, :473);
comment 3 (:468, :469, :470, each starts `;`); section header 1 (:465);
data (HKR) 1 (:466). Star comment lines :468/:470 are `;` + 123 `*`
(124 chars). Including terminator :474 = 10 quoted lines in block.

## 2. Key table — per non-comment line, split key=value (live)

Split rule: HKR lines split on commas (`HKR, <subkey>, <value-name>,
<type>, <data>` → Key = `<subkey> / <value-name>`, Value = `<type>,
<data>` tail verbatim); header → no assignment; blanks → no key.
Non-comment span lines: :465 (header), :466 (data); blanks :467/:471/
:472/:473 have no key and are not rows below.

| Line | Kind | Key (verbatim component) | Value (verbatim component) |
|---:|---|---|---|
| 465 | section header | — (header name `[WLAN_Hashmapping]`) | `[WLAN_Hashmapping]` |
| 466 | HKR data | `WlanPathMapping / Remote` | `%REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` |

:466 comma-split exact (stripped components):
`["HKR", "WlanPathMapping", "Remote", "%REG_SZ%", "\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn"]`
(i.e. `HKR` ×1, `WlanPathMapping` ×1, `Remote` ×1, `%REG_SZ%` ×1,
path data ×1).

Key names list exact (span, non-comment non-blank, comma-split tokens):
`[WLAN_Hashmapping]`, `HKR`, `WlanPathMapping`, `Remote`, `%REG_SZ%`,
`\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` — each ×1.

Key-token presence (token = comma-split stripped component; whole-INF
also `=`-split, stripped, quotes stripped):

| Key token | Span 465-473 | Whole INF |
|---|---:|---:|
| `Local` | ×0 | ×0 |
| `Remote` | ×1 (:466) | ×1 (:466) |
| `WlanPathMapping` | ×1 (:466) | ×1 (:466) |
| `HKR` | ×1 (:466) | — (not counted whole-INF) |

`Local` ×0 confirm: no key token equals `Local` in span or INF.
CI substring `local` whole-INF hits are only comments :475
`; non localizable` / :485 `; localizable` — neither is a key token
(§3 quotes :475 as context).

## 3. Adjacent sections (context only, verbatim)

Before span — prev section `[SUBSYS_wdfsect]` :462; header + its
following lines (only 2 follow before :465, so 3 lines total):

```
462: [SUBSYS_wdfsect]
463: KmdfLibraryVersion = 1.25
464:
```

After span — next section `[Strings]` :474; header + first 3 lines:

```
474: [Strings]
475: ; non localizable
476: REG_SZ                 = 0x00000000
477: REG_DWORD              = 0x00010001
```

## 4. Harness

`scripts/test-wifi17hashblock1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live INF size/sha/BOM/509-line pin (MATCH, 41340 B /
`e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab`);
sections ×56 with :462/:465/:474 neighbours; span 465-473 exact
verbatim per line (9 lines, blanks empty, comments :468-:470) +
counts (9 total / 5 non-blank / 4 blank / 3 comment / 1 header /
1 data); :466 comma-split exact + key-token counts (`Local` ×0 span
and whole-INF, `Remote` ×1, `WlanPathMapping` ×1); adjacent
:462-:464 and :474-:477 exact; this audit's tokens (verdict
**WIFI17HASHBLOCK-FULL-NAMED**, sha, :466 Remote line, span, `Local` ×0).
`--seed` copies this audit into `tmp/phase-wifi17hashblock1/`, flips
`wlanmdsp.mbn` → `wlanmdsp.zzz` in the copy → token check must FAIL
rc1 (expected). Scratch removed on exit in all modes; normal mode
asserts scratch absent. Logs: `logs/phase-wifi17hashblock1-census.log`
(pre-parse sha + span/keys/adjacent, read-only),
`logs/phase-wifi17hashblock1-harness.log` (PASS rc0),
`logs/phase-wifi17hashblock1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi17hashblock1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
