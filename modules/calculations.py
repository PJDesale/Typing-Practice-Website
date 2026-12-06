from modules.review import analyze


def calculate_result(reference, typed, elapsed_seconds, duration_seconds=None):
    """Scores a test by comparing the original passage with the typed text.
    Word alignment is used, so one skipped or extra word does not turn everything after it into mistakes,
    and the cost stays small for passages of any length (up to 1000 words and more)."""
    elapsed = max(float(elapsed_seconds or 0), 1.0)
    minutes = elapsed / 60
    reference = " ".join(str(reference or "").split())
    typed_raw = str(typed or "")
    typed_norm = " ".join(typed_raw.split())
    a = analyze(reference, typed_norm)
    # Spaces between typed words count as correct characters.
    correct = min(a["correct_chars"] + max(a["typed_words"] - 1, 0), len(typed_norm))
    incorrect = max(len(typed_norm) - correct, 0)
    gross = len(typed_norm) / 5 / minutes
    net = max(gross - incorrect / 5 / minutes, 0)
    accuracy = (correct / len(typed_norm) * 100) if typed_norm else 0.0
    completion = (min(len(typed_norm), len(reference)) / len(reference) * 100) if reference else 0.0
    return {"gross_wpm": round(gross, 2), "net_wpm": round(net, 2), "accuracy": round(accuracy, 2),
            "total_characters": len(typed_norm), "correct_characters": correct, "incorrect_characters": incorrect,
            "corrected_mistakes": 0, "uncorrected_mistakes": incorrect, "completion_pct": round(completion, 2),
            "duration_seconds": int(elapsed), "typed_text": typed_raw}
