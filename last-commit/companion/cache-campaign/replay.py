"""Compare eviction policies on fixed synthetic request traces with a sealed final score."""
from collections import OrderedDict
from random import Random


def traffic(seed, hot_share, requests=2000):
    rng = Random(seed)
    return tuple(rng.randrange(8) if rng.random() < hot_share else rng.randrange(8, 128)
                 for _ in range(requests))


def misses(requests, keep_hits):
    """Refresh recency on a hit only for keys in the candidate's priority set."""
    cache = OrderedDict()
    count = 0
    for key in requests:
        if key in cache:
            if key in keep_hits:
                cache.move_to_end(key)
        else:
            count += 1
            if len(cache) == 16:
                cache.popitem(last=False)
            cache[key] = None
    return count


def campaign():
    development = traffic(7, 0.8)
    sealed = traffic(31, 0.4)
    ranked = sorted(range(128), key=lambda key: (-development.count(key), key))
    random_order = list(range(128))
    Random(13).shuffle(random_order)
    for name, order in (("frequency search", ranked), ("random control", random_order)):
        # Same number of candidates in both arms. Break ties in favor of the smaller set.
        candidates = [frozenset(order[:size]) for size in (1, 2, 4, 8, 16, 32)]
        best = min(candidates, key=lambda keys: (misses(development, keys), len(keys)))
        print(name, len(best), misses(development, best), misses(sealed, best), sep=" | ")
    for name, keys in (("FIFO", frozenset()), ("LRU", frozenset(range(128)))):
        print(name, len(keys), misses(development, keys), misses(sealed, keys), sep=" | ")


if __name__ == "__main__":
    campaign()
