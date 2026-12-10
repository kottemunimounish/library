from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('books/', views.books_list, name='books_list'),
    path('search/', views.search_results, name='search_results'),
    path('book/<int:pk>/', views.book_details, name='book_details'),
    path('admin/add/', views.add_book, name='add_book'),
    path('admin/edit/<int:pk>/', views.edit_book, name='edit_book'),
]
