from collections import Counter

t = int(input())

for _ in range(t):
    n, m = map(int, input().split())

    p = input().strip()
    q = input().strip()

    if Counter(p) == Counter(q) + Counter("six"):
        print("YES")
    else:
        print("NO")
