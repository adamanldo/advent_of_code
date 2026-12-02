from collections import Counter
import math

data = open("input/1").read().splitlines()
ids = [int(i) for i in data]

def part1():
    c = Counter(ids)
    return math.prod([k for k, _ in c.most_common(3)])

def part2():
    c = Counter(ids)
    return math.prod([k for k, _ in c.most_common()[:-4:-1]])

def main():
    print("Part 1:", part1())
    print("Part 2:", part2())

if __name__ == "__main__":
    main()
