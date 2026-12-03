# Create a program to read a file.
# Handle FileNotFoundError if the file does not exist.

try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)

except FileNotFoundError:
    print("File does not exist")

finally:
    print("File operation completed")