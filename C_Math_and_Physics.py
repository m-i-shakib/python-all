t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    total = sum(a)

    if any(x > 1 for x in a[1:-1]):
        print(total - 1)

    elif a[0] > 1 or a[-1] > 1:
        print(total - n + 1)

    else:
        print(-1)
