import re

def clean_html(text):
    return re.sub('<.*?>', '', text)

def clean_comments(comments):
    cleaned = []

    for c in comments:
        if not c:
            continue

        text = c.get("text")
        if not text:
            continue

        text = clean_html(text)

        if len(text) < 20:
            continue

        cleaned.append({
            "text": text,
            "score": c.get("score", 0),
            "depth": c.get("depth", 0),
            "parent": c.get("parent")
        })

    return cleaned

def structure_threads(comments):
    # prioritize signal
    comments.sort(key=lambda x: x["score"], reverse=True)

    return comments[:200]
