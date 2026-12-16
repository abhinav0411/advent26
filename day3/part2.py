
grid = []

while True:
    l1 = list(input().strip())

    if l1 == []:
        break

    grid.append(l1)

r = len(grid)

points = []

for i in range(r):
    for j in range(r):
        if grid[i][j] == "#":
            points.append((i, j))

squares = set()

for x1, y1 in points:
    for x2, y2 in points:

        if (x1, y1) == (x2, y2):
            continue

        dx = x2 - x1
        dy = y2 - y1

        for sign in [1, -1]:

            x3 = x1 - sign * dy
            y3 = y1 + sign * dx

            x4 = x2 - sign * dy
            y4 = y2 + sign * dx

            if not (0 <= x3 < r and 0 <= y3 < r):
                continue

            if not (0 <= x4 < r and 0 <= y4 < r):
                continue

            if (grid[x3][y3] == "#" and grid[x4][y4] == "#"):

                square = tuple(sorted([(x1, y1), (x2, y2), (x3, y3), (x4, y4)]))

                squares.add(square)

print(len(squares))
