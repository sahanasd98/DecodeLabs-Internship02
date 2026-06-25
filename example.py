"""
Simple Example: Demonstrating the Recommendation System
Shows how to use the system programmatically without user interaction
"""

from recommendation_system import RecommendationSystem

def example_1_basic_recommendations():
    """Example 1: Get recommendations based on genre preference"""
    print("\n" + "="*60)
    print("EXAMPLE 1: Sci-Fi Lovers")
    print("="*60)
    
    system = RecommendationSystem()
    
    # User prefers sci-fi movies
    user_prefs = {
        "genres": ["sci-fi", "action"],
        "min_rating": 8.5
    }
    
    recommendations = system.get_recommendations(user_prefs, num_recommendations=3)
    system.display_recommendations(recommendations)


def example_2_drama_preference():
    """Example 2: Get recommendations for drama lovers"""
    print("\n" + "="*60)
    print("EXAMPLE 2: Drama Enthusiasts")
    print("="*60)
    
    system = RecommendationSystem()
    
    # User prefers drama with high ratings
    user_prefs = {
        "category": "Drama",
        "min_rating": 8.7,
        "genres": ["drama"]
    }
    
    recommendations = system.get_recommendations(user_prefs, num_recommendations=3)
    system.display_recommendations(recommendations)


def example_3_specific_taste():
    """Example 3: Complex preference matching"""
    print("\n" + "="*60)
    print("EXAMPLE 3: Crime Thriller Fan")
    print("="*60)
    
    system = RecommendationSystem()
    
    # User has specific preferences
    user_prefs = {
        "genres": ["crime", "thriller", "action"],
        "min_rating": 8.8,
        "year_range": (1990, 2015)
    }
    
    recommendations = system.get_recommendations(user_prefs, num_recommendations=4)
    system.display_recommendations(recommendations)


def example_4_excluding_watched():
    """Example 4: Get recommendations while excluding already watched movies"""
    print("\n" + "="*60)
    print("EXAMPLE 4: Excluding Already Watched Items")
    print("="*60)
    
    system = RecommendationSystem()
    
    user_prefs = {
        "genres": ["action", "sci-fi"],
        "min_rating": 8.0
    }
    
    # Already watched these movies
    watched_ids = [1, 2]  # The Matrix, Inception
    
    recommendations = system.get_recommendations(
        user_prefs, 
        num_recommendations=3,
        exclude_ids=watched_ids
    )
    system.display_recommendations(recommendations)


if __name__ == "__main__":
    print("\n🎬 RECOMMENDATION SYSTEM - EXAMPLES 🎬\n")
    
    example_1_basic_recommendations()
    example_2_drama_preference()
    example_3_specific_taste()
    example_4_excluding_watched()
    
    print("\n" + "="*60)
    print("✅ Examples completed!")
    print("="*60)
    print("\nTo run the interactive version:")
    print("  python recommendation_system.py")
    print("\nTo see more examples:")
    print("  python example.py")
    print("="*60 + "\n")
