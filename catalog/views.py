from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Q
from .models import Book, Movie, FavoriteBook, FavoriteMovie, Watched, Watchlist

def home(request):
    books = Book.objects.all().order_by('-created_at')[:4]
    movies = Movie.objects.all().order_by('-created_at')[:4]

    fav_books = []
    watched_books = []
    watchlist_books = []
    fav_movies = []
    watched_movies = []
    watchlist_movies = []

    if request.user.is_authenticated:
        fav_books = FavoriteBook.objects.filter(user=request.user).values_list('book_id', flat=True)
        watched_books = Watched.objects.filter(user=request.user, book__isnull=False).values_list('book_id', flat=True)
        watchlist_books = Watchlist.objects.filter(user=request.user, book__isnull=False).values_list('book_id', flat=True)
        fav_movies = FavoriteMovie.objects.filter(user=request.user).values_list('movie_id', flat=True)
        watched_movies = Watched.objects.filter(user=request.user, movie__isnull=False).values_list('movie_id', flat=True)
        watchlist_movies = Watchlist.objects.filter(user=request.user, movie__isnull=False).values_list('movie_id', flat=True)

    return render(request, 'catalog/home.html', {
        'books': books,
        'movies': movies,
        'fav_books': fav_books,
        'watched_books': watched_books,
        'watchlist_books': watchlist_books,
        'fav_movies': fav_movies,
        'watched_movies': watched_movies,
        'watchlist_movies': watchlist_movies,
    })

def book_list(request):
    genre = request.GET.get('genre', '')
    books = Book.objects.all()
    if genre:
        books = books.filter(genre=genre)

    fav_books = []
    watched_books = []
    watchlist_books = []

    if request.user.is_authenticated:
        fav_books = FavoriteBook.objects.filter(user=request.user).values_list('book_id', flat=True)
        watched_books = Watched.objects.filter(user=request.user, book__isnull=False).values_list('book_id', flat=True)
        watchlist_books = Watchlist.objects.filter(user=request.user, book__isnull=False).values_list('book_id', flat=True)

    return render(request, 'catalog/book_list.html', {
        'books': books,
        'selected_genre': genre,
        'fav_books': fav_books,
        'watched_books': watched_books,
        'watchlist_books': watchlist_books,
    })

def movie_list(request):
    genre = request.GET.get('genre', '')
    movies = Movie.objects.all()
    if genre:
        movies = movies.filter(genre=genre)

    fav_movies = []
    watched_movies = []
    watchlist_movies = []

    if request.user.is_authenticated:
        fav_movies = FavoriteMovie.objects.filter(user=request.user).values_list('movie_id', flat=True)
        watched_movies = Watched.objects.filter(user=request.user, movie__isnull=False).values_list('movie_id', flat=True)
        watchlist_movies = Watchlist.objects.filter(user=request.user, movie__isnull=False).values_list('movie_id', flat=True)

    return render(request, 'catalog/movie_list.html', {
        'movies': movies,
        'selected_genre': genre,
        'fav_movies': fav_movies,
        'watched_movies': watched_movies,
        'watchlist_movies': watchlist_movies,
    })

def book_detail(request, pk):
    book = get_object_or_404(Book, id=pk)

    is_fav = False
    is_read = False
    in_readinglist = False

    if request.user.is_authenticated:
        is_fav = FavoriteBook.objects.filter(user=request.user, book=book).exists()
        is_read = Watched.objects.filter(user=request.user, book=book).exists()
        in_readinglist = Watchlist.objects.filter(user=request.user, book=book).exists()

    return render(request, 'catalog/book_detail.html', {
        'book': book,
        'is_fav': is_fav,
        'is_read': is_read,
        'in_readinglist': in_readinglist,
    })

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, id=pk)

    is_fav = False
    is_watched = False
    in_watchlist = False

    if request.user.is_authenticated:
        is_fav = FavoriteMovie.objects.filter(user=request.user, movie=movie).exists()
        is_watched = Watched.objects.filter(user=request.user, movie=movie).exists()
        in_watchlist = Watchlist.objects.filter(user=request.user, movie=movie).exists()

    return render(request, 'catalog/movie_detail.html', {
        'movie': movie,
        'is_fav': is_fav,
        'is_watched': is_watched,
        'in_watchlist': in_watchlist,
    })

@login_required
def add_book(request):
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST.get('title'),
            author=request.POST.get('author'),
            genre=request.POST.get('genre'),
            price_amazon=request.POST.get('price_amazon') or None,
            price_flipkart=request.POST.get('price_flipkart') or None,
            price_crossword=request.POST.get('price_crossword') or None,
            price_bookswagon=request.POST.get('price_bookswagon') or None,
            price_local_store=request.POST.get('price_local_store') or None,
            ebook_link=request.POST.get('ebook_link'),
            added_by=request.user
        )
        return redirect('book_list')
    return render(request, 'catalog/add_book.html')

