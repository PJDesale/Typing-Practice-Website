
import psycopg2
import streamlit as st
from psycopg2.extras import RealDictCursor


def get_connection(with_database=True):
    try:
        cfg = st.secrets["postgres"]

        args = {
            "host": cfg["host"],
            "port": int(cfg.get("port", 5432)),
            "user": cfg["user"],
            "password": cfg["password"],
            "sslmode": cfg.get("sslmode", "require")
        }

        if with_database:
            args["dbname"] = cfg.get("dbname", "postgres")

        return psycopg2.connect(**args)

    except Exception as e:
        raise RuntimeError(
            f"PostgreSQL connection failed. "
            f"Check the [postgres] settings in secrets.toml. Details: {e}"
        )


def query(sql, params=(), fetch=True):
    conn = get_connection()

    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, params)

            if fetch:
                result = cur.fetchall()

            elif cur.description:
                row = cur.fetchone()
                result = next(iter(row.values())) if row else None

            else:
                result = cur.rowcount

        conn.commit()
        return result

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def init_db():
    # Database tables are managed in Supabase PostgreSQL.
    return True
