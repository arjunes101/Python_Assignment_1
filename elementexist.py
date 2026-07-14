# array = [1,2,3,4,5,6,7,8,9]
# if 1 in array:
#     print("Element is present")
# else:
#     print("Element is not present")

array = [1,2,3,4,5,6,7,8,9]
l = 9
flag = False
for val in array:
    if val == l:
        flag = True
        break
if flag:
    print("yes")
else:
    print("no")