# FUZZ30-AUDIT — GPT-mutation fuzz of scripts/deploy-winpe-pe.py (pre-fix)

Caps: PYTHON-ONLY stdlib, `nice -n 10`, per-case timeout 2 s, fuzz wall
15–17 s (≤45 s), no emulation/QEMU, no builds. Scratch only
`tmp/phase-fuzzfix30/` (removed at lane end, verified absent). No real
`out/` writes; `out/a71-winpe.img` read-only hash spot only, unchanged
`b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`
before and after. `--execute` only on scratch copies.

Start shas: deploy-winpe-pe.py
`20ffb34f866193a5c65a29bc0cd4bc8be4da23983902ecb1fbbe714169f244e9`;
make-gpt.py `8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff`
(FUZZFIX21-hardened). Seed 20261242, deterministic.

## Contract quoted (start code)

- `SECTOR = 512` (line 28), hardcoded — a 4096 B-sector-layout image
  is refused rc1 clean (reads offset 512, bad signature); see cases.
- Shrink: `SHRINK_SECTORS = 1638332`; stated minimum rule (lines
  32–35): userdata must keep ≥2048 sectors after shrink, i.e.
  `old >= 1638332 + 2048 = 1640380` sectors, else refuse.
- Dry-run default: docstring/`--execute` help "patch primary+backup
  GPT (writes IMAGE.bak-gpt first)"; `--dry-run` "print plan, write
  nothing (default)". There is no extra execute gate flag:
  `--dry-run`+`--execute` together refuse rc1, pre-existing
  `IMAGE.bak-gpt` refuses rc1, `--whole*` tokens refuse rc1 before
  argparse. All clean paths return rc 0/1; argparse parse errors
  exit rc2 (grouped separately in the oracle).
- `pe` guard: `` `pe` partition already exists; refusing
  (idempotency guard) `` (case-insensitive exact name).

## Bases

- Seam-geometry synthetic (SEAMFIX1): total 2699264 sectors, ESP
  [34,1048609], Windows [1048610,1058849], userdata
  [1058850,2699229] = 1640380 sectors exactly; deploy creates
  pe [1060898,2699229]. Sparse files: apparent size large, allocated
  blocks only GPT areas + sentinels (≪64 MiB written).
- Actual `scripts/make-gpt.py` outputs: 8 MiB esp-mib 1 (ESP
  [34,2081] 2048 sectors, Windows fallback too small → refuse);
  1400 MiB esp-mib 512 and esp-mib 1 (Windows fallback ≥1640380 →
  accept). Hand ESP 1-sector [34,34] variant accept.
- Fingerprint per case: file size + primary/backup header and
  claimed entry areas + sentinel partition sectors (deploy writes
  GPT areas only by contract); small writer images additionally
  parse-valid by independent reader. Execute-accept cases:
  independent reparse (header CRC over hsize, entries CRC,
  prim==bak bytes), pe range/type exact, userdata shrunk exactly,
  all other entry slots byte-identical, sentinels unchanged.

Oracle: ≤2 s; rc ∈ {0,1} (argparse rc2 group); no Traceback; no
writes outside scratch image (+contract `IMAGE.bak-gpt` on accepted
execute); refuse cases fingerprint unchanged; accept cases
reparse-valid under an independent strict GPT parser (usable-range
coherence, entry-area placement, no overlaps, entry size ≥128,
backup header mirrors primary).

## Cases executed (pre-fix run)

`logs/phase-fuzzfix30-run-pre.log`: **188 cases, 32 violations,
0 design warnings, wall 17.0 s**, verdict FOUND-32.
Counts by kind: A-hdr 26, A-usable 8, A-range 10, A-overlap 4,
A-name 6, A-pe 3, A-target 4, A-boundary 6, A-geom 22, A-trunc 4,
A-sector 1, A-pmbr 1, A-writer 5, B-exec 23, C-cli 29,
R-randflip 36 (RNG seed 20261242, single-byte flips, no CRC fix).

Controls that already passed pre-fix (156 ok): header/entries CRC
corruption (stored and data, prim+bak), signatures, backup
missing/alt/my, entries-differ, inverted ranges, last>last_usable,
lone-surrogate UTF-16 names (python decoder rejects → clean FAIL),
pe/PE/Pe exists, duplicate/no userdata, no free slot, two-Windows,
boundary need−1/shrink-only/1 refuse and need/need+1 accept,
hsize 91/513, num 0/1/2/3/16384/16385 refuses, es 56/58/127/129
refuses, truncations, 4096-layout refuse, PMBR-zero accept,
CLI missing/dir/fifo/symlink-loop/zero/511, unknown/extra/missing
arg rc2, dry+exec rc1, --whole* rc1, --pe-image missing/dir/fifo
rc1, img==pe-image dry/exec harmless (pe-image never copied),
chmod 000 dry rc1, 0444 execute rc1, bak preexists rc1, `--` dash
name rc0, symlink-valid rc0, abbreviated `--exe` accepted by
argparse `allow_abbrev` default → execute rc0 reparse-valid on
scratch (recorded, not counted a violation under rc∈{0,1} oracle).

## Violations (32 case instances, 5 roots, minimized)

All on seam base total=2699264 unless stated; CRCs repaired after
field mutation unless stated, so only consumer coherence checks
could refuse.

1. **Backup header mirror fields unchecked (9).**
   bak first_usable=999 (prim 34), bak last_usable=2699229
   (prim 2699230), bak disk GUID int=999 (prim int 0xa71),
   bak hsize=128 (prim 92), bak rev=0x00020000 (prim 0x00010000),
   bak ent_lba=2 (prim entry area; expected >last_usable),
   prim first=34/bak first=35; execute variants bak-guid and
   bak-first. Pre: rc0 dry (execute patches image). Post: rc1.
2. **Usable-range / entry-area coherence unchecked (14).**
   last_usable=2699229=total−35 both headers (old line 119
   `!= total-34 and > total-34` let smaller values pass);
   first_usable=0, 999999, 35 (ESP first=34); ESP first=33/0/2
   (< first_usable 34); prim ent_lba=2699231 (backup area) and
   ent_lba=34 (first_usable sector); num=129 with bak ent_lba=
   2699230=last_usable (entries end sector 35 > first_usable 34).
   Execute prim-ent_lba=2699231 additionally timed out >2 s:
   execute read/wrote a 1.38 GB "primary GPT area" backup copy
   (0..ent_lba) — coherence refusal removes this path. Pre: rc0.
3. **Overlapping entries accepted (4).** Windows first=1048609
   (=ESP last), ESP last=1058850 (=userdata first, overlaps only
   the retained userdata head, not the future pe slice),
   duplicate ESP range entry in slot 3; execute variant of the
   first. Pre: rc0 (only pe-vs-other overlap was checked).
4. **Entry size <128 accepted (3).** es=72 and es=96 (56 B prefix
   + 16/40 B name field; userdata/pe names still fit so deploy
   succeeded). GPT entry is 56+72=128 B; smaller strides truncate
   the 36-unit name field. es=256/512 accept (valid).
5. **Header-size >92 execute corrupts header CRC (2).**
   hsize=128 and 512 (both headers, CRCs valid pre-execute):
   build_header preserved only 92 B and recomputed CRC over 92 B,
   so both headers failed independent CRC-over-hsize reparse
   after rc0 execute (`prim hdr crc`, `bak hdr crc`).

Fixes and rerun: FUZZFIX30-AUDIT.md.
