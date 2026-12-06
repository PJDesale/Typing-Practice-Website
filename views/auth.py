import streamlit as st
from modules.authentication import login, register
from modules.ui import show, KEYS_ART


def _view(name):
    st.session_state.view = name


def landing():
    show('''<div class="tw-nav"><div class="tw-brand"><div class="tw-brand-key">T</div><div class="tw-brand-name">TypeWise</div></div>
    <div class="tw-nav-tag">Typing practice and progress tracking</div></div>''')
    show(f'''<div class="tw-hero"><div class="tw-hero-text"><h1>Learn to type faster, one test at a time.</h1>
    <p>TypeWise gives you timed typing tests with a live countdown, instant feedback on every mistake, and a clear record of how your speed and accuracy improve.</p></div>{KEYS_ART}</div>''')
    show('''<div class="tw-facts"><div class="tw-fact"><b>1 to 30 min</b><span>choose how long each test runs</span></div>
    <div class="tw-fact"><b>Live feedback</b><span>timer, speed and accuracy as you type</span></div>
    <div class="tw-fact"><b>Mistake review</b><span>every error marked in red after the test</span></div>
    <div class="tw-fact"><b>Your history</b><span>your results saved for you</span></div></div>''')

    show('<div class="tw-h2">How it works</div><p class="tw-sub">Four simple steps from a new account to your first score.</p>')
    show('''<div class="tw-steps">
    <div class="tw-step"><div class="n">1</div><h3>Sign up</h3><p>Create your free student account with your name and email.</p></div>
    <div class="tw-step"><div class="n">2</div><h3>Sign in</h3><p>Log in with the same email and password to reach your dashboard.</p></div>
    <div class="tw-step"><div class="n">3</div><h3>Choose your settings</h3><p>Pick the time limit and switch backspace and key sound on or off.</p></div>
    <div class="tw-step"><div class="n">4</div><h3>Type and review</h3><p>Submit the test to see your score, time taken and every mistake in red.</p></div></div>''')

    show('<div class="tw-h2">Everything you need to practise</div><p class="tw-sub">Simple tools that help you build speed without losing accuracy.</p>')
    show('''<div class="tw-features">
    <div class="tw-feature"><div class="ico">⏱️</div><h3>Timed tests</h3><p>A large countdown stays on screen, even when you scroll, so you always know how much time is left.</p></div>
    <div class="tw-feature warm"><div class="ico">🎛️</div><h3>Your rules</h3><p>Practise with or without backspace, and turn the typing sound on or off.</p></div>
    <div class="tw-feature rose"><div class="ico">🔴</div><h3>Mistakes in red</h3><p>After the test the full passage is shown with every mistake highlighted in red.</p></div>
    <div class="tw-feature"><div class="ico">📄</div><h3>PDF upload</h3><p>Upload your own PDF and type an excerpt of up to 1000 words.</p></div>
    <div class="tw-feature warm"><div class="ico">✨</div><h3>Practice with AI</h3><p>Choose a topic and the number of words, up to 1000, and AI writes your passage.</p></div>
    <div class="tw-feature rose"><div class="ico">📊</div><h3>Performance</h3><p>Total tests, average speed and date wise accuracy show your progress.</p></div></div>''')

    show('<div class="tw-h2">Choose your portal</div><p class="tw-sub">Students and administrators have separate sign in pages.</p>')
    p1, p2 = st.columns(2, gap="large")
    with p1:
        with st.container(border=True):
            show('''<div class="tw-portal"><span class="badge">For students</span><h3>Student portal</h3>
            <p>Create an account first, then sign in to start practising.</p>
            <ul><li>Practice with AI or your own PDF</li><li>Personal dashboard and history</li><li>Performance charts, day by day</li></ul></div>''')
            b1, b2 = st.columns(2)
            b1.button("Sign up", type="primary", key="portal_signup", on_click=_view, args=("register",))
            b2.button("Sign in", key="portal_signin", on_click=_view, args=("login",))
    with p2:
        with st.container(border=True):
            show('''<div class="tw-portal admin"><span class="badge">For administrators</span><h3>Administrator portal</h3>
            <p>Accounts are created by the institute, so there is no public sign up.</p>
            <ul><li>Student accounts and activity overview</li><li>Activate or deactivate student accounts</li><li>Download analytics reports</li></ul></div>''')
            st.button("Administrator sign in", key="portal_admin", on_click=_view, args=("admin",))
    show('<div class="tw-footer">TypeWise • Typing practice and student performance analytics</div>')


def _art(title, text, admin=False):
    points = ("<div><i>👥</i>Student accounts and activity</div><div><i>🔒</i>Activate or deactivate accounts</div><div><i>📈</i>Reports and analytics</div>" if admin else
              "<div><i>⏱️</i>Live timer, speed and accuracy</div><div><i>🔴</i>Mistakes shown in red</div><div><i>📈</i>Progress you can see</div>")
    show(f'''<div class="tw-auth-art{" admin" if admin else ""}"><div><h2>{title}</h2><p>{text}</p></div>{KEYS_ART}
    <div class="tw-points">{points}</div></div>''')


def _heading(title, sub):
    show(f'<div class="tw-auth-title">{title}</div><p class="tw-auth-sub">{sub}</p>')


def auth_screen():
    mode = st.session_state.get("view", "login")
    art, form = st.columns([1.05, 1], gap="large")
    with art:
        _art("Your typing practice, measured.", "Sign up once, then sign in any time to pick up where you left off.")
    with form:
        st.button("← Back to home", key="auth_back", on_click=_view, args=("home",))
        if mode == "register":
            _heading("Create your student account", "Step 1 of 2. After signing up you will sign in.")
            with st.form("register"):
                name = st.text_input("Full name")
                email = st.text_input("Email")
                password = st.text_input("Password", type="password", help="At least 8 characters")
                confirm = st.text_input("Confirm password", type="password")
                ok = st.form_submit_button("Sign up")
            if ok:
                msg = register(name, email, password, confirm)
                if msg == "OK":
                    st.session_state.flash = "Account created. Now sign in with your email and password."
                    st.session_state.login_email = email.strip().lower()
                    st.session_state.view = "login"
                    st.rerun()
                else:
                    st.error(msg)
            st.button("Already have an account? Sign in", key="to_login", on_click=_view, args=("login",))
        else:
            _heading("Welcome back", "Step 2 of 2. Sign in to continue practising.")
            if st.session_state.get("flash"):
                st.success(st.session_state.pop("flash"))
            with st.form("login"):
                email = st.text_input("Email", key="login_email")
                password = st.text_input("Password", type="password")
                ok = st.form_submit_button("Sign in")
            if ok:
                msg = login(email, password)
                if msg == "OK":
                    st.rerun()
                else:
                    st.error(msg)
            st.button("New here? Sign up first", key="to_register", on_click=_view, args=("register",))


def admin_login():
    art, form = st.columns([1.05, 1], gap="large")
    with art:
        _art("Administrator console", "Manage students and download reports.", admin=True)
    with form:
        st.button("← Back to home", key="admin_back", on_click=_view, args=("home",))
        _heading("Administrator sign in", "For teachers and administrators only.")
        with st.form("admin_login"):
            email = st.text_input("Admin email")
            password = st.text_input("Password", type="password")
            ok = st.form_submit_button("Sign in")
        if ok:
            msg = login(email, password, admin_only=True)
            if msg == "OK":
                st.rerun()
            else:
                st.error(msg)
