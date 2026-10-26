"""
Languages Module
Provides access to 100 translations of 'I Love You' with native scripts,
pronunciations, and regions.
"""

import json
from pathlib import Path
from typing import List, Dict, Optional

DATA_PATH = Path(__file__).parent / "languages.json"

def load_languages() -> List[Dict]:
    """Load the full list of 100 languages from JSON."""
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

LANGUAGES = load_languages()

def get_language_by_id(lang_id: int) -> Optional[Dict]:
    """Retrieve language item by id (1-100)."""
    for item in LANGUAGES:
        if item.get("id") == lang_id:
            return item
    return None

def search_languages(query: str) -> List[Dict]:
    """Search languages by name, region, or native text."""
    query = query.strip().lower()
    results = []
    for item in LANGUAGES:
        if (
            query in item["language"].lower()
            or query in item["region"].lower()
            or query in item["romanized"].lower()
            or query in item["native"].lower()
        ):
            results.append(item)
    return results

if __name__ == "__main__":
    print(f"Successfully loaded {len(LANGUAGES)} languages.")
    for l in LANGUAGES[:5]:
        print(f"[{l['id']}] {l['language']}: {l['native']} ({l['romanized']})")
