from rest_framework import serializers

from .models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'isbn', 'pages', 'genre', 'published_date']

    def validate_pages(self, value):
        if value <= 0:
            raise serializers.ValidationError("Sahifalar soni 0 dan katta bo'lishi kerak.")
        return value
