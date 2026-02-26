from django.urls import path
from . import views

urlpatterns = [
    path('book-filter-list', views.book_filter_list, name='book-filter-list'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('return-book/<int:book_id>/', views.return_book, name='return-book'),
    path('books-catalog/', views.books_catalog_view, name='books-catalog'),
    path('profile/', views.profile_view, name='profile' ),
    path('', views.main, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('take-book/', views.take_book, name='take-book')
]