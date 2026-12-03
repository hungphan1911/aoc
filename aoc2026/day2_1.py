s = input().strip()
constant = "roygbv"
pos = {c: i for i, c in enumerate(constant)}

total = 0
start = 0
for c in s:
    pos_c = pos[c]
    if pos_c > start:
        dist = pos_c - start
    else:
        dist = len(constant) - (start - pos_c)
    total += dist
    start = (start + dist) % len(constant)

print(total)
