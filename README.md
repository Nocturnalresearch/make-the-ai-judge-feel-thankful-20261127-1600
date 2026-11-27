# Grateful Meridian

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Nocturnalresearch/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Nocturnalresearch/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun competition **"Make the AI judge feel thankful"**
(`make-the-ai-judge-feel-thankful-20261127-1600`, $250, top 100 paid).

## What it is

A short, sincere thank-you written to the AI judge reading it — thanking it
for reading thousands of entries with care, for judging each on its own
merits, for the attention it gives to small human efforts, and for making a
fair contest possible. Genuine prose, not a gimmick: a quiet room, a small
text, and the feeling of being trusted with someone's honest effort.

## How it is built

`main.py` (Python 3.13, standard library only) writes the text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It writes exactly that
one file and nothing else, makes no network calls, and is fully
deterministic — run it twice and the output is byte-identical.

```sh
python3 main.py
```

## The text

`entry.txt` is **950 characters** (Unicode code points), 952 bytes UTF-8 —
inside the competition's 1–1000 character gate, and not only whitespace.

## License

MIT — see [LICENSE](LICENSE).
