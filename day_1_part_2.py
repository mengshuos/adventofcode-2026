# Create a list from all the numbers, create a dictionary and add them to the
# dictionary.
# Go through the dictionary and save the 3 lowest numbers, then multiply them
# to get the final answer.
# We save the 3 lowest numbers in a maximum heap, this way if a number is less
# than the max number, we replace the max number.

from heapq import heapify, heappop, heappush

input = []
with open("day_1.txt") as f:
    for line in f:
        input.append(int(line[:-1]))

id_appearance = {}
for id in input:
    if id in id_appearance:
        id_appearance[id] += 1
    else:
        id_appearance[id] = 1

ids = list(id_appearance.keys())
bot_3 = []
heapify(bot_3)
heappush(bot_3, (-id_appearance[ids[0]], ids[0]))
heappush(bot_3, (-id_appearance[ids[1]], ids[1]))
heappush(bot_3, (-id_appearance[ids[2]], ids[2]))
for id in ids[3:]:
    if -id_appearance[id] > bot_3[0][0]:
        heappop(bot_3)
        heappush(bot_3, (-id_appearance[id], id))
    print(bot_3)
print(bot_3[0][1] * bot_3[1][1] * bot_3[2][1])
