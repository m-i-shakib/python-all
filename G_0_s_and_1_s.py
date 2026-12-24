import sys

MOD = 998244353


def solve():
    input = sys.stdin.readline

    t = int(input())

    for _ in range(t):
        n = int(input())

        adj = [[] for _ in range(n)]

        for _ in range(n - 1):
            u, v = map(int, input().split())
            u -= 1
            v -= 1
            adj[u].append(v)
            adj[v].append(u)

        x = [int(c) for c in input().strip()]
        y = [int(c) for c in input().strip()]

        parent = [-1] * n
        parent[0] = 0

        order = [0]
        levels = []

        left = 0

        while left < len(order):
            right = len(order)
            levels.append((left, right))

            for i in range(left, right):
                v = order[i]

                for u in adj[v]:
                    if u != parent[v]:
                        parent[u] = v
                        order.append(u)

            left = right

        cmp = [0] * n
        cmp[0] = -1

        prev_bit = x[0] ^ y[0]

        ans = prev_bit
        power = 2

        possible = True

        for d in range(1, len(levels)):
            prefix = 1 - prev_bit
            required = -1

            l, r = levels[d]

            for i in range(l, r):
                v = order[i]
                p = parent[v]

                if x[p] < prefix:
                    c = -1
                elif x[p] > prefix:
                    c = 1
                else:
                    c = cmp[p]

                cmp[v] = c

                carry = 1 if c >= 0 else 0

                bit = (x[v] ^ y[v]) ^ carry

                if required == -1:
                    required = bit
                elif required != bit:
                    possible = False
                    break

            if not possible:
                break

            prev_bit = required

            ans = (ans + required * power) % MOD

            power = (power * 2) % MOD

        if possible:
            print(ans)
        else:
            print(-1)


if __name__ == "__main__":
    solve()
