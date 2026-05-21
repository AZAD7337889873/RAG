from jose import jwt
from datetime import datetime, timedelta
from app.config import SECRET_KEY, ALGORITHM

fake_users_db = {
    "finance_user": {
        "username": "finance_user",
        "role": "finance"
    },
    "hr_user": {
        "username": "hr_user",
        "role": "hr"
    },
    "admin_user": {
        "username": "admin_user",
        "role": "admin"
    }
}

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=2)

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return payload
