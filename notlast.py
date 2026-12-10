import sys
from collections import defaultdict

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="notlast"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass


def solve():
    names = {"Bessie", "Elsie", "Daisy", "Gertie", "Annabelle", "Maggie", "Henrietta"}
    total_milk = defaultdict(int)
    N = int(input())
    for _ in range(N):
        line = input().split()
        name = line[0]
        milk = int(line[1])
        total_milk[name] += milk

    least_milk = INF
    for name in names:
        milk = total_milk[name]
        least_milk = min(least_milk, milk)

    for name, milk in total_milk.items():
        if total_milk[name] == least_milk:
            total_milk[name] = INF

    second_least_milk = INF
    name_of_second_least_milker = "Tie"
    for name in names:
        milk = total_milk[name]
        if milk < second_least_milk:
            second_least_milk = milk
            name_of_second_least_milker = name
    
    for name, milk in total_milk.items():
        if milk == second_least_milk and name != name_of_second_least_milker:
            print("Tie")
            return 

    print(name_of_second_least_milker)

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
