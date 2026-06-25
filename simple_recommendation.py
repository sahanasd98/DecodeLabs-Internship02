import difflib
import sys

# Sample catalog of recommended items with categories and tags.
ITEMS = [
    {
        "name": "Classic Mystery Novel",
        "category": "Books",
        "tags": ["mystery", "suspense", "detective", "thriller"],
        "description": "A page-turning mystery filled with twists and clever clues."
    },
    {
        "name": "Outdoor Hiking Adventure",
        "category": "Experiences",
        "tags": ["nature", "outdoors", "adventure", "fitness", "travel"],
        "description": "A guided hike through scenic trails with fresh air and great views."
    },
    {
        "name": "Beginner Cooking Class",
        "category": "Learning",
        "tags": ["food", "cooking", "skills", "creative", "fun"],
        "description": "Learn easy, delicious recipes while building confidence in the kitchen."
    },
    {
        "name": "Indie Music Playlist",
        "category": "Entertainment",
        "tags": ["music", "indie", "relaxing", "creative", "discover"],
        "description": "A curated playlist of fresh indie songs for relaxing or working."
    },
    {
        "name": "Home Productivity Toolkit",
        "category": "Tools",
        "tags": ["productivity", "organization", "planning", "focus", "work"],
        "description": "A set of tools and habits to help you focus and manage tasks better."
    },
    {
        "name": "Healthy Meal Plan",
        "category": "Health",
        "tags": ["health", "nutrition", "fitness", "wellness", "energy"],
        "description": "A simple weekly meal plan built around healthy and tasty choices."
    }
]

KEYWORDS = [
    "mystery",
    "adventure",
    "cooking",
    "music",
    "planning",
    "health",
    "travel",
    "creative",
    "fitness",
    "relaxing"
]


def normalize_text(text):
    return text.strip().lower()


def tokenize(text):
    return [token for token in normalize_text(text).replace(",", " ").split() if token]


def score_item(user_preferences, item):
    score = 0
    preference_tokens = set(user_preferences)
    item_tokens = set(item["tags"] + [item["category"].lower(), item["name"].lower()])

    # Direct keyword matches
    score += len(preference_tokens & item_tokens) * 10

    # Similarity scoring between user preferences and item tags
    for pref in preference_tokens:
        for tag in item["tags"]:
            similarity = difflib.SequenceMatcher(None, pref, tag).ratio()
            if similarity > 0.7:
                score += int(similarity * 6)

    return score


def recommend(user_preferences, top_n=3):
    ranked = sorted(
        [(item, score_item(user_preferences, item)) for item in ITEMS],
        key=lambda pair: pair[1],
        reverse=True
    )
    return [item for item, score in ranked if score > 0][:top_n]


def display_recommendations(recommendations):
    if not recommendations:
        print("\nNo strong matches found. Try using different interests or broader keywords.")
        return

    print("\nRecommended items based on your preferences:")
    for index, item in enumerate(recommendations, start=1):
        print(f"\n{index}. {item['name']}")
        print(f"   Category: {item['category']}")
        print(f"   Description: {item['description']}")
        print(f"   Tags: {', '.join(item['tags'])}")


def main(argv=None):
    argv = argv if argv is not None else sys.argv

    print("Simple Recommendation System")
    print("Type your interests or choose from keywords below.")
    print("Available interest examples: " + ", ".join(KEYWORDS))
    print("Enter multiple interests separated by commas, or type 'exit' to quit.")
    print("Run this program with `python simple_recommendation.py`, then type your interests at the prompt.")

    if len(argv) > 1:
        raw_input = " ".join(argv[1:]).strip()
        print(f"\nUsing command-line preferences: {raw_input}")
        user_preferences = tokenize(raw_input)
        recommendations = recommend(user_preferences)
        display_recommendations(recommendations)
        return

    while True:
        raw_input = input("Enter your preferred topics or interests (or 'exit'): ").strip()
        if not raw_input or raw_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        user_preferences = tokenize(raw_input)
        if not user_preferences:
            print("No preferences entered. Please try again with at least one interest.")
            continue

        recommendations = recommend(user_preferences)
        display_recommendations(recommendations)
        print("\n---\n")


if __name__ == "__main__":
    main()
