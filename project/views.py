from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Book
from .serializers import BookSerializer


# ==================== GENERICS VIEWS ====================

class BookDetailAPIView(generics.RetrieveAPIView):
    """GET /api/books/<pk>/ - Retrieve a single book (generics.RetrieveAPIView)."""
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDeleteAPIView(generics.DestroyAPIView):
    """DELETE /api/books/<pk>/delete/ - Delete a book (generics.DestroyAPIView)."""
    queryset = Book.objects.all()
    serializer_class = BookSerializer


# ==================== APIView VIEWS ====================

class BookListAPIView(APIView):
    """GET /api/books/ - List all books (APIView)."""

    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class BookCreateAPIView(APIView):
    """POST /api/books/create/ - Create a new book (APIView)."""

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BookUpdateAPIView(APIView):
    """PUT / PATCH /api/books/<pk>/update/ - Full or partial update (APIView)."""

    def put(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BookMixedAPIView(APIView):
    """Mixed CRUD APIView handling GET (list/detail), POST, PUT, PATCH, DELETE."""

    def get(self, request, pk=None):
        if pk is not None:
            book = get_object_or_404(Book, pk=pk)
            serializer = BookSerializer(book)
            return Response(serializer.data, status=status.HTTP_200_OK)
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, pk=None):
        if pk is not None:
            return Response(
                {"detail": "POST method is not allowed with a book ID."},
                status=status.HTTP_405_METHOD_NOT_ALLOWED,
            )
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk=None):
        if pk is None:
            return Response(
                {"detail": "Book ID (pk) is required for PUT."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk=None):
        if pk is None:
            return Response(
                {"detail": "Book ID (pk) is required for PATCH."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None):
        if pk is None:
            return Response(
                {"detail": "Book ID (pk) is required for DELETE."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        book = get_object_or_404(Book, pk=pk)
        title = book.title
        book.delete()
        return Response(
            {"detail": f"'{title}' kitobi muvaffaqiyatli o'chirildi."},
            status=status.HTTP_200_OK,
        )
