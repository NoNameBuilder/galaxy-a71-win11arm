# WINPEREAL1-AUDIT — REAL `out/a71-winpe.img` pe-slice into synthetic GPT

Verdict: **PASS — sizes/offsets line up exactly, no SPEC-MISMATCH, no push-tool fix needed.**
Window length == dest `pe` capacity (excess 0 B, remainder 0). Real carrier
slice pushed `--execute` into a synthetic GPT in scratch; dest slice sha256
== source window sha256 (live re-hash). Host-side scratch only: no emulation,
no builds, no device/disk/out writes, stdlib only, `nice -n 10`.

Deliverables: this audit, `scripts/test-winpe-real1.py`,
`logs/phase-winpe-real1-{harness,seed,harness-postclean,rehearse}.log`.
Scratch `tmp/phase-winpe-real1/` + `tmp/phase-rehearse1/` (rehearse
workdir root, required by that tool) removed after runs; verified absent.
`scripts/push-winpe-contents.py` unchanged (sha256
`b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca`): exact-fit
push worked as-is, no bug exposed.

## Spec math (TEST-GUIDE.md Step 2, quoted)

- L171-178: carrier built with `--size-mib 1600 --esp-mib 800`.
- L180-186: “Built+verified artifact: `out/a71-winpe.img` 1677721600 B
  (1600 MiB), sha256 `b4147c3c…ff99e7` … ESP 800 MiB exact (838860800 B,
  LBA 34–1638433, byte offset 17408) and `pe` 838825984 B (799.967 MiB,
  LBA 1638434–3276765, byte offset 838878208)”.
- L197-198: “create `pe` only … 1638332 sectors = 838825984 B”; L211
  `mkpart pe fat32 <U0e-1638331> <U0e> ; 1638332 sectors exactly`.
- L256 (the slice source): `dd if=out/a71-winpe.img of=<host_pe_slice>
  bs=512 skip=1638434 count=1638332`; L257 corroborates:
  `mcopy -s -i out/a71-winpe.img@@838878208 '::/' <host_pe_tree>/`.
- L274-278: “ESP slice — **not deployed anywhere** … creates/tests `pe`
  only (1638332 sectors = 838825984 B, `skip=1638434 count=1638332`)”.

Chosen window (per the dd quote, **not** `[0,838825984)` — that window holds
PMBR+GPT+ESP and is the whole-image stamp the guide prohibits, L153-156):
`[1638434*512, +1638332*512) = [838878208, 1677704192)` of
`out/a71-winpe.img`, length **838825984 B**. Arithmetic:
`1638434*512=838878208`, `1638332*512=838825984`, end `1677704192`,
carrier tail `1677721600-1677704192=17408 B = 34*512` (backup GPT).
`scripts/deploy-winpe-pe.py` L29-31 asserts the same shrink:
`SHRINK_BYTES == 838825984 == 1638332*512`.

## Live source state (streamed, this lane)

- `out/a71-winpe.img` size **1677721600 B** (== spec), mode regular 0644,
  opened `rb` only; size+mtime identical before/after (harness check).
- Full sha256 (streamed) `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`
  == spec L181-182 token.
- Carrier GPT parsed live (deploy `load_gpt`, CRC-checked):
  `ESP [34,1638433]` 1638400 s / 838860800 B off 17408;
  `pe [1638434,3276765]` 1638332 s / 838825984 B off 838878208 — matches
  the dd skip/count exactly.
- Source window sha256 `[838878208,+838825984)`:
  `4fe590374f0b4239f100b9e448014d94058d3128486d05d354e0d65f0597566f`.

Capacity check: dest `pe` slot 838825984 B vs window 838825984 B —
**exact fit, excess 0 B**. No SPEC-MISMATCH branch taken live (the branch
exists in the harness: any size/entry/sha/capacity mismatch prints
`SPEC-MISMATCH live=… spec=…` and pushes nothing).

