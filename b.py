def solve():
    t = int(input())
    for _ in range(t):
        n = int(input())
        weights = list(map(int, input().split()))

        max_diff = 0
        for k in range(1, n+1):
            if not (n % k == 0): continue
            trucks = [0 for truck in range(n//k)]
            for i in range(n):
                trucks[i//k] += weights[i]
            max_diff = max(max_diff, max(trucks) - min(trucks))
        print(max_diff)


def main():
    solve()


if __name__ == "__main__":
    main()
