import os
import bisect
for n in os.listdir('/input'):
    f = open('/input/' + n)
    next(f)
    for _ in f:
        d = []
        for x in map(int, next(f).split()):
            i = bisect.bisect(d, x - 1)
            d[i:i + 1] = [x]
        print(len(d), file=open('/output/' + n[:-2] + 'out', 'a'))
