import html as _h
import streamlit as st
from config import APP_NAME
from database import init_db
from modules.authentication import logout
from modules.ui import apply_style, show

st.set_page_config(page_title=APP_NAME, page_icon="⌨️", layout="wide")
init_db()

NAV = {
    "student": [
        ("Practice", [("🏠", "Dashboard"), ("✨", "Practice with AI"), ("📄", "PDF Upload")]),
        ("Progress", [("📊", "My Performance"), ("🕘", "Practice History")]),
        ("Account", [("⚙️", "Profile & Settings")]),
    ],
    "admin": [
        ("Administration", [("📋", "Admin Overview"), ("👥", "Student Management"), ("📈", "Admin Reports")]),
    ],
}


def go(name):
    st.session_state.page = name


def do_logout():
    logout()
    st.session_state.pop("page", None)
    st.session_state.view = "home"


def sidebar(user):
    groups = NAV["admin" if user["role"] == "admin" else "student"]
    valid = [n for _, items in groups for _, n in items]
    if st.session_state.get("page") not in valid:
        st.session_state.page = valid[0]
    with st.sidebar:
        show('<div class="tw-brand"><div class="tw-brand-key">T</div><div><div class="tw-brand-name">TypeWise</div><div class="tw-brand-sub">Typing practice</div></div></div>')
        for title, items in groups:
            show(f'<div class="tw-nav-title">{title}</div>')
            for icon, name in items:
                st.button(f"{icon}  {name}", key=f"nav_{name}", type="primary" if st.session_state.page == name else "secondary",
                          on_click=go, args=(name,))
        show(f'<div class="tw-user"><b>{_h.escape(user["full_name"])}</b><span>{user["role"].title()} • {_h.escape(user["email"])}</span></div>')
        st.button("Log out", key="logout", on_click=do_logout)
    return st.session_state.page


def main():
    st.session_state.setdefault("view", "home")
    st.session_state.setdefault("user", None)
    user = st.session_state.user
    apply_style(hide_sidebar=user is None)
    if user is None:
        from views.auth import landing, auth_screen, admin_login
        view = st.session_state.view
        if view in ("login", "register"):
            auth_screen()
        elif view == "admin":
            admin_login()
        else:
            landing()
        return
    page = sidebar(user)
    if user["role"] == "admin":
        from views.admin_dashboard import render_admin
        render_admin(page)
    elif page == "Dashboard":
        from views.dashboard import render_dashboard
        render_dashboard()
    elif page == "PDF Upload":
        from views.pdf_practice import render_pdf
        render_pdf()
    elif page == "Practice with AI":
        from views.ai_practice import render_ai
        render_ai()
    elif page == "Practice History":
        from views.history import render_history
        render_history()
    elif page == "My Performance":
        from views.performance import render_performance
        render_performance()
    elif page == "Profile & Settings":
        from views.profile import render_profile
        render_profile()


if __name__ == "__main__":
    main()
