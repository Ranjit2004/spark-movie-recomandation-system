import org.apache.spark.sql.SparkSession
import org.apache.spark.ml.recommendation.ALS
import org.apache.spark.ml.evaluation.RegressionEvaluator
import org.apache.spark.sql.DataFrame
import org.apache.spark.sql.functions._
import com.mongodb.spark._
import com.mongodb.spark.config._
import org.apache.spark.sql.types.{StructType, StructField, IntegerType, StringType, DoubleType}

object MovieRecommendationSystem {
  def main(args: Array[String]): Unit = {
    // Create Spark session with distributed processing configuration
    val spark = SparkSession.builder()
      .appName("Movie Recommendation System")
      .master("local[*]") // In a cluster environment, this would be your cluster manager
      .config("spark.sql.adaptive.enabled", "true")
      .config("spark.sql.adaptive.coalescePartitions.enabled", "true")
      .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer")
      .config("spark.mongodb.input.uri", "mongodb://127.0.0.1/movieRecDB.ratings")
      .config("spark.mongodb.output.uri", "mongodb://127.0.0.1/movieRecDB.ratings")
      .getOrCreate()

    import spark.implicits._

    try {
      // Load data
      val ratings = loadData(spark)
      
      // Split data into training and test sets
      val Array(trainingData, testData) = ratings.randomSplit(Array(0.8, 0.2))
      
      // Build the recommendation model using ALS
      val als = new ALS()
        .setMaxIter(10)
        .setRegParam(0.1)
        .setUserCol("userId")
        .setItemCol("movieId")
        .setRatingCol("rating")
        .setColdStartStrategy("drop")
      
      // Train the model
      val model = als.fit(trainingData)
      
      // Evaluate the model
      val predictions = model.transform(testData)
      val evaluator = new RegressionEvaluator()
        .setMetricName("rmse")
        .setLabelCol("rating")
        .setPredictionCol("prediction")
      
      val rmse = evaluator.evaluate(predictions)
      println(s"Root-mean-square error = $rmse")
      
      // Generate top 10 movie recommendations for each user
      val userRecs = model.recommendForAllUsers(10)
      
      // Generate top 10 user recommendations for each movie
      val movieRecs = model.recommendForAllItems(10)
      
      // Display recommendations for user 1
      println("\n=== Top 10 movie recommendations for user 1 ===")
      val user1Recs = userRecs.filter($"userId" === 1).collect()(0)
      val recommendedMovies = user1Recs.getAs[org.apache.spark.sql.Row]("recommendations")
      
      // Load movie titles
      val moviesDF = loadMoviesData(spark)
      
      println("Movie Title\t\t\t\tPredicted Rating")
      println("=" * 60)
      recommendedMovies.foreach { recommendation =>
        val movieId = recommendation.getAs[Int]("movieId")
        val rating = recommendation.getAs[Float]("rating")
        val movieTitle = moviesDF.filter($"movieId" === movieId).collect()(0).getAs[String]("title")
        println(f"$movieTitle%-40s\t$rating%.2f")
      }
      
      // Save recommendations to MongoDB
      saveToMongoDB(userRecs, "userRecommendations")
      saveToMongoDB(movieRecs, "movieRecommendations")
      
      println("\n✅ Recommendations saved to MongoDB")
      
    } catch {
      case e: Exception =>
        println(s"Error running recommendation system: ${e.getMessage}")
        e.printStackTrace()
    } finally {
      spark.stop()
    }
  }
  
  def loadData(spark: SparkSession): DataFrame = {
    try {
      // First try to load from MongoDB
      println("Attempting to load data from MongoDB...")
      val mongoData = MongoSpark.load(spark)
      
      if (mongoData.count() > 0) {
        println("Successfully loaded data from MongoDB")
        return mongoData
      } else {
        println("No data found in MongoDB, falling back to CSV files")
      }
    } catch {
      case e: Exception =>
        println(s"Could not connect to MongoDB: ${e.getMessage}")
        println("Falling back to CSV files")
    }
    
    // Fallback to CSV files
    try {
      // Load ratings data from CSV
      val ratings = spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv("data/ratings.csv")
      
      println("Successfully loaded data from CSV files")
      ratings
    } catch {
      case e: Exception =>
        println(s"Error loading CSV data: ${e.getMessage}, generating sample data")
        createSampleData(spark)
    }
  }
  