## Integration run (actual, `logs/phase-winpe-real1-harness.log`, 27 checks PASS)

| Step | Action | Result |
|---|---|---|
| 1 spec/live | stat + GPT parse + full/window streamed sha vs spec tokens | all match (above) |
| 2 dest GPT | `make-gpt.py --size-mib 1024 --esp-mib 128` (sparse `truncate`, 1073741824 B) → rename `Windows`→`userdata` (CRCs fixed) → 4 sentinels (ESP, userdata-first, before-slice, after-slice) | rc0 |
| 3 deploy | `deploy-winpe-pe.py --execute` | userdata `[262178,2097117]`→`[262178,458785]` (196608 s), `pe [458786,2097117]` 1638332 s / 838825984 B off 234898432; backup GPT 22016 B |
| 4 slice | streaming copy of window → scratch `pe.slice` (push tool takes a whole pe-image file) | size 838825984 B |
| 5 dry-run | `push-winpe-contents.py` (no flag) | rc0, `bytes_to_write=838825984 write_range=[234898432,1073724416) remainder_untouched_bytes=0` |
| 6 execute | `push-winpe-contents.py --execute` | rc0, “wrote 838825984 B only into slice [234898432,1073724416) … verify slice sha256 == pe-image sha256 = `4fe59037…7566f`” (tool-internal verify) |
| 7 verify | harness re-hashes dest slice + source window live | both `4fe590374f0b…7566f`, equal; 4 sentinels outside slice unchanged; final GPT entries stable; source size/mtime unchanged |
| 8 rehearse (full-chain tail) | `rehearse-winpe-deploy.py --workdir tmp/phase-rehearse1/run-real1` (fresh; its own make-gpt→deploy→push→plan chain with its 65536 B synthetic) | rc0, `REHEARSAL-PASS steps=5`, STEP1–5 each `rc=0`; final layout identical to steps 2–3 table (below) |

Final dest GPT table:

```
ENTRY idx=0 name=ESP first=34 last=262177 sectors=262144 bytes=134217728
ENTRY idx=1 name=userdata first=262178 last=458785 sectors=196608 bytes=100663296
ENTRY idx=2 name=pe first=458786 last=2097117 sectors=1638332 bytes=838825984
```

Dest `pe` byte range `[234898432,1073724416)`; end+17408 = dest size
(backup GPT). This closes the REHEARSE1 gap (65536 B synthetic pattern):
the bytes pushed are the real built carrier's `pe` partition bytes.

## Full chain (additive redirect, each rc quoted from logs)

Standalone fresh rehearse run also captured in
`logs/phase-winpe-real1-rehearse.log` (default workdir
`tmp/phase-rehearse1/run1`, removed after):

| # | Command | rc | Quoted proof |
|---|---|---|---|
| 1 | `make-gpt.py disk.img --size-mib 1024 --esp-mib 128` (+rename) | 0 | `1024 MiB ESP=[34,262177] Windows=[262178,2097117]` |
| 2 | `deploy-winpe-pe.py disk.img --execute` | 0 | `DONE execute: userdata shrunk to [262178,458785], pe created [458786,2097117] (838825984 B)` |
| 3 | stream-copy window [838878208,+838825984) → `pe.slice` | — (in-harness) | `SLICE size=838825984 sha=4fe59037…7566f` |
| 4 | `push-winpe-contents.py disk.img --pe-image pe.slice` (dry-run) | 0 | `bytes_to_write=838825984 … remainder_untouched_bytes=0`, `DRY-RUN … NOTHING written` |
| 5 | `push-winpe-contents.py … --execute` | 0 | `DONE execute: wrote 838825984 B only into slice [234898432,1073724416) … slice sha256 == pe-image sha256 = 4fe59037…7566f` |
| 6 | `rehearse-winpe-deploy.py --workdir …/run-real1` (fresh) | 0 | `STEP1-PASS rc=0` … `STEP5-PASS rc=0`, `REHEARSAL-PASS steps=5` |
| 6b | standalone `rehearse-winpe-deploy.py` (fresh, default run1) | 0 | same STEP1–5 `rc=0` lines in `phase-winpe-real1-rehearse.log` |

