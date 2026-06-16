# Open the file in read mode
file = open("sample.txt", "r")

# Read the contents of the file
content = file.read()

# Display the contents
print("File Content:")
print(content)

# Close the file
file.close()