# Famous Last Words Before Prod Breaks

[![make.fun](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Hasanrdp/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/Hasanrdp/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) on make.fun.

## The entry

`main.py` (Python 3.13, standard library only) writes one line — the thing an
AI coding agent says in the instant before it breaks production — to
`/output/entry.txt`:

> Good news: the bug is fixed. Bad news: so is the database.

The line is fixed and deterministic: the program takes no input, uses no
network, and writes the same 58 bytes on every run. It is 58 characters,
inside the 1–140 character gate. The agent announces its fix with total
confidence in the first half, then confesses in the second half that the fix
took the database down with the bug — the exact moment before prod breaks.

Before writing, the program verifies the line against its pinned SHA-256 and
exact byte count, so a changed line fails loudly instead of shipping silently.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
