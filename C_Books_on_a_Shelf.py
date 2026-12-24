t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()
    l = []
    r = []
    e = []
    for x in a:
        if not l or l[-1] != x:
            l.append(x)
        elif not r or r[-1] != x:
            r.append(x)
        else:
            e.append(x)
    ans = l + e + r[::-1]
    print(len(l) + len(r))
    print(*ans)
