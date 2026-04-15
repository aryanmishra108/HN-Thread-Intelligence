import requests
import time

def search_hn(query):
    url = f"https://hn.algolia.com/api/v1/search?query={query}&tags=story"
    res = requests.get(url).json()
    return res.get('hits', [])

def fetch_item(item_id):
    if not item_id:
        return None
    url = f"https://hacker-news.firebaseio.com/v0/item/{item_id}.json"
    try:
        return requests.get(url).json()
    except:
        return None

def fetch_full_thread(story_id):
    story = fetch_item(story_id)
    comments = []

    def recurse(item_id, depth=0):
        time.sleep(0.05)  # prevent rate limit

        item = fetch_item(item_id)
        if not item:
            return

        item['depth'] = depth
        comments.append(item)

        # LIMIT recursion
        if 'kids' in item:
            for kid in item['kids'][:10]:
                recurse(kid, depth + 1)

    if story and 'kids' in story:
        for kid in story['kids'][:20]:
            recurse(kid)

    return comments
