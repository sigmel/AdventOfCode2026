# read all the integers into a list
with open('Project1/puzzle.txt', 'r') as f:
    ints = [int(line.strip()) for line in f]

# now count how many of each of those numbers appears
nums = {}
for i in ints:
    if i in nums:
        nums[i] = nums[i] + 1
    else:
        nums[i] = 1

# sort the dictionary by the frequency
nums = dict(sorted(nums.items(), key=lambda i:i[1], reverse=True))

# now get the top three and multiply them
sum = 1
for i in list(nums.items())[:3]:
    sum *= i[0]

print(sum)