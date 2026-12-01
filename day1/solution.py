from collections import Counter
import math

with open('data.txt', encoding='utf-8') as fp:
    c = Counter(int(line) for line in fp if line.strip())

print(math.prod(n for n, _ in c.most_common(3)))
print(math.prod(n for n, _ in c.most_common()[-3:]))
