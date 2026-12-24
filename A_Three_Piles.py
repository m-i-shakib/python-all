t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    if a + 1 == b and b + 1 == c:
        print("YES")
    else:
        print("NO")
