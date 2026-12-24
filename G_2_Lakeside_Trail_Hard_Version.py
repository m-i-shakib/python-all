import sys
input = sys.stdin.readline
t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    h = list(map(int, input().split()))
    p = h.index(max(h))
    h = h[p:] + h[:p]
    high = 0
    for i in range(n - 1):
        d = abs(h[i] - h[i + 1])
        if d > high:
            high = d
    d = abs(h[n - 1] - h[0])
    if d > high:
        high = d
    def check(d):
        left = [0] * n
        left[0] = h[0]
        cur = h[0]
        for i in range(1, n):
            cur -= d
            if cur < h[i]:
                cur = h[i]
            left[i] = cur
        cur = h[0]
        soil = 0
        for i in range(n - 1, 0, -1):
            cur -= d
            if cur < h[i]:
                cur = h[i]
            need = left[i]
            if cur > need:
                need = cur
            soil += need - h[i]
            if soil > k:
                return False
        return True
    low = 0
    while low < high:
        mid = (low + high) // 2
        if check(mid):
            high = mid
        else:
            low = mid + 1
    print(low)
