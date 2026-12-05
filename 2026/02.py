from collections import deque, Counter

program = open("input/2").readline()

distances = [6, 1, 2, 3, 4, 5]
pattern = deque(["r", "o", "y", "g", "b", "v"])
dmap = {}
for c in "roygbv":
    dmap[c] = dict(zip(pattern, distances))
    pattern.rotate(-1)

def part1():
    total = 0
    cur = "r"
    for wp in program:
        total += dmap[cur][wp]
        cur = wp
    return total

def part2():
    c = Counter(program)
    cur = "r"
    total = 0
    while c:
        max_distance = 0
        max_instruction = None

        for elem in c:
            if dmap[cur][elem] > max_distance:
                max_distance = dmap[cur][elem]
                max_instruction = elem

        total += max_distance
        cur = max_instruction
        c[max_instruction] -= 1
        c = +c

    return total

def main():
    print("Part 1:", part1())
    print("Part 2:", part2())

if __name__ == "__main__":
    main()
