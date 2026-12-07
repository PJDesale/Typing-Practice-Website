import re
import streamlit as st


def _clean(text):
    text = re.sub(r"[*#_`>]+", "", text or "")
    return " ".join(text.split())


def generate_passage(topic, language, difficulty, length):
    """English passage of about `length` words (up to 1000). Long passages are built in several requests."""
    try:
        from google import genai
        key = st.secrets["gemini"]["api_key"]
        model = st.secrets["gemini"].get("model", "gemini-3.5-flash-lite")
        client = genai.Client(api_key=key)
        prompt = (f"Write an original typing-practice passage in English using plain keyboard characters, as one block of plain text "
                  f"with no headings, bullet points or markdown. Topic: {topic}. Difficulty: {difficulty}. "
                  f"Length: exactly {length} words. Return only the passage.")
        text = _clean(client.models.generate_content(model=model, contents=prompt).text)
        tries = 0
        while len(text.split()) < length * 0.95 and tries < 4:
            need = length - len(text.split())
            more = client.models.generate_content(model=model, contents=(
                f"Continue this typing-practice passage about {topic} with about {need} more words, in the same style, as plain text "
                f"with no headings or markdown. Return only the continuation.\n\nPassage so far:\n{text[-1500:]}")).text
            text = text + " " + _clean(more)
            tries += 1
        return " ".join(text.split()[:length])
    except Exception as e:
        raise RuntimeError(f"Gemini is unavailable or not configured: {e}")
