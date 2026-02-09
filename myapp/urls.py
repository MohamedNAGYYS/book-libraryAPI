from django.urls import path
from . import views


urlpatterns = [
    path('books', views.BookListView.as_view(), name='books'),
    path('books/update/<int:pk>/', views.UpdateBookView.as_view(), name='update'),
    path('books/delete/<int:pk>/', views.DeleteBookView.as_view(), name='delete'),
    path('books/create/', views.BookCreateView.as_view(), name='create'),
]