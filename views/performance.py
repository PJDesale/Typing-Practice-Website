import streamlit as st, pandas as pd, plotly.graph_objects as go
from modules.analytics import results_frame, daily_accuracy
from modules.ui import page_header, metric_card, section


def _accuracy_chart(daily):
    labels = [d.strftime("%d %b %Y") for d in daily["Date"]]  # already sorted oldest first
    fig = go.Figure(go.Bar(
        x=labels, y=daily["Accuracy"].round(1), customdata=daily["Tests"],
        marker=dict(color="#2e9d6a", line=dict(width=0)),
        hovertemplate="<b>%{x}</b><br>Accuracy: %{y:.1f}%<br>Tests that day: %{customdata}<extra></extra>"))
    fig.update_layout(
        template="plotly_white", height=420, bargap=0.4, showlegend=False, margin=dict(t=20, b=10, l=10, r=10),
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(family="Plus Jakarta Sans, Segoe UI, sans-serif", color="#1f3a2f"),
        xaxis=dict(title="Test Date", type="category", categoryorder="array", categoryarray=labels, showgrid=False, tickangle=-30),
        yaxis=dict(title="Accuracy (%)", range=[0, 100], ticksuffix="%", gridcolor="#e3efe8", zeroline=False),
        hoverlabel=dict(bgcolor="white", font_size=14))
    return fig


def render_performance():
    page_header("My Performance", "Your totals and date wise accuracy.")
    df = results_frame(st.session_state.user["user_id"])
    if df.empty:
        st.info("You have not completed a test yet. Finish a practice test and your performance will appear here.")
        return
    df["completed_at"] = pd.to_datetime(df["completed_at"])
    a, b, _ = st.columns([1, 1, 2])
    start = a.date_input("From", df.completed_at.min().date())
    end = b.date_input("To", df.completed_at.max().date())
    d = df[(df.completed_at.dt.date >= start) & (df.completed_at.dt.date <= end)]
    if d.empty:
        st.warning("No tests in this date range.")
        return

    c = st.columns(3)
    metric_card(c[0], "Total Tests", len(d), "tests completed", "📝")
    metric_card(c[1], "Average WPM", f"{d.net_wpm.mean():.1f}", "average typing speed", "⚡")
    metric_card(c[2], "Average Accuracy (%)", f"{d.accuracy.mean():.1f}%", "across all tests", "🎯")

    section("Date wise accuracy")
    st.plotly_chart(_accuracy_chart(daily_accuracy(d)))
