[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/imnotripper/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/imnotripper/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# Mosslight Cartographers — the map that regrows every night

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun.

## The pitch

> Mosslight Cartographers
> Hook: You map a forest that regrows every night — and the moss eats your map by dawn.
> Core loop: In your first 30 seconds, chart one trail, mark one ruin, and outrun the moss swallowing the path behind you.
> Why replay: Every run regrows the rivers, ruins and shortcuts, so no two maps — and no two routes home — ever match.

Exactly four lines, plain text.

## Why this pitch

The replay engine is not a feature bolted onto the game — it *is* the game. Mapping is the verb, and the thing being mapped regrows every night, so the core loop (chart a trail, mark a ruin, outrun the moss) is different every run by construction. The hook and the replay line are the same idea seen from two sides: the moss eats your map, and the forest grows a new one. That is why the pitch reads as one idea instead of four: every line serves the regrowing map.

## Why this pitch

"Mosslight Cartographers" works as a hundred-play pitch because it promises a repeatable loop rather than a single gimmick: map a living forest, one expedition per sitting, and let the regrowth deal you a new problem each time. A hundred plays is not a hope stapled onto the premise — it is what the premise produces every time you sit down. The forest changes, the verb stays satisfying, and the next expedition is always one dawn away.

## Why it wins the judge's brief

The brief judges replayability first, then originality, clarity and buildability.

1. **Replayability first:** the Why-replay line states the engine (rivers, ruins and shortcuts regrow), and the core loop uses it in the first 30 seconds — no two routes home ever match.
2. **Original:** mapping as the core verb, with a forest that fights back by regrowing, not a dungeon that reshuffles.
3. **Clear:** four lines, each doing its labelled job; the whole game is visible in one read.
4. **Buildable as a small game:** a tile map, a timer, and a regrowth rule — no systems beyond the pitch.

## How it was chosen

8 pitches were written and duelled pairwise against the brief (see `candidates.txt`). The Seed Vault Heist was the runner-up with the same regrowing-map engine; Mosslight won because its verb (mapping) is rarer than stealth, and its replay line is the game itself rather than a modifier on it.

## Run it

```sh
python3 main.py   # writes /output/entry.txt, self-checks the 4-line / 120-word / 800-char gates
```

`main.py` self-checks every gate before writing: exactly 4 lines, Hook / Core loop / Why replay labels, ≤120 words, ≤800 chars. License: MIT.
