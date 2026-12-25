"""The Sieve of Atkin - built from scratch - generates every prime
number up to a limit using a modern (1999) algorithm quite
different in spirit from the classical Sieve of Eratosthenes: it
flips candidacy bits based on three specific quadratic-form
conditions over all `(x, y)` pairs, then does a final pass removing
multiples of squares, rather than iteratively crossing out multiples
of each found prime.

## Why a candidate number is flipped (toggled) by a matching
`(x, y)` pair instead of being set to `True` outright

A single integer `n` can satisfy the same quadratic-form condition
for *multiple* different `(x, y)` pairs, and the correctness of the
Sieve of Atkin specifically depends on *counting how many ways* `n`
arises that way, not merely whether at least one way exists: a
candidate is only provisionally prime if it is covered by an *odd*
number of qualifying `(x, y)` pairs under its matching condition.
Setting the flag to `True` on the first match and leaving it there
would collapse "covered an odd number of times" and "covered an
even number of times" into the same outcome, losing exactly the
information the algorithm's mathematics relies on - toggling
(`^= True`, i.e. flipping) is what preserves the parity of the match
count.

## Why there are three separate quadratic-form conditions
(`4x^2+y^2`, `3x^2+y^2`, `3x^2-y^2`) rather than one, each gated by
a different residue of `n modulo 60`

Atkin and Bernstein's proof that this method correctly identifies
primes rests on separate number-theoretic results about which
residues modulo 60 a prime can fall into depending on which of
three specific quadratic forms represents it - these are three
genuinely different theorems about three different families of
numbers, not three ways of writing the same check. Applying all
three conditions, each restricted to exactly the residues modulo 60
its own theorem covers, is what the sieve's correctness proof
actually requires; using only one form, or applying a form outside
its proven residue classes, would silently miss primes or flag
composites.

## Why 2, 3, and 5 are hard-coded as primes directly in the output,
bypassing the sieve's own quadratic-form logic entirely

The sieve's quadratic-form conditions and the subsequent
square-multiple elimination pass are proven correct specifically
for the primes that arise from them under modulo-60 residue
classes - but 2, 3, and 5 (the prime factors of 60 itself) sit
outside that framework as genuine special cases the algorithm's own
mathematics does not cover. Treating them as hard-coded constants,
exactly as the algorithm's original description does, avoids
building special-case branches into the general sieving logic for
values the general logic was never meant to classify correctly in
the first place.
"""

from __future__ import annotations

__all__ = ["sieve_of_atkin"]


def sieve_of_atkin(limit):
    """Returns a sorted list of every prime number <= `limit`."""
    if limit < 2:
        return []

    is_prime = [False] * (limit + 1)
    sqrt_limit = int(limit ** 0.5) + 1

    for x in range(1, sqrt_limit + 1):
        for y in range(1, sqrt_limit + 1):
            n = 4 * x * x + y * y
            if n <= limit and n % 12 in (1, 5):
                is_prime[n] ^= True

            n = 3 * x * x + y * y
            if n <= limit and n % 12 == 7:
                is_prime[n] ^= True

            n = 3 * x * x - y * y
            if x > y and n <= limit and n % 12 == 11:
                is_prime[n] ^= True

    for n in range(5, sqrt_limit + 1):
        if is_prime[n]:
            step = n * n
            for multiple in range(step, limit + 1, step):
                is_prime[multiple] = False

    primes = [p for p in (2, 3, 5) if p <= limit]
    primes.extend(n for n in range(6, limit + 1) if is_prime[n])
    return primes
