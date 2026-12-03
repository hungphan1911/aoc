from collections import Counter
s = input().strip()
constant = "roygbv"
start = 0
pos = {c: i for i, c in enumerate(constant)}
frq = Counter(list(s))
s = ''.join(['r' * frq['r']] + ['v' * frq['v']] + ['b' * frq['b']] + ['g' * frq['g']] + ['y' * frq['y']] + ['o' * frq['o']])
total = 0

for c in s:
    pos_c = pos[c]
    if pos_c > start:
        dist = pos_c - start
    else:
        dist = len(constant) - (start - pos_c)
    total += dist
    start = (start + dist) % len(constant)

print(total)
