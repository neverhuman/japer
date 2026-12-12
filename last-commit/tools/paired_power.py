"""Exact unconditional power under the proposed independent-pair alternative."""
from scipy.stats import binom


def power(n, better=.15, worse=.10, alpha=.05):
    discord = better + worse
    p = better / discord
    total = 0.
    for d in range(1, n+1):
        k = int(binom.ppf(alpha/2, d, .5))
        if binom.cdf(k, d, .5) > alpha/2:
            k -= 1
        total += binom.pmf(d, n, discord) * (binom.cdf(k, d, p) + binom.sf(d-k-1, d, p))
    return total


if __name__ == "__main__":
    print(power(1200))
