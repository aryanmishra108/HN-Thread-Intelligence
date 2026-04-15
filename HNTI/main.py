from fetch import search_hn, fetch_full_thread
from process import clean_comments, structure_threads
from digest import generate_digest

def run(query):
    print(f"\nQuery: {query}\n")

    stories = search_hn(query)
    if not stories:
        print("No stories found.")
        return

    top_stories = stories[:5]

    all_comments = []

    for story in top_stories:
        print(f"Fetching: {story.get('title', 'No Title')}")
        comments = fetch_full_thread(story.get('objectID'))
        all_comments.extend(comments)

    print(f"\nTotal raw comments: {len(all_comments)}")

    cleaned = clean_comments(all_comments)
    print(f"After cleaning: {len(cleaned)}")

    structured = structure_threads(cleaned)

    digest = generate_digest(structured)

    print("\nDIGEST\n")

    for section, items in digest.items():
        print(f"--- {section.upper()} ---")
        for item in items:
            print(f"- {item}")
        print()

if __name__ == "__main__":
    run("SQLite in production")
