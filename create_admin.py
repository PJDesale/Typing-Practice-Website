import getpass, re, bcrypt
from database import query
name=input("Admin full name: ").strip()
email=input("Admin email: ").strip().lower()
password=getpass.getpass("Admin password (minimum 12 characters): ")
if len(password)<12: raise SystemExit("Use at least 12 characters.")
hashed=bcrypt.hashpw(password.encode(),bcrypt.gensalt()).decode()
query("INSERT INTO users(full_name,email,password_hash,role,status) VALUES(%s,%s,%s,'admin','active')",(name,email,hashed),False)
print("Admin account created.")
