
from django.db import transaction
from api.models.book import Book
from django.core.exceptions import ValidationError


@transaction.atomic
def book_reserve(*, book_id: int) -> Book:
    book = None
    errors = {}
    try:
        book = Book.objects.get(id=book_id)
    except Book.DoesNotExist:
       errors["book_id"] = "book does not exists"


    if book and book.is_reserved:
        errors["book_id"] = "is already reserved"

    if errors:
        raise ValidationError(errors)

    book.is_reserved = True
    book.times_reserved = book.times_reserved + 1
    book.full_clean()
    book.save()

    return book



