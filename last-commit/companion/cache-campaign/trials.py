"""Fixed win, null and deliberately broken development metric."""
from random import Random
from replay import traffic, misses


def reference(stream, priority):
    # Separate list implementation of the eviction contract.
    queue = []
    reads = 0
    for key in stream:
        if key not in queue:
            reads += 1
            queue.append(key)
            queue = queue[-16:]
        elif key in priority:
            queue.remove(key)
            queue.append(key)
    return reads


def trial(mode):
    dev, test = traffic(7, .8), traffic(31, .4)
    if mode == "null":
        dev, test = tuple(range(2000)), tuple(range(2000, 4000))
    ranked = sorted(range(128), key=lambda k: (-dev.count(k), k))
    control = list(range(128))
    Random(13).shuffle(control)
    results = []
    for order in (ranked, control):
        def evaluate(size):
            policy = frozenset(order[:size])
            observed = misses(dev, policy)
            # Fault injection: count hits as though they were reads.
            score = len(dev) - observed if mode == "fault" else observed
            return score, size
        score, size = min(map(evaluate, (1, 2, 4, 8, 16, 32)))
        selected = frozenset(order[:size])
        actual = reference(dev, selected)
        results.append((size, score, actual, reference(test, selected) if actual == score else None))
    return results, reference(test, set(test))


if __name__ == "__main__":
    for name in ("win", "null", "fault"):
        print(name, trial(name))
