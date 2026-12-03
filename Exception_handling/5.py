# Create a login system that raises a custom exception
# when the entered password is incorrect.

class InvalidPassword(Exception):
    pass

try:
    password = "python123"
    entered_password = "python"

    if entered_password != password:
        raise InvalidPassword("Incorrect Password")

    print("Login Successful")

except InvalidPassword as e:
    print("Error:", e)

finally:
    print("Login Process Completed")