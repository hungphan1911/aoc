from collections import Counter
import math
import sys

frq = Counter(list(map(int, sys.stdin.read().split())))
print(math.prod([c[0] for c in frq.most_common()[-3:]]))