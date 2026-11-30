"""Variable-length markers for fixed-length non-overlapping codes.

Python 3.10+, standard library. All marker choices and code sizes are exact.
"""

import argparse
from collections import deque
from fractions import Fraction
from itertools import product
from math import e, factorial, log


def choose_digits(q, n):
    """Return k and the k radix-q digits choosing the possible return runs."""
    if q < 2 or n < 2:
        raise ValueError("expected at least two letters and length at least two")
    k, power = 0, 1
    while q * q * power <= n * (q - 1):
        k += 1
        power *= q
    if not k:
        raise ValueError("these parameters require n*(q-1) >= q**2")
    t = min(power - 1, q * power**2 // (n * (q - 1)))
    digits = [0] * k
    for index in range(k - 1, -1, -1):
        t, digits[index] = divmod(t, q)
    return tuple(digits)


def count(q, n, digits):
    """Count codewords with a marker 0^k b 0^j c, c in 1..d_j, at the start."""
    k = len(digits)
    if not k or not any(digits) or any(d < 0 or d >= q for d in digits):
        raise ValueError("expected a nonzero string of radix-q digits")
    patterns = [(k + j + 2, (q - 1) * d) for j, d in enumerate(digits) if d]
    if n < patterns[0][0]:
        return 0
    last = n - patterns[0][0]
    # At the end the oldest value required is A[n - max(pattern length) - k - 1].
    avoid = deque([1], maxlen=patterns[-1][0] + k + 2)
    for s in range(1, last + 1):
        extensions = q * avoid[-1]
        matched = sum(w * avoid[-length] for length, w in patterns if length <= s)
        avoid.append(extensions - matched)

    def a(s):
        return avoid[s - last - 1] if s >= 0 else 0

    return sum(w * (a(n - length) - a(n - length - 1)
                    - (q - 1) * a(n - length - k - 1))
               for length, w in patterns if length <= n)


def brute(q, n, digits):
    k = len(digits)
    markers = {(0,) * k + (b,) + (0,) * j + (c,)
               for j, d in enumerate(digits) for b in range(1, q) for c in range(1, d + 1)}
    prefixes = {h[:i] for h in markers for i in range(1, len(h))}
    for h in markers:
        for other in markers:
            assert not any(h[-i:] == other[:i] for i in range(1, min(len(h), len(other)) + 1)
                           if not (h == other and i == len(h)))
            if other != h:
                assert not any(h[i:i+len(other)] == other for i in range(len(h) - len(other) + 1))
    code = []
    for word in product(range(q), repeat=n):
        if not any(word[:len(h)] == h for h in markers):
            continue
        if any(word[i:i+len(h)] == h for h in markers for i in range(1, n - len(h) + 1)):
            continue
        if any(word[-len(part):] == part for part in prefixes):
            continue
        code.append(word)
    for length in range(1, n):
        assert {v[:length] for v in code}.isdisjoint({v[-length:] for v in code})
    assert len(code) == count(q, n, digits), (q, n, digits, len(code), count(q, n, digits))
    return len(code)


def automaton_check(q, n):
    """Independently track the longest suffix that is a proper marker prefix."""
    digits = choose_digits(q, n)
    k = len(digits)
    markers = {(0,) * k + (b,) + (0,) * j + (c,)
               for j, d in enumerate(digits) for b in range(1, q) for c in range(1, d + 1)}
    prefixes = {h[:i] for h in markers for i in range(len(h))}
    states = sorted(prefixes, key=lambda s: (len(s), s))
    index = {s: i for i, s in enumerate(states)}
    transitions = []
    for state in states:
        targets = []
        for letter in range(q):
            suffix = state + (letter,)
            while suffix not in prefixes and suffix not in markers:
                suffix = suffix[1:]
            if suffix not in markers:
                targets.append(index[suffix])
        transitions.append(targets)
    # After a complete marker no proper nonempty marker prefix is pending.
    counts = [1] + [0] * (len(states) - 1)
    multiplicity = {n - (k + j + 2): (q - 1) * d for j, d in enumerate(digits) if d}
    total = 0
    for length in range(max(multiplicity) + 1):
        total += counts[0] * multiplicity.get(length, 0)
        next_counts = [0] * len(states)
        for source, targets in enumerate(transitions):
            for target in targets:
                next_counts[target] += counts[source]
        counts = next_counts
    assert total == count(q, n, digits), (q, n)


def self_test():
    cases = words = 0
    for q, k, nmin, nmax in ((2, 1, 3, 8), (2, 2, 4, 12), (2, 3, 5, 13),
                             (3, 1, 3, 7), (3, 2, 4, 8), (4, 1, 3, 6)):
        for digits in product(range(q), repeat=k):
            if any(digits):
                for n in range(nmin, nmax + 1):
                    words += brute(q, n, digits)
                    cases += 1
    print(f"Literal overlap and cardinality checks passed for {cases} codes, {words} words.")
    samples = ((2, 64), (2, 181), (2, 724), (2, 1448), (3, 139), (4, 2048))
    for q, n in samples:
        automaton_check(q, n)
    print(f"Independent finite-automaton counts agreed at {len(samples)} parameter pairs.")


def show(q, n):
    digits = choose_digits(q, n)
    k = len(digits)
    size = count(q, n, digits)
    normalized = Fraction(n * size, q**n)
    a = Fraction(q-1, q)
    e_lower = sum(Fraction(1, factorial(i)) for i in range(16))
    digit_mass = sum(Fraction(d, q ** (j + 1)) for j, d in enumerate(digits))
    mean_length = sum(Fraction((k + j + 2) * d, q ** (j + 1))
                      for j, d in enumerate(digits)) / digit_mass
    guard_mass = Fraction(q - 1, q ** (k + 1))
    correction = a * (mean_length - Fraction(1, 2)) - Fraction(1, q) - n * guard_mass
    predicted = (float(a) + float(correction) / n) / e
    print(f"q={q}, n={n}, k={k}, digits={digits}")
    print(f"n |C| / q^n = {float(normalized):.12f}")
    print(f"second-order prediction = {predicted:.12f}")
    print(f"centered n-scale = {n * (e * float(normalized) - float(a)) - float(a)*log(n,q):.8f}")
    print(f"above (q-1)/(qe) by rigorous rational test: {e_lower * normalized > a}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("q", nargs="?", type=int)
    parser.add_argument("n", nargs="?", type=int)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.q is not None and args.n is not None:
        show(args.q, args.n)
    elif args.q is not None or args.n is not None or not args.self_test:
        parser.error("supply q and n, or --self-test")
