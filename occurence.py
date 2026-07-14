array = [ 1,2,3,4,5,5,6,4,4,2,1,3]
# b = array.count(4)
# print(b)
count = 0
for val in array:
    if val == 3:
        count += 1
print(count)