import sys
from itertools import accumulate

MOD = 998244353


def solve(n, m):
    dp = [0] * (m + 1)
    dp[0] = 1

    ans = dp[m]

    for _ in range(n - 1):
        pref = list(accumulate(dp, initial=0))

        dp = [(pref[s + 1] - pref[s // 2]) % MOD for s in range(m + 1)]

        ans += dp[m]
        if ans >= MOD:
            ans -= MOD

    return ans


def main():
    input = sys.stdin.readline

    t = int(input())

    for _ in range(t):
        n, m = map(int, input().split())
        print(solve(n, m))


if __name__ == "__main__":
    main()
