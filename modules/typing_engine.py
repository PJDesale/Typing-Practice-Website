from modules.calculations import calculate_result
from database import query
def save_result(user_id, passage_id, result, language, difficulty, duration, source="standard"):
    query("""INSERT INTO typing_results(user_id,passage_id,language,difficulty,source,duration_seconds,
    gross_wpm,net_wpm,accuracy,total_characters,correct_characters,incorrect_characters,
    corrected_mistakes,uncorrected_mistakes,completion_pct,typed_text)
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
    (user_id,passage_id,language,difficulty,source,result["duration_seconds"],result["gross_wpm"],result["net_wpm"],
     result["accuracy"],result["total_characters"],result["correct_characters"],result["incorrect_characters"],
     result["corrected_mistakes"],result["uncorrected_mistakes"],result["completion_pct"],result["typed_text"]),False)
