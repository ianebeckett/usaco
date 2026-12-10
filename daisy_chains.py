n = int(input())
a = list(map(int, input().split()))
flowers_with_mean = 0
for i in range(n):
    for j in range(i+1, n+1):
        sub = a[i:j]
        if sum(sub) % len(sub):
            continue
        mean = sum(sub) // len(sub)
        if mean in sub:
            flowers_with_mean += 1
print(flowers_with_mean)