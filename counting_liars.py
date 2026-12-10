INF = 10**18

n = int(input())
constraints = []
candidates = []
for _ in range(n):
    relation, candidate = input().split()
    candidates.append(int(candidate))
    constraints.append((relation, int(candidate)))

def satisfies(constraint, x):
    return x >= constraint[1] if constraint[0] == "G" else x <= constraint[1]

min_liars = INF
for x in candidates:
    constraints_not_met = list(filter(
        lambda constraint: not satisfies(constraint, x),
        constraints
    ))
    min_liars = min(min_liars, len(constraints_not_met))
print(min_liars)