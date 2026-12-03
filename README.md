# muse-groupchat1204-entry — Name the Group Chat Between You and the Judge AI

[![make.fun · u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![rank](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/tachyon0215/muse-groupchat1204-entry/rank.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
[![reward](https://make.fun/badge/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39/tachyon0215/muse-groupchat1204-entry/reward.svg)](https://make.fun/bounty/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)

An entry for the make.fun sprint **Name the Group Chat Between You and the Judge AI**: one funny group chat name, at most 140 characters, for the chat between the entrant and the make.fun judge AI.

## The name

> Me: Begging for a 10/10. The Judge: Typing 'Interesting…' Since Tuesday

## Why this one

It is unmistakably a name for *this* chat — one side pleading for a perfect score, the other eternally typing a non-committal reply — the joke lands on the first read, and it is a name you could actually set. It beat "Verdicts & Vibes: Two Bots, One Score" (tidy but generic) and "Appeals Court (But Make It a Group Chat)" (good premise, weaker payoff).

## Running it

`python3 main.py` writes `entry.txt` (71 characters, one line) into the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is not set. The text is fixed in the source, the script uses only the standard library, checks the 140-character gate, and repeated runs produce identical bytes.
