# HANGSYNTH3-AUDIT — hang ruled-out registry v3 delta update (host-only docs)

Scope: synthesis from audits ONLY. No new source/binary traces, no device
ops, no Mu edits, no builds, no git. Scratch only
`tmp/phase-hangsynth3/` (deleted at end). Logs `logs/phase-hangsynth3-*.log`.
Base: `acpi/HANGSYNTH2-AUDIT.md` (29 rows, DEAD 27 LIVE 2, 4 residuals ranked,
14-leaf tree). This file is a delta vs v2, not a full registry reprint:
no v2 verdict flips; counts carried unchanged.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 8
LIVE-RESIDUALS-V3: 4
TREE-LEAVES: 14

## 0. Snapshot inventory (snapshot-or-absent, stated each)

| Input | Snapshot state |
|---|---|
| `acpi/HANGSYNTH2-AUDIT.md` | PRESENT — 29 rows DEAD 27 LIVE 2, 4 residuals ranked, 14-leaf tree |
| `acpi/SECASSERT-AUDIT.md` | PRESENT — 75 [Sec] sites, 67 AFTER heap, none reachable-failing; top modelled `Hob.c(169)` |
| `acpi/HANDLEDB-AUDIT.md` | PRESENT — `DxeMain.c(283)` NOT reachable: 24 B alloc, GCD priming not yet run |
| `acpi/RTCUEFI-AUDIT.md` | PRESENT — time/alarm only; no hang claims (see D3-05) |
| `FLASHREADY2-AUDIT.md` | PRESENT — bisect img FLASH-READY, embedded FD == live `windows2.fd` |
| `GUIDE8-AUDIT.md` | **ABSENT** at snapshot (checked this lane) — TEST-GUIDE fixes referenced only |
| `out/Mu-a71-boot-seclog.img` | **ABSENT** at snapshot (checked this lane) — SECLOGFD variant not landed |

## 1. Delta table vs v2

Old verdict → new verdict → audit evidence (one line each). `DEAD` unchanged
means evidence strengthened/corrected only; no row promotes to LIVE.

| Row | v2 row / item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D3-01 | RO2-13 SecMain silent post-heap deadloop | DEAD | DEAD | SECASSERT census replaces SECMAIN generic row: 75 [Sec] sites, 67 AFTER heap, none reachable-failing FD10 (SECASSERT §Verdict, §3) |
| D3-02 | RO2-11 HandleDB283 / EFIERR-283 residual | DEAD | DEAD | HANDLEDB closes EFIERR-283 residual claim: DxeMain 283 NOT reachable — 24 B alloc / 64 B charge / ≤1 page vs Length `>=0x966000`, need `<0x1000`; GCD priming not yet run at :283 (HANDLEDB §2, §4) |
| D3-03 | RO2-18 Hob pool / appendix Hob text | DEAD | DEAD | Binary text corrected: `Hob.c(169)` `Hob != ((void *) 0)` replaces source `Hob.c(170): Hob != NULL`; pool margins unchanged (SECASSERT §Verdict) |
| D3-04 | RO2-19 Cap128 / `MemoryInitPei.c(50)` text | DEAD | DEAD | `MemoryInitPei.c(50)` expr + file absent from FD10 SEC TE (constant-folded), cannot appear verbatim; 89<128 cap verdict unchanged (SECASSERT §Verdict, §3 cap row) |
| D3-05 | RTCUEFI audit (new since v2) | — | NO-OP | RTCUEFI no-op: no hang claims — verdicts cover GetTime dummy / Windows time UNKNOWN / alarm dead only, no DxeCore hang row added (RTCUEFI §Verdict, §5) |
| D3-06 | Tree entry / bisect image (FLASHREADY2) | — | ENABLED | FLASHREADY2 enables tree execution: `out/Mu-a71-boot-bisect.img` FLASH-READY sha `c4ff708b…c5c82` 1517568 B, embedded FD `0c30ac8a…c82f` byte-equal live `windows2.fd` (FLASHREADY2 §Verdict) |
| D3-07 | `GUIDE8-AUDIT.md` (new since v2) | — | ABSENT | Snapshot-or-absent ABSENT this lane; TEST-GUIDE fixes are tree references only, no leaf/verdict change |
| D3-08 | SECLOGFD variant / DT-01+DT-07 `FD2S-SECL` asset | SPEC-ONLY | PENDING | `out/Mu-a71-boot-seclog.img` ABSENT snapshot-or-absent: prebuild not landed, leaf asset NOT ready, spec-only as in v2 |

