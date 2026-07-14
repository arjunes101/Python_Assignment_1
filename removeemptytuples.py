# array = [1,2,3,4,(),3,3,[3,2],()]
# res = [b for b in array if b]
# print(res)
a = [(1, 2), (), (3, 4), (), (5,)]
res = list(filter(None,a))
print(res)