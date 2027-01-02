def startswith(l:list, check:list, start:int):
    for i in range(0, len(check)):
        if start + i >= len(l):
            break
        if l[start + i] != check[i]:
            return False
    return True

def find_pattern(test_string:list):
    for i in range(1, len(test_string)):
        check_str = test_string[:i]

        found_pattern = True
        index = 0
        while index < len(test_string):
            # check to see if our check string matches the test string,
            # taking into account the test string ending early but the pattern still holding
            if startswith(test_string, check_str, index):
               index += i
            else:
                found_pattern = False
                break

        if found_pattern:
            return check_str
    return test_string

with open('Project4/puzzle.txt', 'r') as f:
    barcodes = f.readlines()

# remove any newlines
for i in range(0, len(barcodes)):
    barcodes[i] = barcodes[i].removesuffix("\n")

colors = "roygbv"

count = 0
for barcode in barcodes:
    best = 999

    # count the number of ? and assemble our dictionary to track them
    question_marks = []
    for i in range(0, len(barcode)):
        if barcode[i] == '?':
            question_marks.append([i, 0])

    done = False
    while not done:
        test_barcode = list(barcode)
        for i, c in question_marks:
            test_barcode[i] = colors[c]

        found_pattern = find_pattern(test_barcode)
        best = min(best, len(found_pattern))

        done = True

        # increment our checking values (if we can theoretically do better)
        # just going to do brute force for this, not great, but it works
        if best > 1:
            index = 0
            while index < len(question_marks):
                if question_marks[index][1] < len(colors) - 1:
                    question_marks[index][1] += 1
                    done = False
                    break
                else:
                    question_marks[index][1] = 0
                    index += 1
    
    count += best
    print(barcode + ":" + str(best))

print(count)