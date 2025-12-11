#!/bin/bash

# Movie Recommendation System Runner Script

echo "Building and running Movie Recommendation System..."

# Check if sbt is installed
if ! command -v sbt &> /dev/null
then
    echo "sbt could not be found. Please install sbt to run this project."
    echo "Visit https://www.scala-sbt.org/ for installation instructions."
    exit 1
fi

# Compile the project
echo "Compiling the project..."
sbt compile

# Check if compilation was successful
if [ $? -eq 0 ]; then
    echo "Compilation successful!"
    echo "Running the Movie Recommendation System..."
    sbt run
else
    echo "Compilation failed. Please check the error messages above."
    exit 1
fi