Notes: D3-01 answers the v3 question yes — SECASSERT binary census (75/67,
none reachable) replaces the v2 SECMAIN-cited generic silent-deadloop row;
verdict stays DEAD. D3-02 answers yes — HANDLEDB numeric sizing closes the
EFIERR-only residual wording on RO2-11; verdict stays DEAD, and the other
four `ASSERT_EFI_ERROR` sites (259/265/291/298) are untouched by this lane.
D3-03/D3-04 are photo-text corrections only; RO2-18/19 margins unchanged.
No other v2 row changed by SECASSERT/HANDLEDB/RTCUEFI/FLASHREADY2/GUIDE8.

## 2. Live residuals v3 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V3: 4 — order CONFIRMED same as v2 §2. SECASSERT/HANDLEDB
shrink modelled DEAD space further and promote no new LIVE candidate;
RTCUEFI is a no-op for hang; FLASHREADY2 proves host img integrity only,
not device readback.

1. **(i) Unmodelled photo text — RANK 1.** A screen text outside the
   appendix names a new owner; a verbatim DEAD line falsifies its kill
   premise and promotes (iii)/(iv). Still the only discriminator host
   audits cannot supply.
2. **(ii) EL3 CNTVCR freeze — RANK 2.** Unchanged: first-`'\n'` hard
   freeze form needs EL3 `CNTCR.EN=0`, host-unprovable; RTCUEFI's
   arch-timer dummy GetTime is a post-DXE runtime matter, not this poll,
   so no rank change.
3. **(iii) Live corruption — RANK 3.** Unchanged: heimdall still cannot
   read BOOT content; FLASHREADY2 `cmp` rc0 is packed-vs-live-FD on host,
   not flashed-vs-packed on device (`READBACK-SPEC` still UNPROVEN).
4. **(iv) Joint memmap interaction outside modelled margins — RANK 4.**
   Unchanged: HANDLEDB headroom (`>=0x965000` free after 1-page draw) sits
   inside modelled margins; live joint peak remains the only open form.

## 3. Photo-match quick-ref DELTA (additions to v2 Appendix A list)

Add these two exact texts (verbatim from audits) to the v2 appendix list;
v2 Appendix A–H otherwise carried unchanged. D3-03 correction applies:
v2 Appendix E source form `Hob.c(170): Hob != NULL` is superseded for
FD10 photo matching by the binary form below.

```
ASSERT [Sec] Hob.c(169): Hob != ((void *) 0)
ASSERT [DxeCore] DxeMain.c(283): !(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)
```

- `Hob.c(169)` (SECASSERT §4): top modelled [Sec] candidate, first
  post-heap assert executed, silent predecessor. Modelled only — seeing
  it falsifies the HOBPOOL margin model, not a sizing bug found host-side.
- `DxeMain.c(283)` (v2 Appendix D exact text; HANDLEDB §4 verdict):
  DxeMain 283 NOT reachable on FD10 (24 B alloc, Length headroom above).
  A photo of this line promotes residual (i)/(iii), per §2.

## 4. Decision tree v3 (unchanged; execution enabled, seclog asset pending)

TREE-LEAVES: 14 — tree unchanged from v2 §3 (DT-01..DT-14 carried, no leaf
added/removed/reworded). Two snapshot facts only:

- Entry executable: FLASHREADY2 FLASH-READY above gates the v2 entry
  (flash FD2 bisect img first, photograph, classify A/B/C). No leaf change.
- SECLOGFD variant pending: `out/Mu-a71-boot-seclog.img` ABSENT
  snapshot-or-absent, so `FD2S-SECL` leaves DT-01/DT-07 remain spec-only;
  leaf asset NOT ready. No prebuild landed this lane (no builds here).
- `GUIDE8-AUDIT.md` ABSENT: TEST-GUIDE fixes enter only as v2 tree
  references; nothing in the tree cites a GUIDE8 verdict.

## 5. Harness / seed / logs

- `scripts/test-hangsynth3.py` (stdlib only): delta-row count vs
  `DELTA-ROWS` token + sequential D3 numbering, old/new verdict pairs per
  row, delta tokens (`Hob.c(169)`, `DxeMain 283 NOT reachable`, 75/67
  SECASSERT counts, 24 B HANDLEDB alloc, `FLASH-READY`, RTCUEFI no-op),
  residual count + rank order, tree token + seclog/GUIDE8 ABSENT tokens,
  both exact appendix lines from §3.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth3/`, flips first
  verdict token `| DEAD |` → `| LIVE |`, seeded verify must FAIL rc1
  (verdict-pair mismatch); production audit untouched.
- Cleanup: `tmp/phase-hangsynth3/` removed; harness re-run PASS post-cleanup.
  Logs: `logs/phase-hangsynth3-*.log`.
