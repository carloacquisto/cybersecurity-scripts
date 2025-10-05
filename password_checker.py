# password_checker.py
password = input("Enter a password: ")

if len(password) >= 8:
    print("✅ Password is strong enough.")
else:
    print("❌ Password is too short. It must be at least 8 characters long.")
