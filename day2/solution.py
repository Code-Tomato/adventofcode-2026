
ROYGBV = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
running_total = 0
path = [5, 0, 1, 2, 3, 4]
past_letter = 0
"""
0 = [5, 0, 1, 2, 3, 4]
    +5 +5 +5 +5 +5 +5
1 = [4, 5, 0, 1, 2, 3]
    +5 +5 +5 +5 +5 +5
2 = [3, 4, 5, 0, 1, 2]

3 = [2, 3, 4, 5, 0, 1]

4 = [1, 2, 3, 4, 5, 0]

5 = [0, 1, 2, 3, 4, 5]
"""

with open("day2/data.txt", "r") as file:
   content = file.read()
   for ch in content:
      running_total += path[ROYGBV[ch]] + 1

      path = [(num + 5 * (ROYGBV[ch] - past_letter + 6)) % 6 for num in path]
      past_letter = ROYGBV[ch]

print(running_total)

stats = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
dist = [5, 0, 1, 2, 3, 4]
max_dist = 0

with open("day2/data.txt", "r") as file:
   content = file.read()
   for ch in content:
      stats[ch] +=1

print(stats)
max_dist += stats["r"] * 6
max_dist += stats["v"] * 6
max_dist += stats["b"] * 6
max_dist += stats["y"] * 6
max_dist += stats["o"] * 6

max_dist -= 5
print(max_dist)