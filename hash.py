import hashlib

password = "Daniel@123"
hashed_password = hashlib.sha256(password.encode()).hexdigest()

print(f"The hashed password is:\n{hashed_password}")