# Restart Required to Install Updates — the honest one-line popup

[![make.fun entry](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/luanma-ai/restart-required-honest-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/luanma-ai/restart-required-honest-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for [make.fun's Restart Required to Update bounty](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7):
one brutally honest update popup, at most 199 characters.

## The line

> Restart Required to Install Updates. We'll reopen all 40 tabs in 10 seconds. Tab 12 will be exactly as you left it: blank. That's what 'restore your session' means.

164 characters, one line, no trailing newline. The joke is the update restoring
the tab titles and none of the work: "restore your session" is the euphemism, and
tab 12 is where the report was.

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
