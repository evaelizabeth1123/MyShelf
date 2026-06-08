from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    GENRE_CHOICES = [
        ('fiction', 'Fiction'),
        ('non-fiction', 'Non-Fiction'),
        ('mystery', 'Mystery'),
        ('fantasy', 'Fantasy'),
        ('romance', 'Romance'),
        ('sci-fi', 'Sci-Fi'),
        ('horror', 'Horror'),
        ('biography', 'Biography'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES)
    
    # Prices per platform
    price_amazon = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Amazon Price")
    price_flipkart = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Flipkart Price")
    price_crossword = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Crossword Price")
    price_bookswagon = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Bookswagon Price")
    price_local_store = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True, verbose_name="Local Store Price")

    ebook_link = models.URLField(blank=True, null=True, help_text="Link to read ebook if available")
    added_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Movie(models.Model):
    GENRE_CHOICES = [
        ('action', 'Action'),
        ('comedy', 'Comedy'),
        ('drama', 'Drama'),
        ('horror', 'Horror'),
        ('romance', 'Romance'),
        ('sci-fi', 'Sci-Fi'),
        ('thriller', 'Thriller'),
        ('animation', 'Animation'),
        ('documentary', 'Documentary'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=50, choices=GENRE_CHOICES)
    summary = models.TextField(help_text="Brief summary of the movie")
    director = models.CharField(max_length=200)
    writer = models.CharField(max_length=200, help_text="Person who wrote the screenplay")
    producer = models.CharField(max_length=200, blank=True)
    cast = models.TextField(help_text="Main actors/actresses")

    # Platforms
    on_netflix = models.BooleanField(default=False, verbose_name="Netflix")
    on_prime = models.BooleanField(default=False, verbose_name="Amazon Prime")
    on_youtube = models.BooleanField(default=False, verbose_name="YouTube")
    on_hotstar = models.BooleanField(default=False, verbose_name="Hotstar")
    on_hulu = models.BooleanField(default=False, verbose_name="Hulu")
    on_apple_tv = models.BooleanField(default=False, verbose_name="Apple TV+")
    on_zee5 = models.BooleanField(default=False, verbose_name="Zee5")
    on_sonyliv = models.BooleanField(default=False, verbose_name="SonyLIV")

    added_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class FavoriteBook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'book')

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"


class FavoriteMovie(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'movie')

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"

class Watched(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, null=True, blank=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('user', 'book'), ('user', 'movie')]

    def __str__(self):
        return f"{self.user.username} watched {self.book or self.movie}"


class Watchlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, null=True, blank=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('user', 'book'), ('user', 'movie')]

    def __str__(self):
        return f"{self.user.username} watchlist {self.book or self.movie}" 