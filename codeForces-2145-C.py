import sys

input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input().strip())
    s = input().strip()

    ca = s.count('a')
    cb = n - ca

    if ca == cb:
        print(0)
        continue
    if ca == 0 or cb == 0:
        print(-1)
        continue

    diff = ca - cb  # target removed_a - removed_b

    # prefix sums: a -> +1, b -> -1
    pref = 0
    first_index = {0: 0}  # prefix value -> earliest index (pref at position i, 0-based)
    min_len = n  # worst case remove whole string

    for i, ch in enumerate(s, start=1):  # i is prefix length (1..n)
        if ch == 'a':
            pref += 1
        else:
            pref -= 1

        want = pref - diff
        if want in first_index:
            length = i - first_index[want]
            if length < min_len:
                min_len = length

        # store earliest occurrence only
        if pref not in first_index:
            first_index[pref] = i

    # If the minimum removal is the whole string, output -1 per statement
    if min_len == n:
        print(-1)
    else:
        print(min_len)
