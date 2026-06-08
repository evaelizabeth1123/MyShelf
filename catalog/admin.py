from django.contrib import admin
from .models import Book, Movie, FavoriteBook, FavoriteMovie

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'added_by')
    list_filter = ('genre',)
    search_fields = ('title', 'author')

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'director', 'writer', 'added_by')
    list_filter = ('genre', 'on_netflix', 'on_prime', 'on_youtube')
    search_fields = ('title', 'director', 'writer')

@admin.register(FavoriteBook)
class FavoriteBookAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'added_at')

@admin.register(FavoriteMovie)
class FavoriteMovieAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'added_at')