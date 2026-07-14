# array = [2,3,4,5,6,7,8,9,5,3,234,5,32]
# for value in array:
#     if value % 2 == 0:
#      print(value,end = " ")

a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

res = [val for val in a if val % 2 == 0]
print(res)

