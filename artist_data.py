import json
import os
import random
import re
import urllib.request

URL = "https://thetacursed.github.io/Anima-Style-Explorer/app/data.js?v=9"
_DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "artists.json")
_cache = []

def download():
    try:
        with urllib.request.urlopen(URL) as r:
            c = r.read().decode('utf-8')
        m = re.search(r"const galleryData\s*=\s*(\[[\s\S]*?\]);", c)
        if not m: return
        items = json.loads(m.group(1))
        processed = [{"id": str(i.get("id", "")), "tag": i.get("name", ""), "works": i.get("post_count", 0), "p": i.get("p", 1)} for i in items]
        os.makedirs(os.path.dirname(_DATA_PATH), exist_ok=True)
        with open(_DATA_PATH, "w", encoding="utf-8") as f:
            json.dump(processed, f, indent=2, ensure_ascii=False)
    except: pass

def load():
    global _cache
    if _cache: return _cache
    if not os.path.exists(_DATA_PATH): download()
    if os.path.exists(_DATA_PATH):
        with open(_DATA_PATH, "r", encoding="utf-8") as f:
            _cache = json.load(f)
    return _cache

def all_tags():
    return sorted(a["tag"] for a in load() if "tag" in a)

def pick_random():
    artists = load()
    return random.choice(artists) if artists else None

def inject(prompt, tag):
    space_tag = tag.replace("_", " ")
    cleaned = re.sub(r"^@[^,]+,?\s*", "", prompt).strip()
    return f"@{space_tag}, {cleaned}" if cleaned else f"@{space_tag}"
