# x = [1,2,3,4,5]
# print(x)
# x.reverse()
# print(x)

x = [1,2,3,4,5,6,7,8]
d = 3
x[:] = x[d:] + x[:d]
print(x)



