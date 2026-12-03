import sys
def run_code():
    inp = sys.stdin.read().split()
    grid = [int(''.join(['1' if c == '#' else '0' for c in line]), 2) for line in inp]
    m, n = len(grid), len(inp[0])

    ans = 0
    for row in range(m):
        for dist in range(1, m):
            if row + dist >= min(m, n):
                continue

            a = grid[row] & grid[row + dist]
            ans += (a & (a << dist)).bit_count()

    print(ans)

run_code()