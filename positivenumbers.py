array = [-8,-5,-2,3,4,6,7,-78,-23,56,87]
res = [i for i in array if i < 0 ]
res.sort(reverse=True)
print(res)