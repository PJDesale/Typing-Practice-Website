
import streamlit as st
from database import query
from modules.ui import page_header


def render_profile():
    page_header("Profile & Settings", "Your name, account email and typing preferences.")

    u = st.session_state.user

    saved = query(
        "SELECT sound_enabled,backspace_enabled FROM user_settings WHERE user_id=%s",
        (u["user_id"],)
    )

    sound0 = bool(saved[0]["sound_enabled"]) if saved else False
    back0 = bool(saved[0]["backspace_enabled"]) if saved else True

    with st.form("profile"):
        name = st.text_input("Full name", u["full_name"])
        st.caption(f'Account email: {u["email"]}')

        if st.form_submit_button("Update profile"):
            if name.strip():
                query(
                    "UPDATE users SET full_name=%s WHERE user_id=%s",
                    (name.strip(), u["user_id"]),
                    False
                )

                u["full_name"] = name.strip()
                st.success("Profile updated.")
            else:
                st.error("Name cannot be empty.")

    with st.form("settings"):
        sound = st.checkbox("Typing sound enabled", value=sound0)
        backspace = st.checkbox("Allow backspace during tests", value=back0)

        if st.form_submit_button("Save settings"):
            query(
                """
                INSERT INTO user_settings
                (user_id, sound_enabled, backspace_enabled)
                VALUES (%s, %s, %s)
                ON CONFLICT (user_id) DO UPDATE SET
                    sound_enabled = EXCLUDED.sound_enabled,
                    backspace_enabled = EXCLUDED.backspace_enabled
                """,
                (u["user_id"], sound, backspace),
                False
            )

            st.success("Settings saved. Backspace and sound apply to your next test.")
