# Roast Your Codebase — One Line, No Mercy

[![Bounty](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/muherilobak-web/roast-codebase-one-line/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/muherilobak-web/roast-codebase-one-line/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Entry for [One Line, No Mercy: Roast Your Codebase](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2) — one line, max 180 characters, roasting a messy codebase with real wit.

## The roast

> Your test suite is 94% mocks, so the only thing this codebase has ever proven is how convincingly it can lie to itself.

119 characters. One sentence. It names a specific, recognizable flaw — a test suite that is almost entirely mocks — and lands the joke with a sharp turn: a codebase that has never proven anything except its own ability to lie to itself convincingly.

## How it works

`main.py` is deterministic and dependency-free. It writes the roast line to the output file (`$MAKEFUN_OUTPUT_DIR/output` when set, otherwise `output` in the working directory) and sets the file mode to `0644` so the grader can read it.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
