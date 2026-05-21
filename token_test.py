from app.auth import create_access_token

token = create_access_token({
    "username": "finance_user",
    "role": "finance"
})

print(token)