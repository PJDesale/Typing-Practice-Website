import html
from difflib import SequenceMatcher

esc = html.escape


def _marked_typed(typed_word, ref_word):
    """The word the student typed, with the wrong letters in red."""
    out = []
    for tag, a1, a2, b1, b2 in SequenceMatcher(None, ref_word, typed_word, autojunk=False).get_opcodes():
        seg = esc(typed_word[b1:b2])
        if seg:
            out.append(seg if tag == "equal" else f'<b class="rv-bad">{seg}</b>')
    return "".join(out)


def _marked_expected(ref_word, typed_word):
    """The expected word, with the letters the student missed or mistyped in red."""
    out = []
    for tag, a1, a2, b1, b2 in SequenceMatcher(None, ref_word, typed_word, autojunk=False).get_opcodes():
        seg = esc(ref_word[a1:a2])
        if seg:
            out.append(seg if tag == "equal" else f'<b class="rv-bad">{seg}</b>')
    return "".join(out)


def _matching_chars(a, b):
    return sum(m.size for m in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())


def analyze(reference, typed):
    """Compares the original passage with the typed text, word by word.

    Returns counts, a list of mistake details and the full passage as HTML.
    Words the student never reached (time ran out or early submit) are NOT mistakes.
    Works for any passage length."""
    r, t = reference.split(), typed.split()
    ops = SequenceMatcher(None, r, t, autojunk=False).get_opcodes()
    parts, details = [], []
    correct = pending = 0
    correct_chars = 0
    wrong = extra = missing = 0

    ok = lambda w: f'<span class="rv-ok">{esc(w)}</span>'
    pend = lambda w: f'<span class="rv-pending">{esc(w)}</span>'

    for idx, (tag, i1, i2, j1, j2) in enumerate(ops):
        last = idx == len(ops) - 1
        if tag == "equal":
            correct += i2 - i1
            correct_chars += sum(len(w) for w in r[i1:i2])
            parts += [ok(w) for w in r[i1:i2]]
        elif tag == "replace":
            n = min(i2 - i1, j2 - j1)
            for k in range(n):
                rw, tw = r[i1 + k], t[j1 + k]
                if last and j1 + k == len(t) - 1 and rw.startswith(tw):
                    parts.append(ok(rw))  # last word was still being typed when the test ended
                    correct_chars += len(tw)
                    continue
                wrong += 1
                correct_chars += _matching_chars(rw, tw)
                parts.append(f'<span class="rv-w err">{_marked_expected(rw, tw)}</span><span class="rv-typed">{esc(tw)}</span>')
                details.append({"type": "Incorrect", "expected": rw, "typed": tw,
                                "expected_html": esc(rw), "typed_html": _marked_typed(tw, rw), "position": i1 + k + 1})
            for w in t[j1 + n:j2]:
                extra += 1
                parts.append(f'<span class="rv-extra">{esc(w)}</span>')
                details.append({"type": "Extra", "expected": "", "typed": w, "expected_html": "", "typed_html": esc(w), "position": i2})
            for q, w in enumerate(r[i1 + n:i2]):
                if last:
                    pending += 1
                    parts.append(pend(w))
                else:
                    missing += 1
                    parts.append(f'<span class="rv-skip">{esc(w)}</span>')
                    details.append({"type": "Missing", "expected": w, "typed": "", "expected_html": esc(w), "typed_html": "", "position": i1 + n + q + 1})
        elif tag == "insert":
            for w in t[j1:j2]:
                extra += 1
                parts.append(f'<span class="rv-extra">{esc(w)}</span>')
                details.append({"type": "Extra", "expected": "", "typed": w, "expected_html": "", "typed_html": esc(w), "position": i1})
        elif tag == "delete":
            for q, w in enumerate(r[i1:i2]):
                if last:
                    pending += 1
                    parts.append(pend(w))
                else:
                    missing += 1
                    parts.append(f'<span class="rv-skip">{esc(w)}</span>')
                    details.append({"type": "Missing", "expected": w, "typed": "", "expected_html": esc(w), "typed_html": "", "position": i1 + q + 1})
    details.sort(key=lambda d: d["position"])
    return {"html": " ".join(parts), "details": details, "total_words": len(r), "typed_words": len(t),
            "correct_words": correct, "wrong": wrong, "extra": extra, "missing": missing, "pending": pending,
            "mistakes": wrong + extra + missing, "correct_chars": correct_chars}


review_full = analyze  # name used by the typing screen
