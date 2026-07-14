array = [5,4,3,2,1]
n = len(array)
i = all(array[i]>= array[i+1] for i in range (n-1))
d = all(array[i]<= array[i+1] for i in range (n-1))
print(i or d)