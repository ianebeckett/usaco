import sys
INF = 10**18

def set_io(file_name="traffic"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")


def process_fwd(ramp, lo, hi, sensor_lo, sensor_hi):
    if ramp == "none":
        lo = max(lo, sensor_lo)
        hi = min(hi, sensor_hi)
    elif ramp == "on":
        lo += sensor_lo
        hi += sensor_hi
    elif ramp == "off":
        lo = max(lo - sensor_hi, 0)
        hi = max(hi - sensor_lo, 0)
    return lo, hi


def process_rev(ramp, lo, hi, sensor_lo, sensor_hi):
    if ramp == "none":
        lo = max(lo, sensor_lo)
        hi = min(hi, sensor_hi)
    elif ramp == "on":
        lo = max(lo - sensor_hi, 0)
        hi = max(hi - sensor_lo, 0)
    elif ramp == "off":
        lo += sensor_lo
        hi += sensor_hi
    return lo, hi


def solve():
    n = int(input())
    sensors = [input().split() for sensor in range(n)]

    lo, hi = 0, INF
    for i in range(n-1, -1, -1):
        ramp = sensors[i][0]
        sensor_lo = int(sensors[i][1])
        sensor_hi = int(sensors[i][2])
        lo, hi = process_rev(ramp, lo, hi, sensor_lo, sensor_hi)
    print(f"{lo} {hi}")

    lo, hi = 0, INF
    for i in range(n):
        ramp = sensors[i][0]
        sensor_lo = int(sensors[i][1])
        sensor_hi = int(sensors[i][2])
        lo, hi = process_fwd(ramp, lo, hi, sensor_lo, sensor_hi)
    print(f"{lo} {hi}")



def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
