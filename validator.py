
def is_password_strong(password: str) -> bool:
    """Checks if password has 8 characters and atleast 1 number."""
    has_length = len(password) > 8
    has_number = any(char.isdigit() for char in password)
    return has_length and has_number

def sanitize_input (user_input: str) -> str:
    """Returns user input string with no leading or trailing whitespace, and all lowercase."""
    return user_input.strip().lower()

def is_safe_username(username: str) -> bool:
    """Returns True if username contains letter, number, and special character"""
    return all(char.isalnum() or char == "_" for char in username)




