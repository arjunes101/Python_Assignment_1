# array = [1,2,3,2,1,3,4,1,3,4]
# b =set(array)
# print(list(b))

# a = [1, 2, 3, 1, 2, 4, 5, 6, 5]
# s = set()
# dup = []
#
# for n in a:
#     if n in s:
#         dup.append(n)
#     else:
#         s.add(n)
# print(dup)

from collections import Counter

a = [1, 2, 3, 1, 2, 4, 5, 6, 5]
count = Counter(a)

res = [num for num, freq in count.items() if freq > 1]
print(res)