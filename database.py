import mysql.connector
import streamlit as st
from config import DB_NAME

def get_connection(with_database=True):
    try:
        cfg=st.secrets["mysql"]
        args={"host":cfg["host"],"port":int(cfg.get("port",3306)),"user":cfg["user"],"password":cfg["password"],"charset":"utf8mb4"}
        if with_database: args["database"]=cfg.get("database",DB_NAME)
        return mysql.connector.connect(**args)
    except Exception as e:
        raise RuntimeError(f"MySQL connection failed. Check .streamlit/secrets.toml and ensure MySQL is running. Details: {e}")

def query(sql, params=(), fetch=True):
    conn=get_connection(); cur=conn.cursor(dictionary=True)
    try:
        cur.execute(sql,params)
        result=cur.fetchall() if fetch else cur.lastrowid
        conn.commit()
        return result
    finally: cur.close(); conn.close()

def init_db():
    # Database and tables are created by running sql/schema.sql in MySQL Workbench.
    return True
