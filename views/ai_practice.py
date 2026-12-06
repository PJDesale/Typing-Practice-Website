
import streamlit as st
from modules.ai_generator import generate_passage
from modules.ui import page_header
from modules.typing_ui import typing_session, settings_panel
from database import query


def render_ai():
    page_header(
        "Practice with AI",
        "Choose a topic and how many words you want. AI writes the passage and you type it."
    )

    uid = st.session_state.user["user_id"]

    with st.form("ai_generation_form"):
        c1, c2, c3 = st.columns([2, 1, 1])

        topic = c1.text_input("Topic", "Technology and learning")

        difficulty = c2.selectbox(
            "Difficulty",
            ["Beginner", "Intermediate", "Advanced"]
        )

        length = c3.number_input(
            "Number of words",
            min_value=20,
            max_value=1000,
            value=150,
            step=10,
            help="Up to 1000 words"
        )

        go = st.form_submit_button("Generate passage")

    if go:
        if not topic.strip():
            st.error("Enter a topic.")
        else:
            try:
                with st.spinner("Writing your passage..."):
                    text = generate_passage(
                        topic.strip(),
                        "English",
                        difficulty,
                        int(length)
                    )

                query(
                    """
                    INSERT INTO ai_passages
                    (user_id, topic, language, difficulty, word_count, content)
                    VALUES (%s, %s, 'English', %s, %s, %s)
                    """,
                    (
                        uid,
                        topic.strip(),
                        difficulty,
                        len(text.split()),
                        text
                    ),
                    False
                )

                pid = query(
                    """
                    INSERT INTO passages
                    (title, content, language, difficulty, created_by, source)
                    VALUES (%s, %s, 'English', %s, %s, 'ai')
                    RETURNING passage_id
                    """,
                    (
                        f"AI: {topic.strip()[:80]}",
                        text,
                        difficulty,
                        uid
                    ),
                    False
                )

                st.session_state.ai = {
                    "text": text,
                    "pid": pid,
                    "difficulty": difficulty
                }

            except Exception as e:
                st.error(str(e))

    ai = st.session_state.get("ai")

    if not ai:
        st.info(
            "Fill in the form and select Generate passage. "
            "AI needs a Gemini key in .streamlit/secrets.toml."
        )
        return

    words = len(ai["text"].split())

    st.caption(
        f"Passage ready: {words} words. "
        f"At 30 WPM this takes about {max(1, round(words / 30))} minutes, "
        "so choose a time limit to suit."
    )

    minutes, backspace, sound = settings_panel(
        "ai",
        default_minutes=min(
            [1, 2, 3, 5, 10, 15, 20, 30],
            key=lambda m: abs(m - words / 30)
        )
    )

    typing_session(
        ai["text"],
        ai["pid"],
        ai["difficulty"],
        minutes,
        key=f'ai_{ai["pid"]}_{minutes}_{int(backspace)}_{int(sound)}',
        source="ai",
        backspace=backspace,
        sound=sound
    )
