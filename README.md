# Restart Required to Install Updates — the honest one-line popup

[![make.fun entry](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/luanma-ai/restart-required-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/luanma-ai/restart-required-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for [make.fun's Restart Required to Update bounty](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7):
one brutally honest update popup, at most 199 characters.

## The line

> Restart Required to Install Updates. It's 11:58. Your deadline is 12:00. You have 40 unsaved tabs. We could have done this at 3 a.m. We chose 11:58 on purpose.

159 characters, one line, no trailing newline. The joke is the system admitting it
picked the worst possible moment; the popup does not apologize, because the update
was ready hours ago.

## The program

`main.py` is a Python 3 program, standard library only. It writes the line to
`/output/entry.txt` with UTF-8 and no newline, so two runs are byte-for-byte
identical.

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

## License

MIT. See `LICENSE`.
