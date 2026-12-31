# read into a map
with open('Project3/puzzle.txt', 'r') as f:
    map = f.readlines()

# remove any newlines
for i in range(0, len(map)):
    map[i] = map[i].removesuffix("\n")

# now go through all the spots and check for any squares (assume it's a valid map)
count = 0
for y in range(0, len(map) - 1):
    for x in range(0, len(map[0]) - 1):
        if map[y][x] == '#': # no point checking if we aren't a tree
            for s in range(1, len(map)):
                for r in range(0, s): # we can rotate only as many as the size we are
                    p1 = (x+s-r, y+r)
                    if p1[0] >= len(map[0]) or p1[0] < 0 or p1[1] >= len(map) or p1[1] < 0:
                        continue

                    p2 = (p1[0]-r, p1[1]+s-r)
                    if p2[0] >= len(map[0]) or p2[0] < 0 or p2[1] >= len(map) or p2[1] < 0:
                        continue

                    p3 = (p2[0]-s+r, p2[1]-r)
                    if p3[0] >= len(map[0]) or p3[0] < 0 or p3[1] >= len(map) or p3[1] < 0:
                        continue

                    if map[p1[1]][p1[0]] == '#' and map[p2[1]][p2[0]] == '#' and map[p3[1]][p3[0]] == '#':
                        count += 1

print(count)