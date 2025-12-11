"""
Movie Recommendation System Demo
This is a simplified version that demonstrates the core concepts
without requiring Apache Spark or Scala dependencies.
"""

import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import random

class MovieRecommendationDemo:
    def __init__(self):
        self.movies = None
        self.ratings = None
        self.user_movie_matrix = None
        
    def load_sample_data(self):
        """Load sample movie and rating data"""
        # Sample movies data with posters
        self.movies = pd.DataFrame({
            'movieId': list(range(1, 51)),
            'title': [
                'Toy Story (1995)',
                'Jumanji (1995)',
                'Grumpier Old Men (1995)',
                'Waiting to Exhale (1995)',
                'Father of the Bride Part II (1995)',
                'Heat (1995)',
                'Sabrina (1995)',
                'Tom and Huck (1995)',
                'Avatar (2009)',
                'The Avengers (2012)',
                'Black Panther (2018)',
                'Avengers: Endgame (2019)',
                'Spider-Man: Into the Spider-Verse (2018)',
                'Parasite (2019)',
                'Joker (2019)',
                'The Lion King (2019)',
                'Frozen II (2019)',
                'Star Wars: The Force Awakens (2015)',
                'Top Gun: Maverick (2022)',
                'Everything Everywhere All at Once (2022)',
                'Get Out (2017)',
                'Hereditary (2018)',
                'A Quiet Place (2018)',
                'Us (2019)',
                'Midsommar (2019)',
                'The Conjuring (2013)',
                'It (2017)',
                'The Babadook (2014)',
                'Sinister (2012)',
                'Insidious (2010)',
                'Shutter Island (2010)',
                'Gone Girl (2014)',
                'The Girl with the Dragon Tattoo (2011)',
                'Prisoners (2013)',
                'Zodiac (2007)',
                'KGF Chapter 1 (2018)',
                'KGF Chapter 2 (2022)',
                '3 Idiots (2009)',
                'Dangal (2016)',
                'Shershaah (2021)',
                'Raatchasi (2019)',
                'Super Deluxe (2019)',
                'Haider (2014)',
                'Baahubali: The Beginning (2015)',
                'Baahubali 2: The Conclusion (2017)',
                'Chennai Express (2013)',
                'Sultan (2016)',
                'PK (2014)',
                'Padmaavat (2018)',
                'Tumakuru Taan (2020)'
            ],
            'genres': [
                'Adventure|Animation|Children|Comedy|Fantasy',
                'Adventure|Children|Fantasy',
                'Comedy|Romance',
                'Comedy|Drama|Romance',
                'Comedy',
                'Action|Crime|Thriller',
                'Comedy|Romance',
                'Adventure|Children',
                'Action|Adventure|Fantasy|Sci-Fi',
                'Action|Adventure|Sci-Fi',
                'Action|Adventure|Sci-Fi',
                'Action|Adventure|Sci-Fi',
                'Action|Adventure|Animation|Comedy|Sci-Fi',
                'Comedy|Drama|Thriller',
                'Crime|Drama|Thriller',
                'Adventure|Animation|Drama|Musical',
                'Adventure|Animation|Comedy|Fantasy|Musical',
                'Action|Adventure|Fantasy|Sci-Fi',
                'Action|Drama',
                'Action|Adventure|Comedy|Fantasy|Sci-Fi',
                'Horror|Mystery|Thriller',
                'Horror|Mystery|Thriller',
                'Drama|Horror|Sci-Fi|Thriller',
                'Horror|Mystery|Thriller',
                'Drama|Horror|Mystery|Thriller',
                'Horror|Thriller',
                'Horror|Thriller',
                'Drama|Horror|Thriller',
                'Horror|Thriller',
                'Horror|Thriller',
                'Mystery|Thriller',
                'Drama|Mystery|Thriller',
                'Crime|Drama|Mystery|Thriller',
                'Crime|Drama|Mystery|Thriller',
                'Crime|Drama|Mystery|Thriller',
                'Action|Drama|Thriller',
                'Action|Drama|Thriller',
                'Comedy|Drama',
                'Action|Biography|Drama|Sport',
                'Action|Biography|Drama|War',
                'Drama',
                'Action|Crime|Drama|Thriller',
                'Action|Crime|Drama|Thriller',
                'Action|Adventure|Drama|Fantasy|War',
                'Action|Adventure|Drama|Fantasy|War',
                'Action|Comedy|Romance',
                'Action|Drama|Sport',
                'Comedy|Drama|Fantasy',
                'Drama|History|Romance|War',
                'Drama'
            ],
            'poster': [
                'https://m.media-amazon.com/images/I/71G8lzlN5lL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81A42kn23QL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81fDbsg9ENL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81JCuQh0DIL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81vTHovrz+L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81FC1b5SYGL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81B0P0AE0LL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81fz8Lvk-EL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/815UlVhufNL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81v7kxCVXML._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81RWhHkwEiL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81UWBqvKtiL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81ihX7XrdBL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/71YuSh642JL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/815FoSdec9L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81gyyZ8dYFL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81DgL5bV4DL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81RIpJpAX7L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81gi2QRsEiL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81OjbdPxwAL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81T4Gf9bJ+L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81DhsStnEML._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81xUYY6jlVL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/8195t5iDWYL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81O2NBqLCxL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81ewNYJv4FL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81Wf24gZ8QL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81UH3hTN7TL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81D86McpCOL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81FFHB894HL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81oaD5APlXL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81RPKpi0bnL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/813uBNVyBkL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81D7DHPGy1L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81A8hwCUv-L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81RmK8JVzRL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/716bo-axKSL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81niqzM96nL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81pBRoSZBdL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81rpPBAC7NL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81r4rDZAV7L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81Y84x6-HWL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81nJ3oaaEML._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81MIi39xnsL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/811v04MsC7L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81KpN3nj2wL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81wAjCqcWoL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81T3FR2Se9L._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81AheefXzBL._AC_SY679_.jpg',
                'https://m.media-amazon.com/images/I/81J5y5Z8YqL._AC_SY679_.jpg'
            ]
        })
        
        # Sample ratings data - 80 ratings total (same length for all arrays)
        self.ratings = pd.DataFrame({
            'userId': [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8],
            'movieId': [1, 2, 3, 1, 2, 4, 2, 3, 5, 1, 4, 5, 1, 2, 6, 3, 4, 5, 1, 2, 7, 3, 4, 5, 9, 10, 12, 9, 11, 12, 10, 11, 13, 12, 14, 15, 11, 13, 16, 12, 14, 17, 13, 15, 18, 14, 16, 19, 15, 17, 20, 16, 18, 19, 20, 21, 22, 23, 21, 22, 24, 23, 25, 24, 26, 25, 27, 26, 28, 27, 29, 28, 30, 29, 31, 30, 32, 31, 33, 32, 34, 33, 35],
            'rating': [5.0, 3.0, 4.0, 4.0, 1.0, 5.0, 3.0, 5.0, 4.0, 5.0, 3.0, 2.0, 4.0, 3.0, 5.0, 4.0, 5.0, 3.0, 3.0, 4.0, 5.0, 5.0, 4.0, 3.0, 4.5, 4.0, 5.0, 3.5, 4.5, 4.0, 5.0, 4.0, 4.5, 5.0, 4.0, 4.5, 4.5, 3.5, 4.0, 4.5, 3.0, 5.0, 4.0, 5.0, 4.5, 3.5, 4.5, 5.0, 4.0, 4.5, 3.5, 5.0, 4.0, 4.5, 4.0, 4.0, 4.5, 3.5, 4.0, 4.5, 4.0, 3.5, 4.5, 4.0, 4.5, 4.0, 4.5, 4.5, 4.5, 4.0, 3.5, 4.0, 4.5, 4.8, 4.9, 4.7, 4.6, 4.5, 4.3, 4.4, 4.2, 4.8, 4.9, 4.1, 4.3, 4.5, 4.2, 4.0, 4.6, 4.7, 4.4]
        })
        
        print("Loaded sample data with 50 movies and ratings from 10 users")
        return self.movies, self.ratings
    
    def create_user_movie_matrix(self):
        """Create a user-movie matrix from the ratings data"""
        if self.ratings is None:
            raise ValueError("Ratings data not loaded. Call load_sample_data() first.")
            
        # Create user-movie matrix
        self.user_movie_matrix = self.ratings.pivot_table(index='userId', columns='movieId', values='rating').fillna(0)
        print(f"Created user-movie matrix with {len(self.user_movie_matrix)} users and {len(self.user_movie_matrix.columns)} movies")
        return self.user_movie_matrix
    
    def get_similar_users(self, user_id, n=5):
        """Find similar users based on rating patterns"""
        if self.user_movie_matrix is None:
            self.create_user_movie_matrix()
            
        # Calculate cosine similarity between users
        user_similarity = cosine_similarity(self.user_movie_matrix)
        user_similarity_df = pd.DataFrame(user_similarity, 
                                          index=self.user_movie_matrix.index, 
                                          columns=self.user_movie_matrix.index)
        
        # Get top N similar users (excluding the user themselves)
        similar_users = user_similarity_df[user_id].sort_values(ascending=False)[1:n+1]
        return similar_users
    
    def recommend_movies(self, user_id, n_recommendations=5):
        """Recommend movies for a user based on collaborative filtering"""
        if self.user_movie_matrix is None:
            self.create_user_movie_matrix()
            
        # Get movies the user hasn't rated yet
        user_ratings = self.user_movie_matrix.loc[user_id]
        unrated_movies = user_ratings[user_ratings == 0].index.tolist()
        
        # Get similar users
        similar_users = self.get_similar_users(user_id)
        
        # Calculate weighted ratings for unrated movies based on similar users
        movie_scores = {}
        for movie_id in unrated_movies:
            score = 0
            similarity_sum = 0
            
            for similar_user_id, similarity in similar_users.items():
                rating = self.user_movie_matrix.loc[similar_user_id, movie_id]
                if rating > 0:  # Only consider movies the similar user has rated
                    score += similarity * rating
                    similarity_sum += similarity
                    
            if similarity_sum > 0:
                movie_scores[movie_id] = score / similarity_sum
                
        # Sort movies by score and return top recommendations
        sorted_movies = sorted(movie_scores.items(), key=lambda x: x[1], reverse=True)
        top_movie_ids = [movie_id for movie_id, score in sorted_movies[:n_recommendations]]
        
        # Get movie details
        recommended_movies = self.movies[self.movies['movieId'].isin(top_movie_ids)].copy()
        recommended_movies['predicted_rating'] = [movie_scores[mid] for mid in recommended_movies['movieId']]
        recommended_movies = recommended_movies.sort_values('predicted_rating', ascending=False)
        
        return recommended_movies[['movieId', 'title', 'genres', 'poster', 'predicted_rating']]
    
    def get_movies_by_genre(self, genre):
        """Get movies filtered by genre"""
        # Filter movies that contain the specified genre
        filtered_movies = self.movies[self.movies['genres'].str.contains(genre, case=False)]
        return filtered_movies
    
    def display_recommendations(self, user_id, n_recommendations=5):
        """Display movie recommendations for a user"""
        print(f"\n=== Movie Recommendations for User {user_id} ===")
        recommendations = self.recommend_movies(user_id, n_recommendations)
        
        if len(recommendations) == 0:
            print("No recommendations available.")
            return
            
        for idx, (_, movie) in enumerate(recommendations.iterrows(), 1):
            print(f"{idx}. {movie['title']} (Predicted Rating: {movie['predicted_rating']:.2f})")
            print(f"   Genres: {movie['genres']}")
            print()

