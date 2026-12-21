from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    isbn = models.CharField(max_length=20, unique=True)
    pages = models.PositiveIntegerField()
    genre = models.CharField(max_length=100)
    published_date = models.DateField()

    class Meta:
        ordering = ['id']

    def __str__(self):
        return f"{self.title} - {self.author}"
