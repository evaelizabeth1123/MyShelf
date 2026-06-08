from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('home/', views.home, name='home'),
    path('books/', views.book_list, name='book_list'),
    path('movies/', views.movie_list, name='movie_list'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
    path('movies/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('books/add/', views.add_book, name='add_book'),
    path('movies/add/', views.add_movie, name='add_movie'),
    path('favorites/', views.favorites, name='favorites'),
    path('watched/', views.watched_list, name='watched'),
    path('watchlist/', views.watchlist_view, name='watchlist'),
    path('books/favorite/<int:pk>/', views.toggle_favorite_book, name='favorite_book'),
    path('movies/favorite/<int:pk>/', views.toggle_favorite_movie, name='favorite_movie'),
    path('books/watched/<int:pk>/', views.toggle_watched_book, name='watched_book'),
    path('movies/watched/<int:pk>/', views.toggle_watched_movie, name='watched_movie'),
    path('books/watchlist/<int:pk>/', views.toggle_watchlist_book, name='watchlist_book'),
    path('movies/watchlist/<int:pk>/', views.toggle_watchlist_movie, name='watchlist_movie'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('search/', views.search_view, name='search'),
]