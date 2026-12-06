import streamlit as st, pandas as pd
from database import query
from modules.ui import page_header, metric_card, table, section
def render_admin(page):
    if page=="Admin Overview":
        page_header("Admin Overview","Activity across all students.")
        s=query("""SELECT (SELECT COUNT(*) FROM users WHERE role='student') students,
        (SELECT COUNT(*) FROM typing_results) tests,COALESCE((SELECT AVG(net_wpm) FROM typing_results),0) wpm,
        COALESCE((SELECT AVG(accuracy) FROM typing_results),0) accuracy,
        COALESCE((SELECT SUM(duration_seconds)/3600 FROM typing_results),0) hours""")[0]
        c=st.columns(5)
        for col,label,key,ico in zip(c,["Students","Tests","Average WPM","Accuracy","Practice Hours"],["students","tests","wpm","accuracy","hours"],["👥","📝","⚡","🎯","⏱️"]): metric_card(col,label,f'{float(s[key]):.1f}' if key in ("wpm","accuracy","hours") else s[key],"",ico)
        section("Top students")
        table(query("""SELECT u.full_name,COUNT(t.result_id) tests,ROUND(AVG(t.net_wpm),1) avg_wpm,ROUND(AVG(t.accuracy),1) accuracy
        FROM users u LEFT JOIN typing_results t ON u.user_id=t.user_id WHERE u.role='student'
        GROUP BY u.user_id ORDER BY avg_wpm DESC"""))
    elif page=="Student Management":
        page_header("Student Management","Activate or deactivate student accounts.")
        rows=query("SELECT user_id,full_name,email,status,created_at FROM users WHERE role='student' ORDER BY created_at DESC")
        table(rows)
        ids=[r["user_id"] for r in rows]
        if ids:
            uid=st.selectbox("Select student ID",ids)
            status=st.selectbox("Account status",["active","inactive"])
            if st.button("Update account status"): query("UPDATE users SET status=%s WHERE user_id=%s",(status,uid),False); st.success("Updated.")
    else:
        page_header("Admin Reports","Export all test records.")
        df=pd.DataFrame(query("SELECT completed_at,language,difficulty,net_wpm,accuracy FROM typing_results ORDER BY completed_at DESC"))
        if not df.empty:
            table(df)
            st.download_button("Download analytics CSV",df.to_csv(index=False).encode(),file_name="TypeWise_Admin_Analytics.csv")
        else: st.info("No test records yet.")
