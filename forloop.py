
array = [2,3,4,5,6,4,3,4,5,3,2,4,5]
unique = []
i = 0

while True:
    if i >= len(array):
        break
    if array[i] not in unique:
        unique.append(array[i])
    i += 1
print(array)
print(unique)