  def loadMoviesData(spark: SparkSession): DataFrame = {
    try {
      // Load movies data from CSV
      val movies = spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv("data/movies.csv")
      
      movies
    } catch {
      case e: Exception =>
        println(s"Error loading movies CSV data: ${e.getMessage}")
        // Return empty DataFrame with required schema
        spark.createDataFrame(
          spark.sparkContext.emptyRDD[org.apache.spark.sql.Row],
          StructType(Seq(
            StructField("movieId", IntegerType, true),
            StructField("title", StringType, true),
            StructField("genres", StringType, true),
            StructField("poster", StringType, true)
          ))
        )
    }
  }
  
  def createSampleData(spark: SparkSession): DataFrame = {
    import spark.implicits._
    
    // Create sample rating data
    val sampleRatings = Seq(
      (1, 1, 5.0), (1, 2, 3.0), (1, 3, 4.0),
      (2, 1, 4.0), (2, 2, 1.0), (2, 4, 5.0),
      (3, 2, 3.0), (3, 3, 5.0), (3, 5, 4.0),
      (4, 1, 5.0), (4, 4, 3.0), (4, 5, 2.0),
      (5, 1, 4.0), (5, 2, 3.0), (5, 6, 5.0),
      (6, 3, 4.0), (6, 4, 5.0), (6, 5, 3.0),
      (7, 1, 3.0), (7, 2, 4.0), (7, 7, 5.0),
      (8, 3, 5.0), (8, 4, 4.0), (8, 5, 3.0),
      (1, 9, 4.5), (1, 10, 4.0), (1, 12, 5.0),
      (2, 9, 3.5), (2, 11, 4.5), (2, 12, 4.0),
      (3, 10, 5.0), (3, 11, 4.0), (3, 13, 4.5),
      (4, 12, 5.0), (4, 14, 4.0), (4, 15, 4.5),
      (5, 11, 4.5), (5, 13, 3.5), (5, 16, 4.0),
      (6, 12, 4.5), (6, 14, 3.0), (6, 17, 5.0),
      (7, 13, 4.0), (7, 15, 5.0), (7, 18, 4.5),
      (8, 14, 3.5), (8, 16, 4.5), (8, 19, 5.0),
      (9, 9, 4.0), (9, 10, 4.5), (9, 15, 3.5), (9, 20, 5.0),
      (10, 11, 4.0), (10, 12, 4.5), (10, 17, 4.0), (10, 19, 4.5),
      (1, 21, 4.0), (2, 22, 4.5), (3, 23, 4.0), (4, 24, 3.5), (5, 25, 4.0),
      (6, 26, 4.5), (7, 27, 4.0), (8, 28, 3.5), (9, 29, 4.5), (10, 30, 4.0),
      (1, 31, 4.5), (2, 32, 4.0), (3, 33, 4.5), (4, 34, 4.0), (5, 35, 4.5),
      (6, 21, 3.5), (7, 22, 4.0), (8, 23, 3.5), (9, 24, 4.0), (10, 25, 4.5),
      (1, 36, 4.8), (2, 37, 4.9), (3, 38, 4.7), (4, 39, 4.6), (5, 40, 4.5),
      (6, 41, 4.3), (7, 42, 4.4), (8, 43, 4.2), (9, 44, 4.8), (10, 45, 4.9),
      (1, 46, 4.1), (2, 47, 4.3), (3, 48, 4.5), (4, 49, 4.2), (5, 50, 4.0),
      (6, 36, 4.6), (7, 37, 4.7), (8, 38, 4.4), (9, 39, 4.5), (10, 40, 4.3)
    ).toDF("userId", "movieId", "rating")
    
    println("Generated sample data with 50 movies and ratings from 10 users")
    sampleRatings
  }
  
  def saveToMongoDB(dataFrame: DataFrame, collectionName: String): Unit = {
    try {
      val writeConfig = WriteConfig(Map(
        "uri" -> s"mongodb://127.0.0.1/movieRecDB.$collectionName"
      ))
      MongoSpark.save(dataFrame, writeConfig)
    } catch {
      case e: Exception =>
        println(s"Warning: Could not save to MongoDB: ${e.getMessage}")
        println("Continuing without saving to MongoDB...")
    }
  }
}