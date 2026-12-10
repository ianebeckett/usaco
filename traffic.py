import sys

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="traffic"):
    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

class Segment():
    def __init__(self, ramp, lo, hi):
        self.ramp = ramp
        self.lo = lo
        self.hi = hi


def solve():
    n = int(input())
    segments = []
    for _ in range(n):
        line = input().split()
        s = Segment(line[0], int(line[1]), int(line[2]))
        segments.append(s)

    def process_segment_forward(i, lo, hi):
        if segments[i].ramp == "none":
            lo = max(lo, segments[i].lo)
            hi = min(hi, segments[i].hi)
        if segments[i].ramp == "off":
            lo -= segments[i].hi
            hi -= segments[i].lo
        return lo, hi

    lo, hi = 0, INF
    for i in range(len(segments)):
        lo, hi = process_segment_forward(i, lo, hi)
    after_n = [lo, hi]

    def process_segment_backward(i, lo, hi):
        if segments[i].ramp == "none":
            lo = max(lo, segments[i].lo)
            hi = min(hi, segments[i].hi)
        if segments[i].ramp == "on":
            lo -= segments[i].hi
            hi -= segments[i].lo
        return lo, hi

    lo, hi = 0, INF
    for i in range(len(segments)-1, -1, -1):
        lo, hi = process_segment_backward(i, lo, hi)
    before_1 = [lo, hi]

    print(before_1[0], before_1[1])
    print(after_n[0], after_n[1])


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
