# MongoDB Setup Guide for Movie Recommendation System

This guide explains how to set up MongoDB for use with the Movie Recommendation System.

## Prerequisites

1. MongoDB installed on your system
2. MongoDB service running
3. Network connectivity to MongoDB instance

## MongoDB Installation

### Windows

1. Download MongoDB Community Server from https://www.mongodb.com/try/download/community
2. Run the installer and follow the installation wizard
3. MongoDB will typically be installed as a Windows service and start automatically

### macOS

Using Homebrew:
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

### Linux (Ubuntu/Debian)

```bash
wget -qO - https://www.mongodb.org/static/pgp/server-5.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/5.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-5.0.list
sudo apt-get update
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
```

## Database and Collection Setup

The Movie Recommendation System will automatically create the necessary database and collections. By default, it uses:

- Database name: `movieRecDB`
- Collections:
  - `ratings` - Stores user-movie ratings
  - `userRecommendations` - Stores generated user recommendations
  - `movieRecommendations` - Stores generated movie recommendations

## Connection Configuration

The system is configured to connect to MongoDB at `mongodb://127.0.0.1/movieRecDB.ratings` by default. 

To change the connection settings, modify these lines in [MovieRecommendationSystem.scala](file:///C:/Users/ranji/Desktop/Apache%20spark/src/main/scala/MovieRecommendationSystem.scala):

```scala
.config("spark.mongodb.input.uri", "mongodb://your-host:port/database.collection")
.config("spark.mongodb.output.uri", "mongodb://your-host:port/database.collection")
```

## Verifying MongoDB Connection

To verify that MongoDB is running and accessible:

1. Open a terminal/command prompt
2. Run: `mongo` (or `mongosh` for newer versions)
3. You should see the MongoDB shell prompt

## Data Schema

### Ratings Collection
```json
{
  "userId": 1,
  "movieId": 1,
  "rating": 5.0
}
```

### Recommendations Collections
```json
{
  "userId": 1,
  "recommendations": [
    {
      "movieId": 2,
      "rating": 4.5
    },
    {
      "movieId": 3,
      "rating": 4.2
    }
  ]
}
```

## Troubleshooting

### Connection Issues
1. Ensure MongoDB service is running
2. Check firewall settings
3. Verify the connection URI in the application configuration
4. Confirm MongoDB is listening on the correct port (default: 27017)

### Authentication
If your MongoDB instance requires authentication, update the connection URI:
```
mongodb://username:password@host:port/database.collection
```

### Performance
For large datasets, consider:
1. Creating indexes on userId and movieId fields
2. Increasing MongoDB's memory allocation
3. Using MongoDB sharding for very large datasets

## Security Considerations

1. Enable authentication in production environments
2. Use strong passwords for database users
3. Restrict network access to MongoDB instances
4. Regularly update MongoDB to the latest stable version