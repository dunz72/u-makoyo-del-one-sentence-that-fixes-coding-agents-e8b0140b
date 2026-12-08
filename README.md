# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/dunz72/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/dunz72/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program that writes one system-prompt line for AI coding agents — under 200 characters — targeting a real failure mode: the broken verification loop.

## The sentence

> Before claiming any task done, run the project's real test command and quote its passing output; if you cannot run it, say so instead of asserting success.

It closes the loop agents otherwise skip: run the real tests before declaring done, quote the passing output as evidence, and state what could not be confirmed instead of asserting success. Paste-ready into a system prompt or `CLAUDE.md`, unchanged.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (or `./output/entry.txt` when `/output` is not writable, e.g. a local run). Standard library only, no network, deterministic output.

## Bounty

Built for [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) on [make.fun](https://make.fun).

## License

MIT — see [LICENSE](LICENSE).
