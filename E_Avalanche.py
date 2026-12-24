t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    p = [0] * (n + 1)
    ans = 0
    for i in range(1, n + 1):
        p[i] = 1 ^ p[max(0, i - k - 1)]
        w = p[i] ^ p[i - 1]
        ans ^= (a[i - 1] & 1) & w
    if ans:
        print("Alice")
    else:
        print("Bob")
