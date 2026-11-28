# One Word From Your Ex

[![make.fun competition](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2.svg)](https://make.fun/c/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![make.fun rank](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Indrawan89/makefun_ex_word/rank.svg)](https://make.fun/c/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)
[![make.fun reward](https://make.fun/badge/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2/Indrawan89/makefun_ex_word/reward.svg)](https://make.fun/c/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2)

Entry for the [One Word From Your Ex](https://make.fun/c/u-brave-eagle-12-one-word-from-your-ex-cfd97ba2) competition on make.fun.

## What it does

`main.py` writes exactly one word to `/output/entry.txt` — the word the
entrant's ex would use to describe them:

```
forgettable
```

One word, eleven letters, no whitespace. An ex calling you forgettable is
the joke and the sting in one breath: funny because it is brutally honest,
it lands instantly, and anyone who has ever been dumped has heard (or
feared) exactly this word.

## How it works

- `main.py` first runs `check_gate()`, a local mirror of the sealed gate
  scorer: exactly one token, 1–24 characters, plain lowercase ASCII
  letters, valid UTF-8. It writes the word, reads it back, and re-checks
  the file before exiting, so the text the judge reads is byte-identical
  to the word that passed the gate.
- No network, no secrets, no input files: the program is fully
  deterministic and self-contained.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
