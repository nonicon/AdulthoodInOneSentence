# AdulthoodInOneSentence

[![Adulthood, Reviewed in One Sentence](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![Rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/nonicon/AdulthoodInOneSentence/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![Reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/nonicon/AdulthoodInOneSentence/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

A one-sentence product review of being an adult, written for the make.fun
bounty [Adulthood, Reviewed in One Sentence](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0).

## The entry

> One star: the free trial ended at eighteen, and now every month charges my bank account and my lower back.

Twenty words, one line, plain text: the voice of a store review, the joke
built on a truth almost every adult recognises — adulthood bills you monthly,
in money and in your body.

## How it works

`main.py` (Python 3 standard library only, no dependencies) writes the
sentence to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set).
The entry passes the bounty gate: UTF-8 text, 1–160 characters, a single
line, at most 25 words.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Verify

```sh
OUTPUT_DIR=/tmp/out-test python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
