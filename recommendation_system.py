"""
Simple Recommendation System
Recommends items based on user preferences and similarity matching
"""

class RecommendationSystem:
    def __init__(self):
        # Sample items with attributes
        self.items = [
            {
                "id": 1,
                "name": "The Matrix",
                "category": "Sci-Fi",
                "rating": 8.7,
                "genres": ["sci-fi", "action", "thriller"],
                "year": 1999
            },
            {
                "id": 2,
                "name": "Inception",
                "category": "Sci-Fi",
                "rating": 8.8,
                "genres": ["sci-fi", "action", "thriller"],
                "year": 2010
            },
            {
                "id": 3,
                "name": "The Shawshank Redemption",
                "category": "Drama",
                "rating": 9.3,
                "genres": ["drama", "crime"],
                "year": 1994
            },
            {
                "id": 4,
                "name": "Forrest Gump",
                "category": "Drama",
                "rating": 8.8,
                "genres": ["drama", "romance"],
                "year": 1994
            },
            {
                "id": 5,
                "name": "The Dark Knight",
                "category": "Action",
                "rating": 9.0,
                "genres": ["action", "crime", "drama"],
                "year": 2008
            },
            {
                "id": 6,
                "name": "Interstellar",
                "category": "Sci-Fi",
                "rating": 8.6,
                "genres": ["sci-fi", "adventure", "drama"],
                "year": 2014
            },
            {
                "id": 7,
                "name": "Pulp Fiction",
                "category": "Crime",
                "rating": 8.9,
                "genres": ["crime", "drama"],
                "year": 1994
            },
            {
                "id": 8,
                "name": "The Avengers",
                "category": "Action",
                "rating": 8.0,
                "genres": ["action", "adventure", "sci-fi"],
                "year": 2012
            }
        ]
    
    def calculate_similarity(self, user_prefs, item):
        """
        Calculate similarity score between user preferences and an item
        Returns a score between 0 and 1
        """
        score = 0
        max_score = 0
        
        # Match genres
        if "genres" in user_prefs:
            user_genres = set(user_prefs["genres"])
            item_genres = set(item["genres"])
            common_genres = len(user_genres & item_genres)
            total_genres = max(len(user_genres), 1)
            genre_score = common_genres / total_genres
            score += genre_score * 0.4  # Genre weight: 40%
            max_score += 0.4
        
        # Match category
        if "category" in user_prefs:
            if user_prefs["category"].lower() == item["category"].lower():
                score += 0.3  # Category weight: 30%
            max_score += 0.3
        
        # Match rating preference
        if "min_rating" in user_prefs:
            if item["rating"] >= user_prefs["min_rating"]:
                score += 0.2  # Rating weight: 20%
            max_score += 0.2
        
        # Match year preference
        if "year_range" in user_prefs:
            min_year, max_year = user_prefs["year_range"]
            if min_year <= item["year"] <= max_year:
                score += 0.1  # Year weight: 10%
            max_score += 0.1
        
        # Normalize score
        if max_score > 0:
            return score / max_score
        return 0
    
    def get_recommendations(self, user_preferences, num_recommendations=3, exclude_ids=None):
        """
        Get recommendations based on user preferences
        
        Args:
            user_preferences (dict): User's preferences
            num_recommendations (int): Number of recommendations to return
            exclude_ids (list): Item IDs to exclude from recommendations
        
        Returns:
            list: Recommended items sorted by relevance score
        """
        if exclude_ids is None:
            exclude_ids = []
        
        # Calculate similarity scores for all items
        scores = []
        for item in self.items:
            if item["id"] not in exclude_ids:
                similarity = self.calculate_similarity(user_preferences, item)
                scores.append({
                    "item": item,
                    "score": similarity
                })
        
        # Sort by score (descending)
        scores.sort(key=lambda x: x["score"], reverse=True)
        
        # Return top recommendations
        return scores[:num_recommendations]
    
    def display_recommendations(self, recommendations):
        """
        Display recommendations in a formatted way
        """
        if not recommendations:
            print("No recommendations found.")
            return
        
        print("\n" + "="*60)
        print("RECOMMENDED FOR YOU")
        print("="*60)
        
        for idx, rec in enumerate(recommendations, 1):
            item = rec["item"]
            score = rec["score"]
            print(f"\n{idx}. {item['name']}")
            print(f"   Category: {item['category']}")
            print(f"   Rating: {item['rating']}/10")
            print(f"   Genres: {', '.join(item['genres'])}")
            print(f"   Year: {item['year']}")
            print(f"   Match Score: {score*100:.1f}%")
        
        print("\n" + "="*60 + "\n")


def get_user_preferences():
    """
    Interactively get user preferences
    """
    print("\n" + "="*60)
    print("WHAT ARE YOUR PREFERENCES?")
    print("="*60 + "\n")
    
    preferences = {}
    
    # Get preferred genres
    print("Available genres: sci-fi, action, drama, thriller, romance, crime, adventure")
    genres_input = input("Enter preferred genres (comma-separated): ").strip()
    if genres_input:
        preferences["genres"] = [g.strip().lower() for g in genres_input.split(",")]
    
    # Get preferred category
    print("\nAvailable categories: Sci-Fi, Drama, Action, Crime")
    category_input = input("Enter preferred category (or leave blank): ").strip()
    if category_input:
        preferences["category"] = category_input
    
    # Get minimum rating preference
    rating_input = input("\nMinimum rating (0-10, or leave blank): ").strip()
    if rating_input:
        try:
            preferences["min_rating"] = float(rating_input)
        except ValueError:
            print("Invalid rating, skipping...")
    
    # Get year range preference
    year_input = input("Preferred year range (e.g., 2000-2020, or leave blank): ").strip()
    if year_input:
        try:
            parts = year_input.split("-")
            min_year = int(parts[0].strip())
            max_year = int(parts[1].strip())
            preferences["year_range"] = (min_year, max_year)
        except (ValueError, IndexError):
            print("Invalid year range, skipping...")
    
    return preferences


def main():
    """
    Main function to run the recommendation system
    """
    system = RecommendationSystem()
    
    print("\n🎬 Welcome to the Simple Recommendation System! 🎬")
    
    while True:
        # Get user preferences
        user_prefs = get_user_preferences()
        
        if not user_prefs:
            print("Please provide at least one preference.")
            continue
        
        # Get recommendations
        recommendations = system.get_recommendations(user_prefs, num_recommendations=3)
        
        # Display recommendations
        system.display_recommendations(recommendations)
        
        # Ask if user wants more recommendations
        again = input("Would you like different recommendations? (yes/no): ").strip().lower()
        if again != "yes" and again != "y":
            print("\nThank you for using the Recommendation System! 👋")
            break


if __name__ == "__main__":
    main()
