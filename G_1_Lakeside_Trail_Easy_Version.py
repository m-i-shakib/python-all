t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    h = list(map(int, input().split()))
    def check(mid):
        a = h * 3
        need = [0] * (3 * n)
        mx = -(10**18)
        for i in range(3 * n):
            mx = max(a[i], mx - mid)
            need[i] = mx
        mx = -(10**18)
        for i in range(3 * n - 1, -1, -1):
            mx = max(a[i], mx - mid)
            if n <= i < 2 * n:
                need[i] = max(need[i], mx)
        soil = 0
        for i in range(n):
            soil += need[n + i] - h[i]
            if soil > k:
                return False
        return True
    low = 0
    high = max(h) - min(h)
    while low < high:
        mid = (low + high) // 2
        if check(mid):
            high = mid
        else:
            low = mid + 1
    print(low)
