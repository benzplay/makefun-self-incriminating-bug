# Suspicious Man in My Dressing Gown

[![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/benzplay/makefun-self-incriminating-bug/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/benzplay/makefun-self-incriminating-bug/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the make.fun bounty "Self-Incriminating Bug Lines: The
Long Comedy Jam": one funny subject line for a software bug report
where the reporter is obviously at fault and never notices.

The entry line:

> Doorbell app keeps alerting me about a suspicious man watering my
> plants at dawn in my dressing gown.

## How it works

`main.py` holds the line in an `ENTRY` constant, checks that it is a
single line of 1 to 200 characters and not only whitespace, creates
`/output` if needed, and writes the line as UTF-8 to
`/output/entry.txt`.

Run it with:

```bash
python3 -P -s main.py
```

## License

MIT
