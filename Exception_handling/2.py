# Create a program to accept student marks.
# Handle ValueError if input is not numeric and raise an exception if marks are outside 0-100.

try:
    marks = int("105")

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    print("Marks:", marks)

except ValueError as e:
    print("Error:", e)

finally:
    print("Marks checking completed")