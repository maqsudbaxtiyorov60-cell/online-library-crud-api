from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Book


class BookAPITests(APITestCase):
    def setUp(self):
        self.book = Book.objects.create(
            title="Test Book",
            author="Test Author",
            isbn="978-0-00-000001-1",
            pages=250,
            genre="Fiction",
            published_date="2020-01-01",
        )
        self.valid_payload = {
            "title": "New Book",
            "author": "New Author",
            "isbn": "978-0-00-000002-8",
            "pages": 300,
            "genre": "Science",
            "published_date": "2023-05-10",
        }

    def test_list_books_apiview(self):
        response = self.client.get(reverse("book-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_detail_book_generics(self):
        response = self.client.get(reverse("book-detail", args=[self.book.pk]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], self.book.title)

    def test_create_book_apiview(self):
        response = self.client.post(reverse("book-create"), self.valid_payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 2)

    def test_update_put_and_patch_apiview(self):
        url = reverse("book-update", args=[self.book.pk])

        # PUT requires all fields
        incomplete = {"title": "Only Title"}
        res_bad = self.client.put(url, incomplete, format="json")
        self.assertEqual(res_bad.status_code, status.HTTP_400_BAD_REQUEST)

        # Valid PUT updates entire record
        put_data = {**self.valid_payload, "isbn": self.book.isbn}
        res_put = self.client.put(url, put_data, format="json")
        self.assertEqual(res_put.status_code, status.HTTP_200_OK)
        self.assertEqual(res_put.data["title"], "New Book")

        # PATCH allows partial update
        res_patch = self.client.patch(url, {"pages": 999}, format="json")
        self.assertEqual(res_patch.status_code, status.HTTP_200_OK)
        self.assertEqual(res_patch.data["pages"], 999)

    def test_delete_book_generics(self):
        response = self.client.delete(reverse("book-delete", args=[self.book.pk]))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Book.objects.count(), 0)

    def test_mixed_apiview_crud(self):
        list_url = reverse("book-mixed-list-create")

        # GET list
        res_list = self.client.get(list_url)
        self.assertEqual(res_list.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res_list.data), 1)

        # POST create
        res_create = self.client.post(list_url, self.valid_payload, format="json")
        self.assertEqual(res_create.status_code, status.HTTP_201_CREATED)
        new_id = res_create.data["id"]

        detail_url = reverse("book-mixed-detail", args=[new_id])

        # GET detail
        res_detail = self.client.get(detail_url)
        self.assertEqual(res_detail.status_code, status.HTTP_200_OK)
        self.assertEqual(res_detail.data["isbn"], self.valid_payload["isbn"])

        # PUT full update
        put_data = {**self.valid_payload, "title": "Mixed PUT Updated"}
        res_put = self.client.put(detail_url, put_data, format="json")
        self.assertEqual(res_put.status_code, status.HTTP_200_OK)
        self.assertEqual(res_put.data["title"], "Mixed PUT Updated")

        # PATCH partial update
        res_patch = self.client.patch(detail_url, {"genre": "Technology"}, format="json")
        self.assertEqual(res_patch.status_code, status.HTTP_200_OK)
        self.assertEqual(res_patch.data["genre"], "Technology")

        # DELETE
        res_del = self.client.delete(detail_url)
        self.assertEqual(res_del.status_code, status.HTTP_200_OK)
        self.assertEqual(Book.objects.count(), 1)
