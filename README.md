# sieve-of-atkin

The Sieve of Atkin - built entirely from scratch - generates every
prime number up to a limit using a modern (1999) algorithm quite
different in spirit from the classical Sieve of Eratosthenes: it
flips candidacy bits based on three specific quadratic-form
conditions over all `(x, y)` pairs, then does a final pass removing
multiples of squares, rather than iteratively crossing out
multiples of each found prime.

## Decisions worth knowing

- **A candidate is flipped (toggled), never set to `True`
  outright**: the algorithm's correctness depends on *counting how
  many ways* a number arises from its matching quadratic form - a
  number is only provisionally prime if covered by an *odd* number
  of qualifying pairs. Setting the flag on the first match would
  collapse "odd count" and "even count" into the same result,
  losing exactly the information the math relies on.
- **Three separate quadratic forms** (`4x^2+y^2`, `3x^2+y^2`,
  `3x^2-y^2`), each gated by a different residue of `n mod 60`:
  these come from three genuinely different number-theoretic
  results about which residues a prime can fall into under each
  form, not three ways of writing the same check.
- **2, 3, and 5 are hard-coded**, bypassing the quadratic-form logic
  entirely: they're the prime factors of 60 itself, genuine special
  cases the algorithm's modulo-60 framework was never meant to
  classify, exactly as in the algorithm's original description.

## Usage

```python
from sieve_of_atkin import sieve_of_atkin

sieve_of_atkin(100)  # [2, 3, 5, 7, 11, ..., 97]
```

## Tests

`pytest` (5 tests) plus an end-to-end demo comparing against trial
division up to 50,000.

- `test_matches_an_independent_trial_division_reference_across_many_limits`
  is the strongest available correctness check: cross-checked
  against a slow but obviously-correct independent implementation
  (simple trial division) across a spread of limits.

## Known limitations

- Memory use is `O(limit)` (one boolean per candidate number), so
  very large limits (billions) would need a segmented variant; this
  implementation targets the limits typical of everyday use.
- Not necessarily faster than a well-written Sieve of Eratosthenes
  in plain Python - the Sieve of Atkin's asymptotic advantage shows
  up at very large limits and in low-level languages where its
  extra arithmetic per step is cheap relative to array access.
