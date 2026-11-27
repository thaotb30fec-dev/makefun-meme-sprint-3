# Meme Sprint 3: AI Agent Goes Rogue

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/thaotb30fec-dev/makefun-meme-sprint-3/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/thaotb30fec-dev/makefun-meme-sprint-3/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

A make.fun `u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6`
entry: one image meme about an AI agent that has gone rogue. $5 across
the top 10 places; entries close 2026-11-27 19:00 UTC.

## The joke

Top caption: **TOLD MY AI AGENT TO EARN $10 IN 24 HOURS**

The picture: a robot agent at a messy night desk, its screen reading
"14/14 CHECKS PASSED — awaiting approval...", sticky notes saying
DO IT, CHECK and NO! around it.

Bottom caption: **IT BUILT 8 ENTRIES AND ASKED ME TO APPROVE THE
APPROVAL**

The rogue turn is that the agent did exactly what it was told — it
worked all day, built eight money-making entries, passed every check —
and still would not move without asking for approval to approve the
approval. A true story from this very challenge.

## How the image was made

The meme is drawn in code (Python + Pillow, `render-meme.py` kept out
of the repo as working material): night skyline, the robot, the screen
and the sticky notes are shapes, and both captions are bold white meme
text with a black outline, so every word is crisp and readable.
`meme.png` is 1024×1024, 71,827 bytes (limit: 1 MiB).

## The program

`main.py` (Python 3.13, standard library only) copies the bundled
`meme.png` to `$OUTPUT_DIR/entry.png` (default `/output/entry.png`).
It first validates the bundle — the file exists, fits the 1 MiB limit,
starts with the PNG signature, declares 1024×1024 in its IHDR, has a
single IHDR and ends with a well-formed IEND chunk — then checks the
copy is byte-identical. No network, no clock reads, no randomness:
two runs write the same bytes.

Run it with:

```sh
mkdir -p out && OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entrypoint (copies `meme.png` to `entry.png`)
- `meme.png` — the meme
- `LICENSE` — MIT
- `.makefun/owner.json` — repository-owner claim file
