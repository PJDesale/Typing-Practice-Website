import re, bcrypt, streamlit as st
from database import query
def register(name,email,password,confirm):
    name=name.strip(); email=email.strip().lower()
    if not name or not email or not password: return "Please complete every field."
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$",email): return "Enter a valid email address."
    if len(password)<8: return "Password must contain at least 8 characters."
    if password!=confirm: return "Passwords do not match."
    try:
        if query("SELECT user_id FROM users WHERE email=%s",(email,)):
            return "This email is already registered. Please sign in."
    except Exception as e:
        return f"Could not check the email in MySQL: {e}"
    hashed=bcrypt.hashpw(password.encode(),bcrypt.gensalt()).decode()
    try:
        query("INSERT INTO users(full_name,email,password_hash,role,status) VALUES(%s,%s,%s,'student','active')",(name,email,hashed),False)
        return "OK"
    except Exception as e:
        if getattr(e,"errno",None)==1062:  # MySQL duplicate-key error: the only case that really means "already registered"
            return "This email is already registered. Please sign in."
        return f"Could not create the account. MySQL said: {e}"
def login(email,password,admin_only=False):
    portal="admin" if admin_only else "student"
    try: rows=query("SELECT user_id,full_name,email,password_hash,role,status FROM users WHERE email=%s",(email.strip().lower(),))
    except Exception as e: return str(e)
    if not rows: return "Invalid email or password."
    u=rows[0]
    if u["status"]!="active": return "This account is inactive. Contact an administrator."
    if portal=="admin" and u["role"]!="admin": return "This account is not an administrator."
    if portal=="student" and u["role"]=="admin": return "This is an administrator account. Use Administrator sign in from the home page."
    if not bcrypt.checkpw(password.encode(),u["password_hash"].encode()): return "Invalid email or password."
    st.session_state.user={k:u[k] for k in ("user_id","full_name","email","role")}
    return "OK"
def require_login():
    if not st.session_state.get("user"): st.warning("Please sign in."); st.stop()
def logout():
    st.session_state.user=None
