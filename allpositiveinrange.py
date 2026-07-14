# array = [-1,-2,3,-4,5,-6,7,-8,-9, 34,2,-33,23]
# # for i in range(0, len(array)):
# #     if array[i] < 0:
# #         print(array[i])
#
# res =[i for i in array if i < 0]
# print(res)

a = -5
b = 3
res = [i for i in range(a, b + 1) if i < 0]
print(res)