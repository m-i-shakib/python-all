t = int(input())
l = "abcdefghijklmnopqrstuvwxyz"
for _ in range(t):
    n = int(input())
    s = input()
    ans = 0
    for x in range(25, 0, -1):
        ch = l[x]
        p = l[x - 1]
        for i in range(n // 2):
            if s[i] != s[n - 1 - i]:
                if s[i] == ch or s[n - 1 - i] == ch:
                    s = s.replace(ch, p)
                    ans += 1
                    break
    print(ans)
