# ui.py
def login_user(username: str, password: str) -> bool:
    """
    Simple login placeholder.
    Accepts any non-empty username/password.
    """
    return bool(username.strip()) and bool(password.strip())