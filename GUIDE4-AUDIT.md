# GUIDE4-AUDIT — TEST-GUIDE.md ESP destination correction (lane GUIDE4)

Host-only docs edit. No device ops, no git ops. Only project file
edited: `TEST-GUIDE.md` (plus this audit, the harness, and logs).
Scratch only `tmp/phase-guide4/`, deleted at lane end (verified
absent, `logs/phase-guide4-cleanup.log`).

Sources read: `ESPDEST-AUDIT.md` (rank 1: ESP slice deployed
nowhere — identical boot content already on `pe`; rank 2:
contingency new ESP partition if Mu BDS ignores `pe`; primary
`pe`-only shrink 1638332s/838825984B, `dd skip=1638434
count=1638332`; contingency shrink 3276732s, ESP `skip=34
count=1638400`; boot `fastboot boot out/Mu-a71-boot.img` → BDS →
bootmgfw on `pe` or `pe` BOOTAA64, BootOrder UNKNOWN),
`TEST-GUIDE.md` pre-edit (GUIDE3 WinPE section, 508 lines),
`GUIDE3-AUDIT.md`, `BISECT-PROTOCOL.md` (pointer already in guide).

## Diff summary

- `TEST-GUIDE.md`: 508 → 520 lines (+12 net; unified diff vs a
  `tmp/phase-guide4/` orig copy in `logs/phase-guide4-diff.log`:
  30 added / 18 removed content lines). **7 surgical edit sites**,
  all ESP lines in/pointing at the GUIDE3 WinPE section; everything
  else preserved (GUIDE3 tokens `838825984`, `b4147c3c…` full sha,
  `mkpart pe`, contents-push, whole-image-`dd` prohibition all
  harness-checked below).

## Diff mapping (old ESP line → GUIDE4 replacement)

| # | Pre-edit location | Was | Now |
|---|---|---|---|
| 1 | Step 2 step 3, carrier note (old L184–187) | step 5 pushes tree / `dd`s `pe` slice only (ESP fate unstated) | adds: ESP slice is not deployed anywhere (see step 5) |
| 2 | Step 2 step 4, shrink intro (old L194–196) | shrink `userdata` by exact `pe` slot (1638332s/838825984B) | adds explicit primary rule: create `pe` only, no ESP partition in the primary deploy |
| 3 | Step 2 step 5, ESP paragraph (old L271–278) | "ESP slice — dest UNKNOWN, skip if unknown, do not invent one"; host extraction `skip=34 count=1638400` given, no dest, deploy nowhere until PIT/`print` assigns one | "ESP slice — **not deployed anywhere.**" Plain reason: `pe` already carries identical boot content (`EFI/BOOT/BOOTAA64.EFI`, `EFI/Microsoft/Boot/bootmgfw.efi`+BCD); primary creates/tests `pe` only (`skip=1638434 count=1638332`). Whole-image `dd`/`fastboot flash` still prohibited. Collapsed contingency (`<details>`): only if BDS does not find the `pe` files — shrink 3276732s, `userdata [U0s, U0e-3276732]`, ESP `[U0e-3276731, U0e-1638332]` (`skip=34 count=1638400`), `pe [U0e-1638331, U0e]` (`skip=1638434 count=1638332`); ESP device token UNKNOWN until `print`, MUST-VERIFY ON DEVICE |
| 4 | Step 2 step 6, boot line (old L279–285) | "either BDS enumerates the ESP `\EFI\Microsoft\Boot\bootmgfw.efi`, or the `pe` … BOOTAA64 fallback, or Boot####"; auto-enumeration UNKNOWN | boot Windows PE **from `pe`**: `fastboot boot out/Mu-a71-boot.img` (existing Step-2 token kept per lane instruction/ESPDEST §5.4; `out/Mu-a71-boot11.img` is the `BISECT-PROTOCOL.md` heimdall-flash bisect image, NOT a fix — not substituted) → BDS → bootmgfw on `pe`, or `pe` BOOTAA64 fallback, or manual Boot#### on `pe`; BootOrder persistence + auto-enumeration UNKNOWN until device test; photo/success criteria by reference to the existing `BISECT-PROTOCOL.md` pointer in the 2026-12 update — pointer kept, no criteria duplicated |
| 5 | Troubleshooting, no-boot-entry row (old L336) | "ESP/`pe` files missing" | "`pe` files missing"; manual Boot#### check, and only then the step-5 ESP contingency |
| 6 | References, WinPE bullet (old L363–366) | whole-image `dd` prohibited, ESP dest UNKNOWN | ESP slice not deployed anywhere — identical boot content on `pe`; ESP-partition contingency only if BDS ignores `pe` |
| 7 | 2026-12 §5 status row, WinPE image (old L501) | deploy … (exact 838825984 B shrink, contents-push, ESP dest UNKNOWN) | deploy … corrected by `WINPEDEPLOY-AUDIT.md`/`ESPDEST-AUDIT.md` (`pe` only — ESP slice not deployed anywhere, identical boot content on `pe`; contingency ESP partition only if BDS ignores `pe`) |

ESP mentions checked and intentionally preserved (not primary-deploy
instructions): DANGER block "foreign PMBR+GPT+ESP at offset 0"
(prohibition context, old L153); artifact layout description
"ESP 800 MiB exact … `pe` 838825984 B" (old L181–183); Step 3
production-image ESP from the user's ISO (old L306, ESPDEST rank 3,
different content set); References "WinPE partition/ESP builder"
builder description (old L361). No line implying primary ESP
partition creation or whole-ESP `dd` remains (harness absences).

## Harness

`scripts/test-guide4.py` (Python stdlib only): 21 checks —
`skip=1638434 count=1638332`, contingency `3276732s` + ESP
`skip=34 count=1638400` + userdata expression, ESP-nowhere plain
line, identical-boot-content-on-`pe` reason, create-`pe`-only,
collapsed contingency summary/condition, existing boot token,
BootOrder UNKNOWN, BISECT pointer; GUIDE3 preservation
(`838825984`, full `b4147c3c…` sha, `mkpart pe`, contents-push,
whole-image-`dd` prohibition); absences for `ESP dest UNKNOWN`,
the old ESP-skip line, "enumerates the ESP", "ESP/`pe` files
missing".

- Live: PASS rc 0, 21/21 (`logs/phase-guide4-harness.log`).
- Seed `--seed` (`skip=1638434` stripped in a `tmp/phase-guide4/`
  copy): FAIL rc 1, exactly the pe-slice-`dd` token
  (`logs/phase-guide4-seed.log`).
- Post-cleanup re-run: PASS rc 0 (`logs/phase-guide4-harness-postclean.log`);
  harness needs nothing from scratch.

## Deliverables / cleanup

- `TEST-GUIDE.md` (edited), `GUIDE4-AUDIT.md` (this file),
  `scripts/test-guide4.py`, `logs/phase-guide4-*.log`
  (harness, seed, harness-postclean, diff, cleanup).
- `tmp/phase-guide4/` (orig copy, diff, seed copy) deleted at
  lane end; verified absent (`logs/phase-guide4-cleanup.log`).