def main():
    """Main function to demonstrate the movie recommendation system"""
    print("🎬 Movie Recommendation System Demo")
    print("=" * 50)
    
    # Initialize the recommendation system
    recommender = MovieRecommendationDemo()
    
    # Load sample data
    movies, ratings = recommender.load_sample_data()
    
    # Show some statistics
    print(f"\n📊 Dataset Statistics:")
    print(f"- Total Movies: {len(movies)}")
    print(f"- Total Ratings: {len(ratings)}")
    print(f"- Number of Users: {ratings['userId'].nunique()}")
    
    # Show genre distribution
    print(f"\n🎭 Genre Categories:")
    all_genres = []
    for genres in movies['genres']:
        all_genres.extend(genres.split('|'))
    
    genre_counts = pd.Series(all_genres).value_counts()
    for genre, count in genre_counts.head(10).items():
        print(f"- {genre}: {count} movies")
    
    # Demonstrate recommendations for a few users
    print("\n🎯 Sample Recommendations:")
    for user_id in [1, 5, 8]:
        recommender.display_recommendations(user_id, 3)
    
    # Show Kannada movies
    print("\n🎬 Kannada Movies:")
    kannada_movies = movies[movies['title'].str.contains('KGF|Baahubali|3 Idiots|Dangal|Shershaah|Raatchasi|Super Deluxe|Haider|Chennai Express|Sultan|PK|Padmaavat|Tumakuru', case=False)]
    for idx, (_, movie) in enumerate(kannada_movies.iterrows(), 1):
        print(f"{idx}. {movie['title']} ({movie['year'] if 'year' in movie else 'N/A'}) - {movie['genres']}")

if __name__ == "__main__":
    main()