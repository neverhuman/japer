"""Exploratory stress test of V4's frozen policy, independent of the registration."""
import csv
from pathlib import Path
from random import Random
from statistics import mean, stdev
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'companion/cache-campaign'))
from trials import traffic, misses, reference


def select():
    dev = traffic(7, .8)
    ranked = sorted(range(128), key=lambda k: (-dev.count(k), k))
    shuffled = list(range(128))
    Random(13).shuffle(shuffled)
    def choose(order):
        return min((frozenset(order[:n]) for n in (1,2,4,8,16,32)),
                   key=lambda keys: (misses(dev, keys), len(keys)))
    return choose(ranked), choose(shuffled), frozenset(range(128))


def counts(stream, policies):
    values = [reference(stream, k) for k in policies]
    assert values == [misses(stream, k) for k in policies]
    return values


if __name__ == '__main__':
    policies = select()
    assert counts(traffic(31,.4), policies) == [1390,1437,1404]
    print('Priority keys', sorted(policies[0]))
    with (HERE / 'traffic.csv').open('w',newline='') as out:
        w = csv.writer(out,lineterminator='\n')
        w.writerow(['hot_share','key_offset','seed','priority','random','lru'])
        for share,shift in ((.8,0),(.4,0),(.2,0),(.4,64),(.8,64)):
            diffs, random_diffs = [], []
            for seed in range(1000,1500):
                stream = tuple((k+shift)%128 for k in traffic(seed,share))
                p,r,l = counts(stream, policies)
                if shift:
                    original = traffic(seed,share)
                    renamed = {(k+shift)%128 for k in policies[0]}
                    assert l == reference(original,policies[2])
                    assert reference(stream,renamed) == reference(original,policies[0])
                w.writerow([share,shift,seed,p,r,l])
                diffs.append(l-p)
                random_diffs.append(r-p)
            print(share, shift, 'vs LRU mean saved, MCSE, W/T/L, vs random mean saved',
                  mean(diffs), round(stdev(diffs)/len(diffs)**.5,3),
                  sum(d>0 for d in diffs), diffs.count(0), sum(d<0 for d in diffs),
                  mean(random_diffs))
