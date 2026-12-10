from typing import List, Set, Tuple
INF = 10**18


def reflect(quadrant: List[str]) -> List[str]:
    reflected = []
    for r in range(len(quadrant)):
        row = list(quadrant[r])
        reverse = row[::-1]
        row.extend(reverse)
        reflected.append(''.join(row))
    reflected.extend(reversed(reflected))
    # for row in reflected:
    #     print(row)
    # print()
    return reflected


def num_diff(canvas: List[str], symmetrical: List[str]) -> int:
    num = 0
    for r in range(len(canvas)):
        for c in range(len(canvas[0])):
            if canvas[r][c] != symmetrical[r][c]:
                num += 1
    return num


def create_diff_list(canvas: List[str], symmetrical: List[str]) -> Set[Tuple[int, int]]:
    diff = set()
    for r in range(len(canvas)):
        for c in range(len(canvas[0])):
            if canvas[r][c] != symmetrical[r][c]:
                diff.add((r, c))
    return diff

def update(canvas, r, c):
    text = canvas[r]
    text_list = list(text)
    text_list[c] = "#" if text_list[c] == "." else "."
    text = "".join(text_list)
    return text

def solve():
    N, U = list(map(int, input().split()))
    canvas = [input() for _ in range(N)]
    mid = N // 2 
    quadrants = [
            [ canvas[r][0:mid] for r in range(mid) ],
            [ canvas[r][mid:N] for r in range(mid) ],
            [ canvas[r][0:mid] for r in range(mid, N) ],
            [ canvas[r][mid:N] for r in range(mid, N) ],
        ]

    min_diff = INF
    closest_symmetrical: List[str] = []
    diff = set()
    for quadrant in quadrants:
        # print("reflection of")
        # for row in quadrant:
        #     print(row)
        # print()
        symmetrical = reflect(quadrant)
        curr_diff = num_diff(symmetrical, canvas)
        if curr_diff < min_diff:
            min_diff = curr_diff
            closest_symmetrical = symmetrical

    diff = create_diff_list(canvas, closest_symmetrical)
    print(len(diff))

    for _ in range(U):
        r, c = list(map(int, input().split()))
        r -= 1
        c -= 1
        if (r,c) not in diff:
            diff.add((r, c))
        else:
            diff.remove((r, c))
        canvas[r] = update(canvas, r, c)
        print(len(diff))


def main():
    solve()


if __name__ == "__main__":
    main()
