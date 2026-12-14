import os
from bisect import bisect_left

name = os.listdir("/input")[0]
numbers = list(map(int, open("/input/" + name).read().split()))
answers = []
index = 1
for _ in range(numbers[0]):
    count = numbers[index]
    tails = []
    for value in numbers[index + 1:index + 1 + count]:
        pos = bisect_left(tails, value)
        if pos == len(tails):
            tails.append(value)
        else:
            tails[pos] = value
    index += count + 1
    answers.append(str(len(tails)))

with open("/output/" + name[:-2] + "out", "w") as file:
    file.write("\n".join(answers) + "\n")
