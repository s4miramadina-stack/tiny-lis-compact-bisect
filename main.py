import os
import bisect
for n in os.listdir('/input'):
    f = open('/input/' + n)
    next(f)
    for _ in f:
        a = []
        for x in map(int, next(f).split()):
            i = bisect.bisect(a, x - 1)
            a[i:i + 1] = [x]
        print(len(a), file=open('/output/' + n[:-2] + 'out', 'a'))
