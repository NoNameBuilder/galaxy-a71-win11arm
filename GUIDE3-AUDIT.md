# GUIDE3-AUDIT — TEST-GUIDE.md WinPE deploy corrections (lane GUIDE3)

Host-only docs edit. No device ops, no git ops. Only project file
edited: `TEST-GUIDE.md` (plus this audit, the harness, and logs).
Scratch only `tmp/phase-guide3/`, deleted at lane end (verified
absent, `logs/phase-guide3-cleanup.log`).

Sources read: `WINPEDEPLOY-AUDIT.md` (layout ESP 800 MiB exact /
`pe` 838825984 B, 8 mismatches, contents-push verdict, whole-image
`dd` prohibited, ESP dest UNKNOWN), `WINPEBUILD-AUDIT.md` (artifact
1677721600 B, sha256 `b4147c3c…302ff99e7`, re-verified live this
lane: `sha256sum out/a71-winpe.img` matches, size 1677721600),
`BISECT-PROTOCOL.md` (pointer line), `TEST-GUIDE.md` pre-edit
(Step 2 + GUIDE2 section), `GUIDE2-AUDIT.md`.

## Diff summary

- `TEST-GUIDE.md`: 409 → 508 lines (+99 net; unified diff vs a
  `tmp/phase-guide3/` orig copy: 122 added / 23 removed content
  lines). **9 surgical edits** (below). GUIDE2 section preserved
  except the corrected WinPE rows/steps it supersedes (edits
  6–8) — superseded lines marked here and in-place with
  "Corrected (`WINPEDEPLOY-AUDIT.md`…)" notes.

## Edits (9)

1. Step 2 DANGER block: whole-image `dd` of `out/a71-winpe.img`
   to any device block **prohibited** (foreign PMBR+GPT+ESP at
   offset 0); only the exact `pe` slice may be `dd`ed; shrink =
   exact `pe` slot 838825984 B (≈800 MiB), not 4 GiB.
2. Step 2 step 2 (tree verify): zip tree has **no**
   `efi/microsoft/boot/bootmgfw.efi`; live builder synthesises it
   inside the image; direct contents-push needs the manual copy
   (replaces "verify the tree contains …bootmgfw.efi").
3. Step 2 step 3 (build + artifact): pinned proven params
   `--size-mib 1600 --esp-mib 800` (no builder defaults, no
   `--size-mib <N>`); built+verified artifact line
   `out/a71-winpe.img` 1677721600 B, sha256
   `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`;
   layout ESP 838860800 B LBA 34–1638433 @17408, `pe` 838825984 B
   LBA 1638434–3276765 @838878208.
4. Step 2 step 4 (repartition): `<End - 4GB>` replaced by
   sector-exact spec — shrink 1638332 sectors / 838825984 B;
   `mkpart userdata ext4 <U0s> <U0e-1638332>`,
   `mkpart pe fat32 <U0e-1638331> <U0e>`, `print`-verify
   (1638332s / 838825984B, end ≤ `U0e`, backup header intact),
   `quit`; GPT tail caveat kept+sharpened (`<U0e>` = old
   `userdata` end, disk-end−34, not disk end; never hand-`dd`
   GPT sectors); 1 MiB-alignment variant 1638400 sectors noted;
   format tokens `mke2fs -t ext4 /dev/block/sda<N>` /
   `mkfs.fat -F32 -s1 /dev/block/sda<N+1>` (push only), `<N>`/
   aliases UNKNOWN until `print` (MUST-VERIFY ON DEVICE).
5. Step 2 step 5 (deploy): primary contents-push
   (`mount /dev/block/by-name/pe /mnt/pe`,
   `adb push <extracted>/. /mnt/pe/`) with the `bootmgfw.efi`
   `cp` first for a direct zip-tree push; equivalent
   partition-slice `dd` with exact offsets/LBAs (host
   `skip=1638434 count=1638332`, `mcopy @@838878208`; device
   `adb push <host_pe_slice> /workspace/pe.fat`,
   `dd if=/workspace/pe.fat of=/dev/block/by-name/pe bs=512
   count=1638332`, `pe` unmounted, skip `mkfs.fat`); ESP slice
   host extraction given (`skip=34 count=1638400`, `@@17408`)
   but dest flagged plainly: **dest UNKNOWN, skip if unknown,
   do not invent one** — no ESP partition/block device named.
