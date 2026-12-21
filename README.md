# Online Library CRUD API (Python Backend Final Exam)

Django va Django REST Framework (DRF) asosida yaratilgan onlayn kutubxona CRUD API loyihasi.

## Model: `Book`

| Field | Type | Tavsif |
|---|---|---|
| `title` | `CharField(200)` | Kitob nomi |
| `author` | `CharField(150)` | Muallif |
| `isbn` | `CharField(20, unique=True)` | ISBN kodi |
| `pages` | `PositiveIntegerField` | Sahifalar soni |
| `genre` | `CharField(100)` | Janr |
| `published_date` | `DateField` | Nashr qilingan sana |

## API Endpointlar

### Generics (`generics.RetrieveAPIView`, `generics.DestroyAPIView`)
- **DETAIL**: `GET /api/books/<id>/` (`BookDetailAPIView`)
- **DELETE**: `DELETE /api/books/<id>/delete/` (`BookDeleteAPIView`)

### APIView (`rest_framework.views.APIView`)
- **LIST**: `GET /api/books/` (`BookListAPIView`)
- **CREATE**: `POST /api/books/create/` (`BookCreateAPIView`)
- **UPDATE (PUT vs PATCH)**: `PUT / PATCH /api/books/<id>/update/` (`BookUpdateAPIView`)
  - `PUT` — barcha maydonlarni to'liq yangilash (required fieldlar majburiy)
  - `PATCH` — faqat yuborilgan maydonlarni qisman yangilash (`partial=True`)
- **MIXED**:
  - `GET /api/books/mixed/` — barcha kitoblar ro'yxati
  - `POST /api/books/mixed/` — yangi kitob yaratish
  - `GET /api/books/mixed/<id>/` — bitta kitob ma'lumoti
  - `PUT /api/books/mixed/<id>/` — kitobni to'liq yangilash
  - `PATCH /api/books/mixed/<id>/` — kitobni qisman yangilash
  - `DELETE /api/books/mixed/<id>/` — kitobni o'chirish

## Ishga tushirish

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_books
python manage.py runserver
```

## Natijalar (Screenshots)

Har bir API natijasining screenshotlari [`natijalar/`](natijalar/) papkasida joylashgan:
- `01_list_apiview.png` — LIST (APIView)
- `02_detail_generics.png` — DETAIL (generics.RetrieveAPIView)
- `03_create_apiview.png` — CREATE (APIView POST)
- `04_update_put_error_apiview.png` — UPDATE PUT xatolik (to'liq maydon talab qilishi)
- `05_update_put_apiview.png` — UPDATE PUT muvaffaqiyatli (APIView)
- `06_update_patch_apiview.png` — UPDATE PATCH qisman yangilash (APIView)
- `07_delete_generics.png` — DELETE (generics.DestroyAPIView)
- `08_mixed_list_get.png` — MIXED GET list (APIView)
- `09_mixed_post_create.png` — MIXED POST create (APIView)
- `10_mixed_detail_get.png` — MIXED GET detail (APIView)
- `11_mixed_put_update.png` — MIXED PUT update (APIView)
- `12_mixed_patch_update.png` — MIXED PATCH update (APIView)
- `13_mixed_delete.png` — MIXED DELETE (APIView)
- `14_browsable_api_list.png` — DRF Browsable API (Live List View)
- `15_browsable_api_detail.png` — DRF Browsable API (Live Detail View)
