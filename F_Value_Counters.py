t = int(input())
for _ in range(t):
    n = int(input())
    b = list(map(int, input().split()))
    p = [0] * n
    o = True
    for i in range(n):
        po = b[i] + n - i - 1
        if po < 0 or po >= n or p[po] != 0:
            o = False
            break
        p[po] = i + 1
    if o:
        print(*p)
    else:
        print(-1)