6. GUIDE2 intro: pointer line
   `Full flash+photo bisect order: BISECT-PROTOCOL.md`.
7. GUIDE2 §3 WinPE-zip bullet (superseded line): "the builder
   does not do this copy itself" replaced — live builder **does**
   synthesise `bootmgfw.efi` inside the image; manual `cp` only
   for a direct extracted-tree push.
8. GUIDE2 §5 status row (superseded line): "No
   `WINPEBUILD-AUDIT.md` at this snapshot … 64 MiB default…"
   replaced with built+verified artifact (1677721600 B, full
   sha `b4147c3c…302ff99e7`, ESP 838860800 B + `pe` 838825984 B)
   pointing at corrected Step 2 steps 4–5.
9. References: added `WINPEBUILD-AUDIT.md` /
   `WINPEDEPLOY-AUDIT.md` bullet (artifact + corrected deploy
   spec, whole-image `dd` prohibited, ESP dest UNKNOWN).

Obsolete 64 MiB carrier plan removed everywhere it appeared
(Step 2 step 3 parenthetical + GUIDE2 §5 row, edit 3/8): no
`64 MiB`, `<End - 4GB>`, or `--size-mib <N>` remains (harness
absence checks).

## Mismatch → edit mapping (WINPEDEPLOY-AUDIT §4, 8 items)

| # | Mismatch | Guide edit |
|---|---|---|
| M1 | `<End - 4GB>` over-allocates (4 GiB vs 838825984 B `pe` slot; unit ambiguous) | 1, 4: exact 1638332 s / 838825984 B shrink, sector expressions |
| M2 | PIT 64 MiB carrier obsolete (short 771717120 B) | 3, 8: 64 MiB lines deleted; real 800 MiB slots + artifact line |
| M3 | Builder sizing underspecified (`--size-mib <N>`, defaults rescale) | 3: pinned `--size-mib 1600 --esp-mib 800` |
| M4 | Method ambiguity (whole-image vs slice vs push) | 1, 5: contents-push primary, `pe`-slice `dd` equivalent, whole-image `dd`/`fastboot flash` prohibited |
| M5 | ESP slice has no deploy dest (UNKNOWN) | 5: host extraction only, dest UNKNOWN / skip-if-unknown / do-not-invent |
| M6 | Pushed tree loses builder `bootmgfw.efi` synthesis | 2, 5, 7: `cp` for direct push, or builder `pe` slice; GUIDE2 §3 stale claim corrected |
| M7 | Device-path/number tokens incomplete | 4, 5: `mke2fs`/`mkfs.fat`/`mount`/`sda<N(+1)>` tokens in place, `<N>` + alias existence UNKNOWN until `print` |
| M8 | GPT tail / `<End>` / alignment ambiguity | 4: `<U0e>` = last usable LBA (disk-end−34), verify printed 1638332 s, 1638400-sector alignment variant, no hand-`dd` of GPT |

## Harness

`scripts/test-guide3.py` (Python stdlib only): 37 checks —
838825984 / 1638332 / 1677721600 / full `b4147c3c…` sha tokens,
pinned builder params, BISECT-PROTOCOL pointer, whole-image-`dd`
prohibition, sector-exact `mkpart` lines, GPT tail caveat,
alignment variant, format/mount/push/slice-`dd` tokens, ESP
UNKNOWN flag; absence checks for `<End - 4GB>`, `64 MiB`,
`--size-mib <N>`, stale builder-copy claim; GUIDE2 preservation
(photo step, 90×100 spec, AP filename, boot11 flash).

- Live: PASS rc 0, 37/37 (`logs/phase-guide3-harness.log`).
- Seed `--seed` (sha stripped in `tmp/phase-guide3/` copy):
  FAIL rc 1, exactly the full-sha token
  (`logs/phase-guide3-seed.log`).
- Post-cleanup re-run: PASS rc 0 (`logs/phase-guide3-harness-postclean.log`);
  harness needs nothing from scratch.

## Deliverables / cleanup

- `TEST-GUIDE.md` (edited), `GUIDE3-AUDIT.md` (this file),
  `scripts/test-guide3.py`, `logs/phase-guide3-*.log`.
- `tmp/phase-guide3/` (orig copy, diff, seed copy) deleted at
  lane end; verified absent (`logs/phase-guide3-cleanup.log`).
