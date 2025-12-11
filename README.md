<<<<<<< HEAD
# Movie Recommendation System using Apache Spark with MongoDB Integration

This project demonstrates a movie recommendation system built using Apache Spark's MLlib library with MongoDB integration. It uses the Alternating Least Squares (ALS) algorithm to provide collaborative filtering based recommendations and stores data persistently in MongoDB.

## Prerequisites

- Java 8 or higher
- Scala 2.12.x
- SBT (Scala Build Tool)
- MongoDB 3.0 or higher

## Project Structure

```
├── build.sbt              # SBT build configuration
├── src/main/scala/MovieRecommendationSystem.scala  # Main application
├── MONGODB_SETUP.md       # MongoDB setup guide
├── run.sh                 # Unix/Linux runner script
└── run.bat                # Windows runner script
```

## Dependencies

- Apache Spark Core 3.3.0
- Apache Spark SQL 3.3.0
- Apache Spark MLlib 3.3.0
- MongoDB Spark Connector 3.0.1

## MongoDB Setup

Follow the instructions in [MONGODB_SETUP.md](MONGODB_SETUP.md) to install and configure MongoDB for this project.

## How to Run

### Method 1: Using SBT
1. Compile the project:
   ```
   sbt compile
   ```

2. Run the application:
   ```
   sbt run
   ```

### Method 2: Using the provided scripts
On Windows:
```
run.bat
```

On Unix/Linux/Mac:
```
./run.sh
```

## How It Works

The system uses the ALS (Alternating Least Squares) algorithm which is a popular collaborative filtering technique. It works by:

1. Attempting to load existing data from MongoDB
2. If no data exists, generating sample data for demonstration
3. Creating a user-item matrix from rating data
4. Decomposing this matrix into two lower-dimensional matrices (user-feature and item-feature)
5. Using these matrices to predict missing ratings
6. Recommending items with the highest predicted ratings
7. Storing all data and recommendations in MongoDB for future use

In a production environment, you would load data from larger datasets and connect to a MongoDB instance.

## Output

The program will display:
- Data loading status (MongoDB or sample data)
- Loaded rating data
- Model evaluation metrics (RMSE)
- Top recommendations for each user
- Top recommendations for each movie
- Sample personalized recommendations with movie titles
- Data storage status in MongoDB

## Algorithm Details

The ALS algorithm in Spark MLlib implements collaborative filtering using alternating least squares:
- It handles the sparsity of the user-item matrix by using implicit feedback
- It minimizes the regularized squared error function
- It can handle cold-start problems with configurable strategies

## MongoDB Integration

The system automatically:
- Attempts to load data from MongoDB on startup
- Stores generated ratings data in the `ratings` collection
- Stores user recommendations in the `userRecommendations` collection
- Stores movie recommendations in the `movieRecommendations` collection
- Falls back to sample data generation if MongoDB is unavailable
=======
# spark-movie-recomandation-system
website
>>>>>>> 0fa86799a83f4ec969f6b624be837c081cb59f81
