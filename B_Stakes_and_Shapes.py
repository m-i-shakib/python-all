t = int(input())

for _ in range(t):
    x, y, z = map(int, input().split())

    n = x + y + z

    if y >= z:
        print("R" * n)

    elif z >= x:
        print("S" * n)

    else:
        print("P" * n)
