# divisor-sum-128-solver

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/GBNK619/divisor-sum-128-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/GBNK619/divisor-sum-128-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Exact divisor sums σ(X) for up to 128 integers per file, each up to 2^62 − 1, in pure Python. Small factors are stripped by trial division with sieved primes up to 1000, primality is decided by deterministic Miller–Rabin for 64-bit inputs, and the remaining hard composites are split with Pollard–Brent rho using batched gcd and a fully deterministic polynomial sequence seeded from the number itself. σ is then computed exactly from the prime factorisation exponents, with a cache so duplicate values cost nothing. It reads every `*.in` file from `MAKEFUN_INPUT_DIR` (default `/input`) in name order and writes the matching `<id>.out` files to `MAKEFUN_OUTPUT_DIR` (default `/output`), one exact decimal answer per line.

## Run it

```sh
python3 main.py
```

Set `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` to point at other directories; each input file starts with N followed by N integers, and each output file holds N lines with the divisor sum of each integer.

---
<sub>Entered on [make.fun](https://make.fun/?ref=7f0qee22&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
