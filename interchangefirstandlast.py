# array = [1,2,3,4,5,6,7,8,9,10]
# print(array)
# array[0], array[-1] = array[-1], array[0]
# print(array)

# array = [10,20,30,40,50]
# array = array[-1:] + array[1:-1] + array[:1]
# print(array)

array = [30, 33 , 56, 74, 83]
temp = array[0]
array[0] = array[-1]
array[-1] = temp
print(array)
