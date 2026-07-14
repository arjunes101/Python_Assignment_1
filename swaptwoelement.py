# array = [5,4,3,2,1]
# array[0] , array[2] = array[2] , array[0]
# print(array)

array = [5,4,3,2,1]
temp = array[0]
array[0] = array[1]
array[1] = temp
print(array)

