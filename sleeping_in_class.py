import sys

# Increase recursion depth for deep DFS
sys.setrecursionlimit(2000)

def set_io(file_name=""):
    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")
    pass


def combine(a, i):
    res = []
    for j in range(i):
        res.append(a[j])
    res.append(a[i] + a[i+1])
    for j in range(i+2, len(a)):
        res.append(a[j])
    return res

        
def is_all_equal(a):
    for i in range(len(a)):
        if i > 0 and a[i] != a[i-1]:
            return False
    return True


def mods(a, steps):
    if is_all_equal(a): return steps
    subproblems = [ mods(combine(a, i), steps + 1) for i in range(len(a)-1) ]
    return min(subproblems)


def solve():
    N = int(input())
    a = list(map(int, input().split()))
    print(mods(a, 0))


def main():
    set_io()
    T = int(input())
    for _ in range(T):
        solve()


if __name__ == "__main__":
    main()
