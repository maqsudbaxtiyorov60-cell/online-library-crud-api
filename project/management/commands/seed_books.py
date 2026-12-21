from django.core.management.base import BaseCommand

from project.models import Book

SAMPLE_BOOKS = [
    {
        "title": "O'tkan kunlar",
        "author": "Abdulla Qodiriy",
        "isbn": "978-9943-01-001-1",
        "pages": 420,
        "genre": "Tarixiy roman",
        "published_date": "1925-01-01",
    },
    {
        "title": "Mehrobdan chayon",
        "author": "Abdulla Qodiriy",
        "isbn": "978-9943-01-002-8",
        "pages": 360,
        "genre": "Tarixiy roman",
        "published_date": "1929-01-01",
    },
    {
        "title": "Dunyoning ishlari",
        "author": "O'tkir Hoshimov",
        "isbn": "978-9943-01-003-5",
        "pages": 280,
        "genre": "Qissa",
        "published_date": "1982-06-15",
    },
    {
        "title": "Ikki eshik orasi",
        "author": "O'tkir Hoshimov",
        "isbn": "978-9943-01-004-2",
        "pages": 512,
        "genre": "Roman",
        "published_date": "1986-03-10",
    },
    {
        "title": "Sariq devni minib",
        "author": "Xudoyberdi To'xtaboyev",
        "isbn": "978-9943-01-005-9",
        "pages": 240,
        "genre": "Sarguzasht",
        "published_date": "1968-09-01",
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "isbn": "978-0-452-28423-4",
        "pages": 328,
        "genre": "Dystopian",
        "published_date": "1949-06-08",
    },
    {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "isbn": "978-0-13-235088-4",
        "pages": 464,
        "genre": "Programming",
        "published_date": "2008-08-01",
    },
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "isbn": "978-0-7352-1129-2",
        "pages": 320,
        "genre": "Self-help",
        "published_date": "2018-10-16",
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "isbn": "978-0-06-231500-7",
        "pages": 208,
        "genre": "Fiction",
        "published_date": "1988-05-01",
    },
    {
        "title": "Yulduzli tunlar",
        "author": "Pirimqul Qodirov",
        "isbn": "978-9943-01-010-3",
        "pages": 544,
        "genre": "Tarixiy roman",
        "published_date": "1978-01-01",
    },
]


class Command(BaseCommand):
    help = "Database'ga 10 ta namuna kitob qo'shish"

    def handle(self, *args, **options):
        created_count = 0
        for data in SAMPLE_BOOKS:
            _, created = Book.objects.get_or_create(
                isbn=data["isbn"],
                defaults=data,
            )
            if created:
                created_count += 1
        self.stdout.write(
            self.style.SUCCESS(
                f"Tayyor! {created_count} ta yangi kitob qo'shildi. Jami: {Book.objects.count()} ta."
            )
        )
