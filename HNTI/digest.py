def generate_digest(comments):
    pros, cons, use_cases, alternatives = [], [], [], []

    for c in comments:
        text = c["text"].lower()

        if any(w in text for w in ["good", "great", "fast", "simple", "reliable"]):
            pros.append(c["text"])

        if any(w in text for w in ["bad", "slow", "problem", "issue", "limit"]):
            cons.append(c["text"])

        if "use" in text:
            use_cases.append(c["text"])

        if any(db in text for db in ["postgres", "mysql", "duckdb"]):
            alternatives.append(c["text"])

    return {
        "pros": pros[:5],
        "cons": cons[:5],
        "use_cases": use_cases[:5],
        "alternatives": alternatives[:5]
    }
