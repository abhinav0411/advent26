waypoints = "roygbv"
distance = 0
curr = 0
steps = 0

program = input()

for s in program:
    while True:
        curr += 1
        steps += 1
        if curr > 5:
            curr = 0

        if waypoints[curr] == s:
            distance += steps

            steps = 0
            break
print(distance)