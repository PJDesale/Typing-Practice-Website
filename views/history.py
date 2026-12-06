import streamlit as st
from modules.analytics import recent_results, student_summary, results_frame
from modules.report_generator import student_pdf
from modules.ui import page_header, table


def render_history():
    page_header("Practice History", "Every test you have completed, newest first.")
    uid = st.session_state.user["user_id"]
    df = recent_results(uid, 100)
    if df.empty:
        st.info("No practice history yet. Complete a test and it will appear here.")
        return
    table(df.rename(columns={"completed_at": "Date", "difficulty": "Level", "duration_seconds": "Seconds",
                             "net_wpm": "Net WPM", "accuracy": "Accuracy %", "source": "Mode"}))
    s = student_summary(uid)
    hist = results_frame(uid).to_dict("records")
    c1, c2, _ = st.columns([1, 1, 2])
    c1.download_button("Download PDF report", student_pdf(st.session_state.user["full_name"], s, hist),
                       file_name="TypeWise_Report.pdf", mime="application/pdf")
    c2.download_button("Export history CSV", df.to_csv(index=False).encode(), file_name="typing_history.csv", mime="text/csv")
