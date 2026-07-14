#largest element in a list
# x = [34,2,3,532,56,21,35,31]
# x.sort()
# print(x[-1])

#using max function
# x = [34,2,3,32,56,21,35,31]
# z = max(x)
# print(z)

#using iteration
x = [9,2,3,28,6,21,5,13]
res = x[0]
for i in range(1,len(x)):
    if x[i] > res:
        res = x[i]
print(res)


