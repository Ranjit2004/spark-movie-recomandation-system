// Sample movie data with poster images
const movies = [
    { id: 1, title: "Toy Story (1995)", year: 1995, genre: "Adventure|Animation|Children|Comedy|Fantasy", poster: "posters/movie_1.jpg" },
    { id: 2, title: "Jumanji (1995)", year: 1995, genre: "Adventure|Children|Fantasy", poster: "posters/movie_2.jpg" },
    { id: 3, title: "Grumpier Old Men (1995)", year: 1995, genre: "Comedy|Romance", poster: "posters/movie_3.jpg" },
    { id: 4, title: "Waiting to Exhale (1995)", year: 1995, genre: "Comedy|Drama|Romance", poster: "posters/movie_4.jpg" },
    { id: 5, title: "Father of the Bride Part II (1995)", year: 1995, genre: "Comedy", poster: "posters/movie_5.jpg" },
    { id: 6, title: "Heat (1995)", year: 1995, genre: "Action|Crime|Thriller", poster: "posters/movie_6.jpg" },
    { id: 7, title: "Sabrina (1995)", year: 1995, genre: "Comedy|Romance", poster: "posters/movie_7.jpg" },
    { id: 8, title: "Tom and Huck (1995)", year: 1995, genre: "Adventure|Children", poster: "posters/movie_8.jpg" },
    { id: 9, title: "Avatar (2009)", year: 2009, genre: "Action|Adventure|Fantasy|Sci-Fi", poster: "posters/movie_9.jpg" },
    { id: 10, title: "The Avengers (2012)", year: 2012, genre: "Action|Adventure|Sci-Fi", poster: "posters/movie_10.jpg" },
    { id: 11, title: "Black Panther (2018)", year: 2018, genre: "Action|Adventure|Sci-Fi", poster: "posters/movie_11.jpg" },
    { id: 12, title: "Avengers: Endgame (2019)", year: 2019, genre: "Action|Adventure|Sci-Fi", poster: "posters/movie_12.jpg" },
    { id: 13, title: "Spider-Man: Into the Spider-Verse (2018)", year: 2018, genre: "Action|Adventure|Animation|Comedy|Sci-Fi", poster: "posters/movie_13.jpg" },
    { id: 14, title: "Parasite (2019)", year: 2019, genre: "Comedy|Drama|Thriller", poster: "posters/movie_14.jpg" },
    { id: 15, title: "Joker (2019)", year: 2019, genre: "Crime|Drama|Thriller", poster: "posters/movie_15.jpg" },
    { id: 16, title: "The Lion King (2019)", year: 2019, genre: "Adventure|Animation|Drama|Musical", poster: "posters/movie_16.jpg" },
    { id: 17, title: "Frozen II (2019)", year: 2019, genre: "Adventure|Animation|Comedy|Fantasy|Musical", poster: "posters/movie_17.jpg" },
    { id: 18, title: "Star Wars: The Force Awakens (2015)", year: 2015, genre: "Action|Adventure|Fantasy|Sci-Fi", poster: "posters/movie_18.jpg" },
    { id: 19, title: "Top Gun: Maverick (2022)", year: 2022, genre: "Action|Drama", poster: "posters/movie_19.jpg" },
    { id: 20, title: "Everything Everywhere All at Once (2022)", year: 2022, genre: "Action|Adventure|Comedy|Fantasy|Sci-Fi", poster: "posters/movie_20.jpg" },
    { id: 21, title: "Get Out (2017)", year: 2017, genre: "Horror|Mystery|Thriller", poster: "posters/movie_21.jpg" },
    { id: 22, title: "Hereditary (2018)", year: 2018, genre: "Horror|Mystery|Thriller", poster: "posters/movie_22.jpg" },
    { id: 23, title: "A Quiet Place (2018)", year: 2018, genre: "Drama|Horror|Sci-Fi|Thriller", poster: "posters/movie_23.jpg" },
    { id: 24, title: "Us (2019)", year: 2019, genre: "Horror|Mystery|Thriller", poster: "posters/movie_24.jpg" },
    { id: 25, title: "Midsommar (2019)", year: 2019, genre: "Drama|Horror|Mystery|Thriller", poster: "posters/movie_25.jpg" },
    { id: 26, title: "The Conjuring (2013)", year: 2013, genre: "Horror|Thriller", poster: "posters/movie_26.jpg" },
    { id: 27, title: "It (2017)", year: 2017, genre: "Horror|Thriller", poster: "posters/movie_27.jpg" },
    { id: 28, title: "The Babadook (2014)", year: 2014, genre: "Drama|Horror|Thriller", poster: "posters/movie_28.jpg" },
    { id: 29, title: "Sinister (2012)", year: 2012, genre: "Horror|Thriller", poster: "posters/movie_29.jpg" },
    { id: 30, title: "Insidious (2010)", year: 2010, genre: "Horror|Thriller", poster: "posters/movie_30.jpg" },
    { id: 31, title: "Shutter Island (2010)", year: 2010, genre: "Mystery|Thriller", poster: "posters/movie_31.jpg" },
    { id: 32, title: "Gone Girl (2014)", year: 2014, genre: "Drama|Mystery|Thriller", poster: "posters/movie_32.jpg" },
    { id: 33, title: "The Girl with the Dragon Tattoo (2011)", year: 2011, genre: "Crime|Drama|Mystery|Thriller", poster: "posters/movie_33.jpg" },
    { id: 34, title: "Prisoners (2013)", year: 2013, genre: "Crime|Drama|Mystery|Thriller", poster: "posters/movie_34.jpg" },
    { id: 35, title: "Zodiac (2007)", year: 2007, genre: "Crime|Drama|Mystery|Thriller", poster: "posters/movie_35.jpg" },
    { id: 36, title: "KGF Chapter 1 (2018)", year: 2018, genre: "Action|Drama|Thriller", poster: "posters/movie_36.jpg" },
    { id: 37, title: "KGF Chapter 2 (2022)", year: 2022, genre: "Action|Drama|Thriller", poster: "posters/movie_37.jpg" },
    { id: 38, title: "3 Idiots (2009)", year: 2009, genre: "Comedy|Drama", poster: "posters/movie_38.jpg" },
    { id: 39, title: "Dangal (2016)", year: 2016, genre: "Action|Biography|Drama|Sport", poster: "posters/movie_39.jpg" },
    { id: 40, title: "Shershaah (2021)", year: 2021, genre: "Action|Biography|Drama|War", poster: "posters/movie_40.jpg" },
    { id: 41, title: "Raatchasi (2019)", year: 2019, genre: "Drama", poster: "posters/movie_41.jpg" },
    { id: 42, title: "Super Deluxe (2019)", year: 2019, genre: "Action|Crime|Drama|Thriller", poster: "posters/movie_42.jpg" },
    { id: 43, title: "Haider (2014)", year: 2014, genre: "Action|Crime|Drama|Thriller", poster: "posters/movie_43.jpg" },
    { id: 44, title: "Baahubali: The Beginning (2015)", year: 2015, genre: "Action|Adventure|Drama|Fantasy|War", poster: "posters/movie_44.jpg" },
    { id: 45, title: "Baahubali 2: The Conclusion (2017)", year: 2017, genre: "Action|Adventure|Drama|Fantasy|War", poster: "posters/movie_45.jpg" },
    { id: 46, title: "Chennai Express (2013)", year: 2013, genre: "Action|Comedy|Romance", poster: "posters/movie_46.jpg" },
    { id: 47, title: "Sultan (2016)", year: 2016, genre: "Action|Drama|Sport", poster: "posters/movie_47.jpg" },
    { id: 48, title: "PK (2014)", year: 2014, genre: "Comedy|Drama|Fantasy", poster: "posters/movie_48.jpg" },
    { id: 49, title: "Padmaavat (2018)", year: 2018, genre: "Drama|History|Romance|War", poster: "posters/movie_49.jpg" },
    { id: 50, title: "Tumakuru Taan (2020)", year: 2020, genre: "Drama", poster: "posters/movie_50.jpg" }
];

