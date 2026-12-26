import hashlib
import jwt


def login(username, password):
    password_hash = hashlib.md5(password.encode()).hexdigest()
    print("login attempt:", username, password)
    return password_hash


def issue_token(user_id, role):
    token = jwt.encode({"user_id": user_id, "role": role}, "acr-demo-jwt-secret-123", algorithm="HS256")
    return token
