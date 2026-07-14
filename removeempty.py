# array = [1,2,[6,3],[4,8,3],[],4,56]
# res = [b for b in array if b]
# print(res)

a = [[1, 2], [], [3, 4], [], [5]]
res = []
for b in a:
    if b:
        res.append(b)
print(res)
