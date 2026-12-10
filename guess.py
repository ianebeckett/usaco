import sys
from collections import Counter

def set_io(file_name="guess"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def solve():
    n = int(input())
    animal_traits = {}
    for _ in range(n):
        animal, _, *traits = input().split()
        animal_traits[animal] = traits

    # count how many animals have each trait
    trait_count = Counter(
        trait
        for traits in animal_traits.values()
        for trait in traits
    )

    # count non-unique traits for each animal
    animal_num_overalapping_traits = {
        sum(
            1
            if trait_count[trait] > 1
            else 0
            for trait in animal_traits[animal]
        )
        for animal in animal_traits.keys()
    }

    max_guesses = 1 + max(animal_num_overalapping_traits)
    print(max_guesses)

def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