@login_required
def add_movie(request):
    if request.method == 'POST':
        Movie.objects.create(
            title=request.POST.get('title'),
            genre=request.POST.get('genre'),
            summary=request.POST.get('summary'),
            director=request.POST.get('director'),
            writer=request.POST.get('writer'),
            producer=request.POST.get('producer'),
            cast=request.POST.get('cast'),
            on_netflix='on_netflix' in request.POST,
            on_prime='on_prime' in request.POST,
            on_youtube='on_youtube' in request.POST,
            on_hotstar='on_hotstar' in request.POST,
            on_hulu='on_hulu' in request.POST,
            on_apple_tv='on_apple_tv' in request.POST,
            on_zee5='on_zee5' in request.POST,
            on_sonyliv='on_sonyliv' in request.POST,
            added_by=request.user
        )
        return redirect('movie_list')
    return render(request, 'catalog/add_movie.html')

@login_required
def favorites(request):
    fav_books = FavoriteBook.objects.filter(user=request.user)
    fav_movies = FavoriteMovie.objects.filter(user=request.user)
    return render(request, 'catalog/favorites.html', {'fav_books': fav_books, 'fav_movies': fav_movies})

@login_required
def watched_list(request):
    watched_books = Watched.objects.filter(user=request.user, book__isnull=False)
    watched_movies = Watched.objects.filter(user=request.user, movie__isnull=False)
    return render(request, 'catalog/watched.html', {'watched_books': watched_books, 'watched_movies': watched_movies})

@login_required
def watchlist_view(request):
    watchlist_books = Watchlist.objects.filter(user=request.user, book__isnull=False)
    watchlist_movies = Watchlist.objects.filter(user=request.user, movie__isnull=False)
    return render(request, 'catalog/watchlist.html', {'watchlist_books': watchlist_books, 'watchlist_movies': watchlist_movies})

@login_required
def toggle_favorite_book(request, pk):
    book = get_object_or_404(Book, id=pk)
    fav = FavoriteBook.objects.filter(user=request.user, book=book)
    if fav.exists():
        fav.delete()
    else:
        FavoriteBook.objects.create(user=request.user, book=book)
    return redirect(request.META.get('HTTP_REFERER', 'book_list'))

@login_required
def toggle_favorite_movie(request, pk):
    movie = get_object_or_404(Movie, id=pk)
    fav = FavoriteMovie.objects.filter(user=request.user, movie=movie)
    if fav.exists():
        fav.delete()
    else:
        FavoriteMovie.objects.create(user=request.user, movie=movie)
    return redirect(request.META.get('HTTP_REFERER', 'movie_list'))

@login_required
def toggle_watched_book(request, pk):
    book = get_object_or_404(Book, id=pk)
    watched = Watched.objects.filter(user=request.user, book=book)
    if watched.exists():
        watched.delete()
    else:
        Watched.objects.create(user=request.user, book=book)
    return redirect(request.META.get('HTTP_REFERER', 'book_list'))

@login_required
def toggle_watched_movie(request, pk):
    movie = get_object_or_404(Movie, id=pk)
    watched = Watched.objects.filter(user=request.user, movie=movie)
    if watched.exists():
        watched.delete()
    else:
        Watched.objects.create(user=request.user, movie=movie)
    return redirect(request.META.get('HTTP_REFERER', 'movie_list'))

@login_required
def toggle_watchlist_book(request, pk):
    book = get_object_or_404(Book, id=pk)
    watchlist = Watchlist.objects.filter(user=request.user, book=book)
    if watchlist.exists():
        watchlist.delete()
    else:
        Watchlist.objects.create(user=request.user, book=book)
    return redirect(request.META.get('HTTP_REFERER', 'book_list'))

@login_required
def toggle_watchlist_movie(request, pk):
    movie = get_object_or_404(Movie, id=pk)
    watchlist = Watchlist.objects.filter(user=request.user, movie=movie)
    if watchlist.exists():
        watchlist.delete()
    else:
        Watchlist.objects.create(user=request.user, movie=movie)
    return redirect(request.META.get('HTTP_REFERER', 'movie_list'))

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'catalog/login.html', {'error': 'Invalid credentials'})
    return render(request, 'catalog/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request, 'catalog/register.html', {'error': 'Username already exists'})
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'catalog/register.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def search_view(request):
    query = request.GET.get('q', '').strip()

    if not query:
        return JsonResponse({'books': [], 'movies': []})

    books = Book.objects.filter(
        Q(title__icontains=query) |
        Q(author__icontains=query) |
        Q(genre__icontains=query)
    ).values('id', 'title', 'author', 'genre')

    movies = Movie.objects.filter(
        Q(title__icontains=query) |
        Q(director__icontains=query) |
        Q(genre__icontains=query)
    ).values('id', 'title', 'director', 'genre')

    return JsonResponse({
        'books': list(books),
        'movies': list(movies)
    })