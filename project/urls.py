from django.urls import path

from .views import (
    BookCreateAPIView,
    BookDeleteAPIView,
    BookDetailAPIView,
    BookListAPIView,
    BookMixedAPIView,
    BookUpdateAPIView,
)

urlpatterns = [
    path('books/', BookListAPIView.as_view(), name='book-list'),
    path('books/create/', BookCreateAPIView.as_view(), name='book-create'),
    path('books/mixed/', BookMixedAPIView.as_view(), name='book-mixed-list-create'),
    path('books/mixed/<int:pk>/', BookMixedAPIView.as_view(), name='book-mixed-detail'),
    path('books/<int:pk>/', BookDetailAPIView.as_view(), name='book-detail'),
    path('books/<int:pk>/update/', BookUpdateAPIView.as_view(), name='book-update'),
    path('books/<int:pk>/delete/', BookDeleteAPIView.as_view(), name='book-delete'),
]
