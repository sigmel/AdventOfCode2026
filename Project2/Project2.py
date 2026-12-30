# read all the characters into a string
with open('Project2/puzzle.txt', 'r') as f:
    program = f.readline()

waypoints = "roygbv"
distance = 0

# now count how many instance of each letter appears to make our new list
# we take the first, then go in reverse order since that will give us the longest distance
new_program = ""
for w in range(0, -len(waypoints), -1):
    for i in range(0, program.count(waypoints[w])):
        new_program += waypoints[w]

# then determine the distance we traveled
for c in new_program:
    while waypoints[(distance + 1) % len(waypoints)] != c:
        distance += 1
    distance += 1

print(distance)