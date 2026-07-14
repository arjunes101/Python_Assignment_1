# array = [1,2,3,4,5,6,7,8,9]
# # array.reverse()
# # print(array)
# d = 2
# n =len(array)
#
# #Reverse the first d element
#
# array[:d] = reversed(array[:d])
# print(array)
# array[d:] = reversed(array[d:])
# print(array)
# array.reverse()
# print(array)

li = [1,2]
# print(li)
# li.reverse()
# print(li)
d = 1
li[:] = li[::-1]
print(li)

