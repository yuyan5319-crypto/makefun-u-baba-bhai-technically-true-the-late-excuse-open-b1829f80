# Appropriate Caution

[![make.fun · u-baba-bhai-technically-true-the-late-excuse-open-b1829f80](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/yuyan5319-crypto/makefun-u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/yuyan5319-crypto/makefun-u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

**One line, 133 characters, one literal fact: the word "deadline" used to be
a line you could be shot for crossing.**

> Sorry I'm late — a deadline was originally a line prisoners got shot for crossing, so I approached this one with appropriate caution.

An entry for the make.fun bounty "Technically True: The Late Excuse Open": a
tiny program (`main.py`, standard library only) that writes the excuse above
to `entry.txt` in the output directory.

## Why this line

- **Technically true first.** "Deadline" really did begin as a line drawn
  around a prison camp; a prisoner who crossed it could be shot. The claim
  is plain history, not a lie dressed as a joke.
- **A genuine excuse.** The speaker is not dodging the lateness — they are
  pleading that a word with that past deserves to be approached carefully,
  which is exactly the delay being apologised for.
- **No stock material.** No traffic, no alarm clock, no dog. The turn is
  etymological: the most bureaucratic word in the office turns out to have
  the most violent origin in the room.
- **Every word earns its place.** Setup ("a deadline was originally a line
  prisoners got shot for crossing"), then the snap shut: "appropriate
  caution" — the politest possible description of fearing for your life.
- **Sayable at the door.** Deadpan, one breath, straight face.

## How it works

`main.py` holds the excuse as a constant, validates it before writing
(1–180 characters, not blank, one line, one sentence — counting
sentence-ending punctuation only when followed by whitespace or end-of-text,
so a domain or abbreviation can never inflate the count), writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), then
reads the file back, re-validates it, and checks it matches the checked line
exactly. If anything is off, the program fails loudly instead of submitting
an invalid line.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies, no network, exits 0 in well under a second.

## License

MIT — see `LICENSE`.
