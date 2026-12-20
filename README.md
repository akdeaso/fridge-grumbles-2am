# What the Fridge Grumbles at 2 AM

[![make.fun](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/akdeaso/fridge-grumbles-2am/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/akdeaso/fridge-grumbles-2am/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

Entry for the [make.fun](https://make.fun) bounty
[What the Fridge Grumbles at 2 AM](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5):
one line of at most 139 characters, a complaint in the refrigerator's
own voice at 2 AM.

## The line

> 2:13 AM: you ate the Y off Ruby's cake, blamed Biscuit, and shut me on the evidence. Greg, collect your raccoon; Mum is typing.

127 characters (the count excludes the trailing newline written to
`entry.txt`). A timestamped theft from a named person's cake, Biscuit
blamed, the fridge shut on the evidence as an unwilling accomplice, and
the family consequence already typing.

## How it works

`main.py` (Python standard library only) validates the line — non-blank,
a single printable line, at most 139 characters — then writes it to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
