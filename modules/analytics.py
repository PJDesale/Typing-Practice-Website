import pandas as pd
from database import query

NUMERIC = ["duration_seconds", "gross_wpm", "net_wpm", "accuracy", "total_characters", "correct_characters",
           "incorrect_characters", "corrected_mistakes", "uncorrected_mistakes", "completion_pct"]


def _numeric(df):
    # MySQL returns DECIMAL as Decimal objects; charts and averages need real floats.
    for c in NUMERIC:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def student_summary(user_id):
    r = query("""SELECT COUNT(*) tests,COALESCE(AVG(net_wpm),0) avg_wpm,COALESCE(MAX(net_wpm),0) best_wpm,
    COALESCE(AVG(accuracy),0) avg_accuracy,COALESCE(SUM(duration_seconds),0) seconds
    FROM typing_results WHERE user_id=%s""", (user_id,))[0]
    return {"tests": int(r["tests"]), "avg_wpm": float(r["avg_wpm"]), "best_wpm": float(r["best_wpm"]),
            "avg_accuracy": float(r["avg_accuracy"]), "minutes": float(r["seconds"]) / 60}


def recent_results(user_id, limit=20):
    rows = query("""SELECT completed_at,difficulty,duration_seconds,net_wpm,accuracy,source
    FROM typing_results WHERE user_id=%s ORDER BY completed_at DESC,result_id DESC LIMIT %s""", (user_id, limit))
    return _numeric(pd.DataFrame(rows))


def results_frame(user_id):
    return _numeric(pd.DataFrame(query("SELECT * FROM typing_results WHERE user_id=%s ORDER BY completed_at,result_id", (user_id,))))


def daily_accuracy(df):
    """One row per test date (oldest first). Several tests on one date are averaged."""
    if df is None or df.empty:
        return pd.DataFrame(columns=["Date", "Accuracy", "Tests"])
    d = df.copy()
    d["Date"] = pd.to_datetime(d["completed_at"]).dt.date
    out = d.groupby("Date", as_index=False).agg(Accuracy=("accuracy", "mean"), Tests=("accuracy", "size"))
    return out.sort_values("Date").reset_index(drop=True)
