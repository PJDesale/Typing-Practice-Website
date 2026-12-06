import html as _h
import streamlit as st
from datetime import datetime
from modules.analytics import student_summary, recent_results
from modules.ui import show, metric_card, section, table


def _go(name):
    st.session_state.page = name


def render_dashboard():
    user = st.session_state.user
    uid = user["user_id"]
    s = student_summary(uid)
    hour = datetime.now().hour
    greet = "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"
    first = _h.escape(user["full_name"].split()[0]) if user["full_name"].strip() else "there"
    if s["tests"]:
        line = f'You have completed {s["tests"]} test{"s" if s["tests"] != 1 else ""}. Your best speed is {s["best_wpm"]:.0f} WPM.'
    else:
        line = "Take your first typing test and your progress will appear here."
    show(f'<div class="tw-banner"><h1>{greet}, {first}</h1><p>{line}</p></div>')
    c1, c2, _ = st.columns([1, 1, 2])
    c1.button("✨  Practice with AI", type="primary", key="dash_ai", on_click=_go, args=("Practice with AI",))
    c2.button("📄  Upload a PDF", key="dash_pdf", on_click=_go, args=("PDF Upload",))

    section("Your numbers")
    c = st.columns(4)
    metric_card(c[0], "Total Tests", s["tests"], "completed so far", "📝")
    metric_card(c[1], "Average WPM", f'{s["avg_wpm"]:.1f}', "net speed", "⚡")
    metric_card(c[2], "Best WPM", f'{s["best_wpm"]:.1f}', "your personal record", "🚀")
    metric_card(c[3], "Average Accuracy", f'{s["avg_accuracy"]:.1f}%', "correct characters", "🎯")
    c = st.columns(4)
    metric_card(c[0], "Practice Time", f'{s["minutes"]:.1f} min', "all tests together", "⏱️")

    df = recent_results(uid, limit=10)
    if df.empty:
        st.info("No completed tests yet. Choose Practice with AI or PDF Upload to record your first result.")
        return
    section("Recent practice")
    shown = df.rename(columns={"completed_at": "Date", "difficulty": "Level", "duration_seconds": "Seconds",
                               "net_wpm": "Net WPM", "accuracy": "Accuracy %", "source": "Mode"})
    table(shown)
