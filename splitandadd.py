# array = [34,56,78,98,100,345,643,8761]
# d =4
# array[:] = array[:d]
# print(array)
# d =
# array[:] = array[d:]
# print(array)
#using extend method
arr = [12, 10, 5, 6, 52, 36]
k = 3
x = arr[:k]
print(x)
y = arr[k:]
print(y)
y.extend(x)
print(y)