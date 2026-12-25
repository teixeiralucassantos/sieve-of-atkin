from sieve_of_atkin import sieve_of_atkin


def _trial_division_primes(limit):
    primes = []
    for n in range(2, limit + 1):
        is_p = True
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                is_p = False
                break
        if is_p:
            primes.append(n)
    return primes


class TestSieveOfAtkin:
    def test_edge_cases_below_2_return_empty(self):
        assert sieve_of_atkin(0) == []
        assert sieve_of_atkin(1) == []

    def test_the_known_first_25_primes(self):
        known = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        assert sieve_of_atkin(100)[:25] == known

    def test_matches_an_independent_trial_division_reference_across_many_limits(self):
        """The strongest available correctness check: cross-checked
        against a slow but obviously-correct independent
        implementation (simple trial division) across a spread of
        limits, including small edge cases and a limit with
        thousands of primes."""
        for limit in [2, 3, 4, 5, 10, 30, 60, 100, 1000, 10000]:
            assert sieve_of_atkin(limit) == _trial_division_primes(limit), f"mismatch at limit={limit}"

    def test_the_well_known_prime_counting_value_pi_of_10000(self):
        assert len(sieve_of_atkin(10000)) == 1229

    def test_primes_are_returned_sorted_and_with_no_duplicates(self):
        primes = sieve_of_atkin(5000)
        assert primes == sorted(primes)
        assert len(primes) == len(set(primes))
