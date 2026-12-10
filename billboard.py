
import sys

sys.setrecursionlimit(2000)
INF = 10**18

def set_io(file_name="billboard"):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
        sys.stdout = open(f"{file_name}.out", "w")

    pass

class Rectangle:
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.width = abs(x2-x1)
        self.height = abs(y2-y1)
        self.area = self.width * self.height 

def covers_height(b1, b2):
    return b2.y1 <= b1.y1 and b1.y2 <= b2.y2

def covers_width(b1, b2):
    return b2.x1 <= b1.x1 and b1.x2 <= b2.x2

def height_intersect(b1, b2):
    return b1.height * (min(b1.x2, b2.x2) - max(b1.x1, b2.x1))
    
def width_intersect(b1, b2):
    return b1.width * (min(b1.y2, b2.y2) - max(b1.y1, b2.y1))

def intersection(b1, b2):
    if covers_height(b1, b2) and covers_width(b1, b2):
        return b1.area
        
    if covers_height(b1, b2):
        if b2.x1 <= b1.x1 or b2.x2 >= b1.x2:
            return height_intersect(b1, b2)
        return 0
        
    elif covers_width(b1, b2):
        if b2.y1 <= b1.y1 or b2.y2 >= b1.y2:
            return width_intersect(b1, b2)
        return 0
        
    else:
        return 0

def solve():
    b1 = Rectangle(*list(map(int, input().split())))
    b2 = Rectangle(*list(map(int, input().split())))
    print(b1.area - intersection(b1,b2))


def main():
    set_io()
    solve()


if __name__ == "__main__":
    main()
