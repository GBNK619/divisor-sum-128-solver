# Strategy

Goal: exact σ(X) (sum of all positive divisors) for up to 128 values of X up
to 2^62 − 1 per file, inside 0.75 s per case including Python startup, with a
small compressed program size as the tie-break. So the code stays compact but
readable, uses only the standard library, and spends its budget on the few
genuinely hard numbers.

## Pipeline per number

1. **Cache first.** A dict keyed by X makes duplicates free and also absorbs
   repeated values across files in the same run.
2. **Trial division by sieved primes ≤ 1000.** A tiny bytearray sieve at
   import time yields 168 primes. Stripping these factors (with exponents)
   disposes of most easy inputs outright and guarantees whatever remains has
   no small factor, which keeps the later stages honest and fast.
3. **Deterministic Miller–Rabin for < 2^64.** After a quick check against the
   first twelve primes, the proven seven-base set
   (2, 325, 9375, 28178, 450775, 9780504, 1795265022) decides primality
   exactly for every input in range — no probabilistic doubt, and Python's
   built-in modular `pow` makes each base a fast C-level exponentiation.
   Prime inputs (and prime remainders) finish here.
4. **Pollard–Brent rho for the hard composites.** The worst cases are
   products of two primes above 2^28 (a handful per case) or above 2^24
   (about eleven); rho finds a factor p in roughly √p steps, i.e. tens of
   thousands of iterations worst case — trivial in aggregate. Brent's cycle
   search needs one polynomial evaluation per step instead of Floyd's three,
   and differences are accumulated into a running product so `gcd` runs only
   once per batch of 128 steps, removing the dominant per-step cost. If a
   batch overshoots (gcd = n), it backtracks step by step inside that batch;
   if that still yields n, it retries with the next polynomial.
5. **Deterministic polynomials.** Starting points and constants come from a
   splitmix64 stream seeded by n itself — no `random` module, no entropy
   source, identical behaviour on every run and machine, so timing and
   results are reproducible. The constant excludes the degenerate values
   0 and −2 (mod n).
6. **Recursive splitting, exact sigma.** Found factors go back on a stack
   until every piece is prime (this also handles prime powers and perfect
   squares, where rho returns the repeated prime and the exponent count
   absorbs it). With the full factorisation, σ is the exact integer product
   over primes of (p^(e+1) − 1)/(p − 1). X = 1 is handled defensively with
   σ = 1 even though the spec starts at 2.

## Why this fits the budget

Python startup plus the sieve is a few milliseconds. Easy numbers die in
trial division or a single Miller–Rabin pass. The expensive path — Brent rho
on ~16 semiprimes with large factors — is on the order of a few hundred
thousand modular multiplications total, with gcd amortised 128:1, leaving
most of the 0.75 s unused. I/O is a single read per file, whitespace-split
parsing, and one joined write per output file, processing every `*.in` in
sorted name order from `MAKEFUN_INPUT_DIR` (default `/input`) to the matching
`<id>.out` in `MAKEFUN_OUTPUT_DIR` (default `/output`).

Validation: grade-local 4/4 cases, p2-full output byte-identical to reference.
