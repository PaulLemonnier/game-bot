import json
import unicodedata
import mouse

def save_json(data: dict, filename: str) -> None:
    """Save data to a JSON file"""
    with open(f"src/data/moves/{filename}", "w") as f:
        json.dump(data, f, indent=4)
    print(f"Data saved to {filename}")

def load_json(filename: str) -> dict:
    """Load data from a JSON file"""
    with open(f"src/data/moves/{filename}", "r") as f:
        data = json.load(f)
    print(f"Data loaded from {filename}")
    return data

def search_word_in_list(search_words: list[str], words_list: list[str]) -> bool:
    """Check whether any word contains a search string, ignoring case and accents.

    Args:
        search_word: Substring or substrings to search for.
        words_list: Words to inspect.

    Returns:
        True if at least one word contains any normalized search string,
        otherwise False.
    """
    def normalize(text: str) -> str:
        decomposed_text = unicodedata.normalize("NFKD", text)
        return "".join(
            character
            for character in decomposed_text
            if not unicodedata.combining(character)
        ).casefold()

    normalized_search_words = [normalize(word) for word in search_words]
    normalized_words = [normalize(word) for word in words_list]
    return any(
        search in word
        for search in normalized_search_words
        for word in normalized_words
    )

def get_zone() -> dict[str,int]:
    """Get zone coordinates by clicking on the top left and bottom right corners of the zone."""
    print("Click on the top left corner of the zone to capture.")
    mouse.wait(button="left")
    x1, y1 = mouse.get_position()
    print("Click on the bottom right corner of the zone to capture.")
    mouse.wait(button="right")
    x2, y2 = mouse.get_position()
    print({"left": x1, "top": y1, "width": x2-x1, "height": y2-y1})
    print((x1, y1, x2-x1, y2-y1))
    return {"left": x1, "top": y1, "width": x2-x1, "height": y2-y1}

# EXECUTION :
# get_zone()
# python -m src.helpers