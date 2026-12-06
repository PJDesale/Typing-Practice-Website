
import streamlit as st
from modules.pdf_reader import extract_pdf
from modules.ui import page_header
from modules.typing_ui import typing_session, settings_panel
from database import query


def render_pdf():
    page_header(
        "PDF Upload",
        "Upload a text-based PDF and practise typing an excerpt from it (up to 1000 words)."
    )

    f = st.file_uploader("Upload a text-based PDF", type=["pdf"])

    if not f:
        st.info("Choose a PDF to begin. Scanned PDFs without selectable text are not supported.")
        return

    cache = st.session_state.setdefault("pdf_cache", {})
    ck = (f.name, f.size)

    if ck not in cache:
        try:
            f.seek(0)
            cache[ck] = " ".join(extract_pdf(f).split())
        except Exception as e:
            st.error(f"Could not read PDF: {e}")
            return

    content = cache[ck]

    if not content:
        st.error("This PDF contains no selectable text.")
        return

    words = content.split()

    minutes, backspace, sound = settings_panel("pdf")

    c1, c2 = st.columns([1, 1])

    title = c1.text_input("Practice title", f.name)

    top = max(min(1000, len(words)), 10)

    n = (
        c2.slider("Excerpt length (words)", 10, top, min(150, top))
        if top > 10 else 10
    )

    reference = " ".join(words[:n])

    uid = st.session_state.user["user_id"]

    def create_passage():
        query(
            """
            INSERT INTO uploaded_pdfs
            (user_id, filename, extracted_text)
            VALUES (%s, %s, %s)
            """,
            (uid, f.name, content),
            False
        )

        return query(
            """
            INSERT INTO passages
            (title, content, language, difficulty, created_by, source)
            VALUES (%s, %s, 'English', 'Intermediate', %s, 'pdf')
            RETURNING passage_id
            """,
            (title, reference, uid),
            False
        )

    typing_session(
        reference,
        create_passage,
        "Intermediate",
        minutes,
        key=f"pdf_{f.name}_{f.size}_{n}_{minutes}_{int(backspace)}_{int(sound)}",
        source="pdf",
        backspace=backspace,
        sound=sound
    )
