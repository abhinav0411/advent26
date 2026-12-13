waypoints = "roygbv"
current = "r"
new = ""
total = 0
program = list(input())

def dist(s):
    return (waypoints.index(s) - waypoints.index(current) - 1) % 6 + 1

while program:
    s = max(program, key=dist)
    total += dist(s)
    new += s
    program.remove(s)
    current = s

print(new)
print(total)