grid = []

while True:
    l1 = list(input().strip())

    if l1 == []:
        break

    grid.append(l1)

r = len(grid)

i, j = 0, 0
answer = 0

while i < r:
    if j == r:
        j = 0
        i += 1
        continue

    if grid[i][j] == "#":
        for k in range(1, min((r-i), (r-j))):
            if (grid[i+k][j] == "#" and grid[i][j+k] == "#" and grid[i+k][j+k] == "#"):
                answer += 1
                continue
    j += 1

print(answer)