// User ratings storage
let userRatings = {};

// DOM Elements
const moviesGrid = document.getElementById('moviesGrid');
const genreMoviesGrid = document.getElementById('genreMoviesGrid');
const recommendationsGrid = document.getElementById('recommendationsGrid');
const ratedCountElement = document.getElementById('ratedCount');
const favoriteGenresElement = document.getElementById('favoriteGenres');

// Initialize the app
document.addEventListener('DOMContentLoaded', () => {
    displayMovies(movies); // Display all movies
    displayGenreMovies(movies); // Display all movies in genre section
    displayRegionalMovies(); // Display regional movies
    displayHorrorMovies(); // Display horror & thriller movies
    updateProfile();
    setupNavigation(); // Setup smooth scrolling for navigation links
});

// Setup smooth scrolling for navigation links
function setupNavigation() {
    // Handle anchor links in navigation
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            if (href === '#') return;
            
            e.preventDefault();
            const targetId = href.substring(1);
            const targetElement = document.getElementById(targetId);
            
            if (targetElement) {
                targetElement.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

// Display movies in the rating section
function displayMovies(moviesToShow) {
    moviesGrid.innerHTML = '';
    
    moviesToShow.forEach(movie => {
        const movieCard = document.createElement('div');
        movieCard.className = 'movie-card';
        movieCard.innerHTML = `
            <img src="${movie.poster}" alt="${movie.title}" class="movie-poster" onerror="this.src='posters/placeholder.jpg'">
            <div class="movie-info">
                <h3>${movie.title}</h3>
                <p>${movie.genre}</p>
                <div class="rating-stars" data-movie-id="${movie.id}">
                    ${generateStars(0)}
                </div>
            </div>
        `;
        moviesGrid.appendChild(movieCard);
    });
    
    // Add event listeners to stars
    document.querySelectorAll('.rating-stars').forEach(starsContainer => {
        const stars = starsContainer.querySelectorAll('i');
        
        // Click handler
        stars.forEach((star, index) => {
            star.addEventListener('click', () => {
                const movieId = parseInt(starsContainer.dataset.movieId);
                rateMovie(movieId, index + 1);
                updateStars(starsContainer, index + 1);
            });
            
            // Hover effect
            star.addEventListener('mouseenter', () => {
                highlightStars(starsContainer, index + 1);
            });
        });
        
        // Reset on mouse leave
        starsContainer.addEventListener('mouseleave', () => {
            const movieId = parseInt(starsContainer.dataset.movieId);
            const currentRating = userRatings[movieId] || 0;
            updateStars(starsContainer, currentRating);
        });
    });
}

// Highlight stars on hover
function highlightStars(starsContainer, rating) {
    const stars = starsContainer.querySelectorAll('i');
    stars.forEach((star, index) => {
        if (index < rating) {
            star.style.color = '#ffd700';
            star.style.transform = 'scale(1.1)';
            star.style.transition = 'all 0.2s ease';
        } else {
            star.style.color = '';
            star.style.transform = '';
        }
    });
}

// Display movies in the genre section
function displayGenreMovies(moviesToShow) {
    genreMoviesGrid.innerHTML = '';
    
    moviesToShow.forEach(movie => {
        const movieCard = document.createElement('div');
        movieCard.className = 'movie-card';
        movieCard.innerHTML = `
            <img src="${movie.poster}" alt="${movie.title}" class="movie-poster" onerror="this.src='posters/placeholder.jpg'">
            <div class="movie-info">
                <h3>${movie.title}</h3>
                <p>${movie.genre}</p>
            </div>
        `;
        genreMoviesGrid.appendChild(movieCard);
    });
}

// Generate star icons for rating
function generateStars(rating) {
    let starsHTML = '';
    for (let i = 1; i <= 5; i++) {
        if (i <= rating) {
            starsHTML += '<i class="fas fa-star"></i>';
        } else {
            starsHTML += '<i class="far fa-star"></i>';
        }
    }
    return starsHTML;
}

// Update star display
function updateStars(starsContainer, rating) {
    const stars = starsContainer.querySelectorAll('i');
    stars.forEach((star, index) => {
        // Reset styles
        star.style.color = '';
        star.style.transform = '';
        star.style.transition = '';
        
        if (index < rating) {
            star.classList.remove('far');
            star.classList.add('fas');
            star.style.color = '#ffd700';
        } else {
            star.classList.remove('fas');
            star.classList.add('far');
        }
    });
}

// Rate a movie
function rateMovie(movieId, rating) {
    userRatings[movieId] = rating;
    updateProfile();
}

// Submit ratings and generate recommendations
function submitRatings() {
    if (Object.keys(userRatings).length === 0) {
        alert('Please rate at least one movie!');
        return;
    }
    
    // In a real app, this would send the ratings to a server
    // For this demo, we'll generate fake recommendations
    generateRecommendations();
    
    // Scroll to recommendations section
    scrollToSection('recommendations');
}

// Generate recommendations based on user ratings
function generateRecommendations() {
    recommendationsGrid.innerHTML = '';
    
    // Get movies the user hasn't rated yet
    const unratedMovies = movies.filter(movie => !userRatings[movie.id]);
    
    if (unratedMovies.length === 0) {
        recommendationsGrid.innerHTML = `
            <div class="placeholder-message">
                <i class="fas fa-check-circle"></i>
                <p>You've rated all available movies! Great job!</p>
            </div>
        `;
        return;
    }
    
    // Calculate user's favorite genres from their ratings
    const genreCounts = {};
    Object.keys(userRatings).forEach(movieId => {
        const movie = movies.find(m => m.id == movieId);
        if (movie && userRatings[movieId] >= 4) { // Only consider highly rated movies
            const genres = movie.genre.split('|');
            genres.forEach(genre => {
                genreCounts[genre] = (genreCounts[genre] || 0) + userRatings[movieId];
            });
        }
    });
    
    // Score movies based on genre match
    const scoredMovies = unratedMovies.map(movie => {
        let score = 0;
        const movieGenres = movie.genre.split('|');
        movieGenres.forEach(genre => {
            if (genreCounts[genre]) {
                score += genreCounts[genre];
            }
        });
        return { movie, score };
    });
    
    // Sort by score and get top recommendations
    scoredMovies.sort((a, b) => b.score - a.score);
    const recommendations = scoredMovies.slice(0, 8).map(item => item.movie);
    
    // If we don't have enough scored movies, fill with random ones
    if (recommendations.length < 8) {
        const remaining = unratedMovies.filter(m => !recommendations.includes(m));
        const shuffled = [...remaining].sort(() => 0.5 - Math.random());
        recommendations.push(...shuffled.slice(0, 8 - recommendations.length));
    }
    
    recommendations.forEach(movie => {
        const recommendationCard = document.createElement('div');
        recommendationCard.className = 'recommendation-card';
        recommendationCard.innerHTML = `
            <img src="${movie.poster}" alt="${movie.title}" class="recommendation-poster" onerror="this.src='posters/placeholder.jpg'">
            <div class="recommendation-info">
                <h3>${movie.title}</h3>
                <p>${movie.genre}</p>
                <div class="rating">
                    <i class="fas fa-star"></i>
                    <span>${(Math.random() * 1.5 + 3.5).toFixed(1)}</span>
                </div>
            </div>
        `;
        recommendationsGrid.appendChild(recommendationCard);
    });
}

// Clear all ratings
function clearRatings() {
    if (Object.keys(userRatings).length === 0) {
        alert('No ratings to clear!');
        return;
    }
    
    if (confirm('Are you sure you want to clear all your ratings?')) {
        userRatings = {};
        
        // Reset all star displays
        document.querySelectorAll('.rating-stars').forEach(starsContainer => {
            updateStars(starsContainer, 0);
        });
        
        // Clear recommendations
        recommendationsGrid.innerHTML = `
            <div class="placeholder-message">
                <i class="fas fa-star"></i>
                <p>Rate some movies to get personalized recommendations!</p>
            </div>
        `;
        
        updateProfile();
        alert('All ratings cleared!');
    }
}

// Update user profile section
function updateProfile() {
    ratedCountElement.textContent = Object.keys(userRatings).length;
    
    // Calculate favorite genres
    if (Object.keys(userRatings).length > 0) {
        const genreCounts = {};
        
        Object.keys(userRatings).forEach(movieId => {
            const movie = movies.find(m => m.id == movieId);
            if (movie) {
                const genres = movie.genre.split('|');
                genres.forEach(genre => {
                    genreCounts[genre] = (genreCounts[genre] || 0) + 1;
                });
            }
        });
        
        // Sort genres by count and get top 3
        const sortedGenres = Object.entries(genreCounts)
            .sort((a, b) => b[1] - a[1])
            .slice(0, 3)
            .map(entry => entry[0]);
        
        favoriteGenresElement.textContent = sortedGenres.join(', ');
    } else {
        favoriteGenresElement.textContent = '-';
    }
}

// Filter movies by genre
function filterByGenre(genre, buttonElement) {
    // Update active tab
    document.querySelectorAll('.genre-tab').forEach(tab => {
        tab.classList.remove('active');
    });
    if (buttonElement) {
        buttonElement.classList.add('active');
    }
    
    if (genre === 'all') {
        displayGenreMovies(movies);
    } else {
        const filteredMovies = movies.filter(movie => 
            movie.genre.toLowerCase().includes(genre.toLowerCase())
        );
        displayGenreMovies(filteredMovies);
    }
}

// Display horror & thriller movies
function displayHorrorMovies() {
    const horrorMovies = movies.filter(movie => {
        const genre = movie.genre.toLowerCase();
        return genre.includes('horror') || genre.includes('thriller');
    });
    
    const horrorGrid = document.getElementById('horrorMoviesGrid');
    if (horrorGrid) {
        horrorGrid.innerHTML = '';
        // Show first 8 horror/thriller movies
        horrorMovies.slice(0, 8).forEach(movie => {
            const movieCard = document.createElement('div');
            movieCard.className = 'movie-card featured';
            movieCard.innerHTML = `
                <img src="${movie.poster}" alt="${movie.title}" onerror="this.src='posters/placeholder.jpg'">
                <div class="movie-info">
                    <h3>${movie.title}</h3>
                    <p>${movie.genre}</p>
                    <div class="rating">
                        <i class="fas fa-star"></i>
                        <span>${(Math.random() * 1.5 + 3.5).toFixed(1)}</span>
                    </div>
                </div>
            `;
            horrorGrid.appendChild(movieCard);
        });
    }
}

// Display regional movies
function displayRegionalMovies() {
    // Regional movies are typically Indian movies (KGF, Baahubali, etc.)
    const regionalMovies = movies.filter(movie => {
        const title = movie.title.toLowerCase();
        return title.includes('kgf') || title.includes('baahubali') || 
               title.includes('dangal') || title.includes('shershaah') ||
               title.includes('3 idiots') || title.includes('chennai express') ||
               title.includes('sultan') || title.includes('pk') ||
               title.includes('padmaavat') || title.includes('tumakuru') ||
               title.includes('raatchasi') || title.includes('super deluxe') ||
               title.includes('haider');
    });
    
    const regionalGrid = document.querySelector('.regional-showcase .featured-movies-grid');
    if (regionalGrid) {
        regionalGrid.innerHTML = '';
        regionalMovies.forEach(movie => {
            const movieCard = document.createElement('div');
            movieCard.className = 'movie-card featured';
            movieCard.innerHTML = `
                <img src="${movie.poster}" alt="${movie.title}" onerror="this.src='posters/placeholder.jpg'">
                <div class="movie-info">
                    <h3>${movie.title}</h3>
                    <p>${movie.genre}</p>
                    <div class="rating">
                        <i class="fas fa-star"></i>
                        <span>${(Math.random() * 1.5 + 3.5).toFixed(1)}</span>
                    </div>
                </div>
            `;
            regionalGrid.appendChild(movieCard);
        });
    }
}

// Filter by region
function filterByRegion(region, buttonElement) {
    // Update active tab
    document.querySelectorAll('.regional-tab').forEach(tab => {
        tab.classList.remove('active');
    });
    if (buttonElement) {
        buttonElement.classList.add('active');
    }
    
    const regionalGrid = document.querySelector('.regional-showcase .featured-movies-grid');
    if (!regionalGrid) return;
    
    let regionalMovies = [];
    
    if (region === 'all') {
        regionalMovies = movies.filter(movie => {
            const title = movie.title.toLowerCase();
            return title.includes('kgf') || title.includes('baahubali') || 
                   title.includes('dangal') || title.includes('shershaah') ||
                   title.includes('3 idiots') || title.includes('chennai express') ||
                   title.includes('sultan') || title.includes('pk') ||
                   title.includes('padmaavat') || title.includes('tumakuru') ||
                   title.includes('raatchasi') || title.includes('super deluxe') ||
                   title.includes('haider');
        });
    } else if (region === 'kannada') {
        regionalMovies = movies.filter(movie => {
            const title = movie.title.toLowerCase();
            return title.includes('kgf') || title.includes('tumakuru') || 
                   title.includes('raatchasi') || title.includes('super deluxe');
        });
    } else if (region === 'hindi') {
        regionalMovies = movies.filter(movie => {
            const title = movie.title.toLowerCase();
            return title.includes('dangal') || title.includes('shershaah') ||
                   title.includes('3 idiots') || title.includes('chennai express') ||
                   title.includes('sultan') || title.includes('pk') ||
                   title.includes('padmaavat') || title.includes('haider');
        });
    } else if (region === 'telugu') {
        regionalMovies = movies.filter(movie => {
            const title = movie.title.toLowerCase();
            return title.includes('baahubali');
        });
    } else if (region === 'tamil') {
        regionalMovies = movies.filter(movie => {
            const title = movie.title.toLowerCase();
            return title.includes('super deluxe');
        });
    }
    
    regionalGrid.innerHTML = '';
    regionalMovies.forEach(movie => {
        const movieCard = document.createElement('div');
        movieCard.className = 'movie-card featured';
        movieCard.innerHTML = `
            <img src="${movie.poster}" alt="${movie.title}" onerror="this.src='https://via.placeholder.com/180x250?text=No+Image'">
            <div class="movie-info">
                <h3>${movie.title}</h3>
                <p>${movie.genre}</p>
                <div class="rating">
                    <i class="fas fa-star"></i>
                    <span>${(Math.random() * 1.5 + 3.5).toFixed(1)}</span>
                </div>
            </div>
        `;
        regionalGrid.appendChild(movieCard);
    });
}

// Scroll to section
function scrollToSection(sectionId) {
    const element = document.getElementById(sectionId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}