# File Handling Program

try:
    filename = input("Enter file name: ")

    file = open(filename, "r")

    content = file.read()

    print("\nFile Content:")
    print(content)

    file.close()

except FileNotFoundError:
    print("Error: File does not exist")

except PermissionError:
    print("Error: Permission denied")

except Exception as e:
    print("Some error occurred:", e)

finally:
    print("File operation completed")