# read all the characters into a string
with open('Project2/puzzle.txt', 'r') as f:
    program = f.readline()

waypoints = "roygbv"
distance = 0
for c in program:
    while waypoints[(distance + 1) % len(waypoints)] != c:
        distance += 1
    distance += 1

print(distance)