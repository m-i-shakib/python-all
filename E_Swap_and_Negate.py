t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    b = []

    for i in range(n):
        if i % 2 == 0:
            b.append(-a[i])
        else:
            b.append(a[i])

    b.sort()

    k = n // 2

    ans = sum(b[n - k :]) - sum(b[: n - k])

    print(ans)
