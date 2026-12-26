# One Percent, One Last Line

[![Bounty](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![Rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/walta-exchange/one-percent-last-line-20261226-akun1-v4/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![Reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

## The line

> At 1%, my final confession: airplane mode was the only vacation you ever gave me.

A dying phone gets one last line at 1% battery. It does not beg for a
charger. It confesses that airplane mode -- the brief silence when
nobody could reach it -- was the only vacation it ever got.

## How it runs

Run:

```sh
python3 main.py
```

The program validates that the line is between 1 and 159 characters
and not only whitespace, then writes it to `entry.txt` in the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable,
falling back to `/output` when that variable is unset. It uses only
the Python standard library and is fully deterministic: no network,
no randomness, no clock.

## License

MIT
