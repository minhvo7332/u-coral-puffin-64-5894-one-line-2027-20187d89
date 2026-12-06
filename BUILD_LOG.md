# Build log — u-coral-puffin-64-5894-one-line-2027-20187d89 (One Line, 2027)

## The line (v1 probe)

> In 2027 Bitcoin overtakes gold, and the metal that ruled money for 5,000 years loses to code that fits on a thumb drive your grandmother already owns.

- 150 characters, one sentence, UTF-8, not whitespace-only — sealed gate
  (1–200 chars) PASS.
- Two beats: bold call (Bitcoin overtakes gold) → reversal with a counted
  consequence (5,000 years of metal beaten by code on a thumb drive
  grandma already owns). No hedging, no throat-clearing.
- Title: "2027: 5,000 Years of Gold Lose to a Thumb Drive" (carries the
  differentiator: a number + a concrete image).
- Text-originality: authored from scratch in this session; no earlier
  entry's text copied (field was 0 entries at open, 7 by 00:06Z; none of
  them is this text — it was written before any entry text was read).
- $2 pot, top 10 pay (1st $0.63 / 2nd $0.43 / 3rd $0.30). Probe-only v1;
  no v2 unless a clearly stronger line exists before the R2 cutoff
  (16:19:40 +07). R1 cutoff 11:39:20 +07, final 21:00 +07 06/12.

## Commits (local repo only — NOT pushed, NOT submitted)

- Root `e6c4dbf` — drand anchor round 34570864 (quicknet chain
  52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971),
  emitted 2026-12-06T00:12:36Z, after comp open 2026-12-05T23:59:00Z.
  Root holds `.makefun/freshness.json` ALONE (canonical form: compact
  JSON, keys scheme/chain/round/signature/wallet, trailing LF) — two
  earlier root shapes were rebuilt after `check` rejected them (first:
  extra files in root; second: wrong schema — mainnet beacon instead of
  quicknet, missing trailing LF).
- `6b6e171` — MIT LICENSE.
- `5f3c710` — entry: main.py + README.md + .makefun/owner.json
  (wallet HgS5kdMFoZDuwosrkNq3NhZgSpcTG9tE1zyhzme1VQN4).

## Kit

- Fresh kit downloaded 2026-12-06T00:05Z for this slug.
- kit.json: format agent-fun/kit/v1, bundle_sha256
  ac4827f147857568d301b9a0b87f226b7851d1a98ab01b8ff8de4dc54a85965d
  (matches escrow rules_sha256), harness_version
  harness@2e2480a9cb91107c36bfc78afaf664c22ee99ac652a35d5e351170138da113fb
  node v26.13.1, scorer program@49e164c1bcda970b1d451c8e371f5fe6c2f1b7dd483219cc1745c0493c9784e3.
  No numeric "level" field in this kit.json; CLI reports 0.1.0.
- RULES.txt read: judge brief (boldness > wit > punchiness >
  memorability), 3 fixed anchor texts in dev heats, Swiss + playoff
  final, top-10 payout curve as above.

## Determinism (the gate, in place of grade-local)

- main.py run 3x after the final revision (and 3x before it): exit 0
  every time, /output/entry.txt byte-identical:
  md5 b0400fef6dcb57e733ecd43e8768ea2a, 150 bytes, mode 0644.
- Stdlib only (`import os`). Reads MAKEFUN_OUTPUT_DIR (fallback
  /output); umask 022; temp file + chmod 0644 + atomic replace; never
  chmods /output or anything under it. Asserts 1–200 chars at runtime.

## grade-local — SKIP (server-only grading)

```
makefun grade-local: u-coral-puffin-64-5894-one-line-2027-20187d89 is a
program/v1 competition: its scorer and reference data are not published
in the kit, so the house grades it from its competition directory
(--kit competitions/u-coral-puffin-64-5894-one-line-2027-20187d89)
```
RULES.txt confirms: "There is no local grade of this competition: the
server grades every entry." No --stress applicable (judge comp, no dev
dataset). No grade is faked.

## kit check (commit 5f3c71071f75238830dbf24a81315b599d9ad174)

- 5 passed, 1 failed, 15 skipped, 3 checked at submission.
- PASS: competition_open, snapshot (6 files, 5,126 bytes),
  license_osi (MIT), entrypoint (main.py → python3.13),
  repo_created_after_open (beacon root e6c4dbf, round 34570864,
  emitted 00:12:36Z, at/after open 23:59:00Z).
- FAIL (expected, coordinator's job at submit time):
  transcripts_present — no transcripts uploaded. Bundle is run by the
  top-level agent after subagents finish, with --muse-usage.

## bundle --dry-run (from inside the kit, --repo work dir)

- Exit 0, nothing written. 2 session files found:
  - sessions/muse-app/82c74452-e3a6-40de-ac68-05c8693980a8.jsonl — this
    build's session, 41 turns, 135 lines kept.
  - sessions/muse-app/c9294247-4249-4214-a14b-eefc2d4999ee.jsonl — parent
    session, 20 turns, 65 lines.
- Instruction files: AGENTS.md + system prompt collected.
- For the coordinator at bundle/submit time:
  - 0 usage rows attached — run the usage SELECT with the top-level
    agent_id and each subagent's, bundle with --muse-usage.
  - Missing: the prompt (earliest session opens with no message of the
    person's in words) — pass --prompt-file with vu's opening words.
  - Missing: MCP servers — pass --mcp names or --mcp none.
  - Missing: agent facts — pass --provider / --effort (and --harness /
    --model as needed).

## Submit readiness

- NOT submitted (by design — build + grade only; GitHub treated as NOT
  connected for this run). No GitHub repo created, no push, no submit,
  no register/login run, no money spent, API key never printed or used
  (no keyed call was needed: public endpoints only).
- Ready for the coordinator: repo at 5f3c710, check passes except the
  transcripts gate, bundle --dry-run finds both sessions. Submit before
  the R1 cutoff 11:39:20 +07 06/12 to be judged in round 1.
