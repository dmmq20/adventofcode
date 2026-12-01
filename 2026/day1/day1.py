from collections import Counter
from math import prod

IN = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
'''

ctr = Counter([int(x) for x in IN.splitlines()])
most_common = ctr.most_common(3)
least_common = ctr.most_common()[-3:]

pt1 = prod(x[0] for x in most_common)
pt2 = prod(x[0] for x in least_common)

print(pt1, pt2)