Final GPT entry table — real-chain dest (step 7) and rehearse final
table (step 6/6b) are layout-identical:

```
ENTRY idx=0 name=ESP first=34 last=262177 sectors=262144
ENTRY idx=1 name=userdata first=262178 last=458785 sectors=196608
ENTRY idx=2 name=pe first=458786 last=2097117 sectors=1638332
ENTRYTABLE-HASH (rehearse) sha256=15604720fdd3302374f782443dfc13d8af26c19443710604b5fae77e64971244
```

Slice shas (distinct, do not conflate): **real window/dest slice**
`4fe590374f0b4239f100b9e448014d94058d3128486d05d354e0d65f0597566f`
(838825984 B at dest offset 234898432); rehearse-internal synthetic slice
65536 B at same offset, sha
`8a2b4bbe286a7be6eb057b356afd30557387eb9ab655b2e095adac0baf69190f`
(its STEP3 quote). Push tool handled the real-size slice exact-fit with
no bug: no fix applied (sha above unchanged), so WINPEPUSH a–e baselines
were not rerun — nothing in the tool changed.

## Tests (harness `scripts/test-winpe-real1.py`)

- **Normal:** 27 PASS, `HARNESS-PASS`, rc0 (`nice -n 10`; subrun timeout
  60 s, push-execute ceiling 120 s + 1 retry — see Limits). Post-cleanup
  rerun PASS (27 checks, same slice/entrytable shas).
- **Seed (`--seed`):** harness copied into scratch, full-sha token flipped
  `b414…`→`b514…`, copy run → `SPEC-MISMATCH full sha256: live=b414… spec=b514…`,
  no push, copy rc1; harness expect-success assert fires → harness rc1 as
  designed (`logs/phase-winpe-real1-seed.log`). Both scratch trees removed.
- **Load transient (observed, superseded by final PASS logs):** under
  host load ~15 (parallel lanes), two 60 s push-execute attempts timed
  out during the tool's verify re-read — dest bytes were already correct
  (independent re-hash matched) but rc was 124; harness reported clean
  `HARNESS-FAIL` rc1 with no traceback. Ceiling raised to 120 s for that
  one subrun (calm-host runs of the same step finish well under 60 s;
  earliest full harness run was 38–44 s total).
- **Mismatch branch:** same code path as seed (live-vs-spec token compare
  before any build/push); not taken with the live carrier.
- Live tool shas: deploy-winpe-pe.py
  `20ffb34f…44e9` (unchanged), make-gpt.py `703006c0…6e0`,
  make-winpe-image.py `61d55170…b65` (interface/builder of source only).

## Limits

- Byte-equality to the carrier `pe` window only: no FAT mount/`mcopy` tree
  listing, no boot claim, no on-device behaviour. (Carrier-internal FAT
  validity was the builder lane's proof; here the carrier GPT entry +
  full sha pin the window to that built artifact.)
- Exact-fit push: remainder is 0 B, so nothing inside `pe` is expected to
  survive — sentinels are placed only outside the slice by design.
- Synthetic dest is 1024 MiB/ESP-128 MiB (REHEARSE1 shape), not the phone
  layout; `pe` LBA/offset therefore differs from the carrier (234898432
  vs 838878208) exactly as the push tool computes per-target. Phone-side
  alignment caveat (guide L216-220, 1980 mod 2048) remains MUST-VERIFY
  ON DEVICE, not tested here.
- Rehearse tail uses that tool's required scratch root
  `tmp/phase-rehearse1/` (its workdir rule refuses other paths); removed
  after every run and verified absent. Its internal push is its 65536 B
  synthetic pattern (REHEARSE1 design) — the real-window push is steps
  1–5 above, not rehearse's STEP3.
- Regular files in scratch only; `out/` read-only throughout.
