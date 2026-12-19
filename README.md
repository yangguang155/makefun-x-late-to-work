# makefun-x-late-to-work

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/yangguang155/makefun-x-late-to-work/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/yangguang155/makefun-x-late-to-work/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

A late-to-work excuse in one line: six leashes, a promised "thirty seconds", and a corgi union filing grievances about pigeons.

> Sorry I'm late: a dog walker handed me six leashes, said 'thirty seconds,' and returned to a corgi union filing grievances about pigeons.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) a single line giving a funny excuse for being late to work; (2) the joke lands — clear setup, punchline pays off, not a random absurd claim; (3) original and surprising, an unexpected twist over a tired cliché; (4) tight and easy to say out loud, no wasted words; (5) relatable to anyone who has arrived late, harmless enough to tell a boss. Gate: 1–140 characters; this entry is 137 characters, 23 words.
- Quality gate: eight drafts with wholly fresh premises (crossing guard deputized, smart-lock update, dry cleaner's wrong suit, elevator sofa, dog-walker leashes, ring down the sink, grandma video call, tree-costume zipper — deliberately no stock alarm/cat/traffic, a saturated template) were blind-judged pairwise against 3 decoys (stock alarm/cat/traffic pile-up, traffic pun ending, AI lyricism). The dog-walker draft won 10/10, 3-0 against the decoys, which finished bottom three. In the mutation round, five variants (detail, dialogue, compress, ending, narrator) plus the original were blind-judged against the decoys; the ending variant won 8/8, 3-0 against the decoys, and is the final text above.
- Why it won: a believable favour — holding six leashes for "thirty seconds" — escalates offstage and returns as paperwork: the smallest dog has organized the others and is filing grievances about pigeons. The scene is concrete, sayable to a manager, and the last word lands the picture instead of a pun.
- Editor re-check (2026-12-19): re-ran `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp dir and verified `entry.txt` byte-for-byte against the line quoted above — 137 characters, 23 words, a single line with no trailing newline, inside the 1–140 character gate. Entry text unchanged.
