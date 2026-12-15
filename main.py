import os
from math import gcd

# Sieve: small primes <= 1000 for trial division.
_s = bytearray(b"\x01") * 1001
_s[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _s[_i]:
        _s[_i * _i:: _i] = b"\x00" * ((1000 - _i * _i) // _i + 1)
SMALL = [i for i in range(1001) if _s[i]]
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # det. < 2^64
CACHE = {}


def is_prime(n):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d & 1 == 0:
        d >>= 1
        s += 1
    for a in BASES:
        a %= n
        if not a:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Pollard-Brent, batched gcd (128), deterministic seed from n."""
    if n % 2 == 0:
        return 2
    state = (n ^ 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    while True:  # retry with next deterministic polynomial if g == n
        # splitmix64 stream seeded by n: fully reproducible across runs
        vals = []
        for _ in range(2):
            state = (state + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
            z = state
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
            vals.append(z ^ (z >> 31))
        y, c = vals[0] % n, vals[1] % (n - 3) + 1
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:  # backtrack one step at a time inside last batch
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def sigma(n):
    hit = CACHE.get(n)
    if hit is not None:
        return hit
    if n <= 1:
        CACHE[n] = 1
        return 1
    fac, m = {}, n
    for p in SMALL:
        if p * p > m:
            break
        while m % p == 0:
            fac[p] = fac.get(p, 0) + 1
            m //= p
        if m == 1:
            break
    stack = [m] if m > 1 else []
    while stack:
        x = stack.pop()
        if is_prime(x):
            fac[x] = fac.get(x, 0) + 1
        else:
            d = rho(x)
            stack += (d, x // d)
    out = 1
    for p, e in fac.items():
        out *= (pow(p, e + 1) - 1) // (p - 1)
    CACHE[n] = out
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(f for f in os.listdir(in_dir) if f.endswith(".in")):
        with open(os.path.join(in_dir, name)) as fh:
            toks = fh.read().split()
        cnt = int(toks[0]) if toks else 0
        vals = [int(t) for t in toks[1:1 + cnt]] if cnt > 0 else []
        body = "".join(f"{sigma(v)}\n" for v in vals)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(body)


if __name__ == "__main__":
    main()
