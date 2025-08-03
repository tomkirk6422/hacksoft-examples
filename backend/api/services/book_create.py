from rest_framework.views import APIView
from typing import List, Optional
from api.models.book import Book
from api.models.category import Category
from api.models.tag import Tag
from django.core.exceptions import ValidationError


def book_create(
    *, 
    name: str, 
    description: str, 
    category_id: int, 
    tag_ids: Optional[List[int]] = None, 
    review: int
) -> Book:
    category = None
    errors = {}
    tags = []

    try:
        category = Category.objects.get(id=category_id)
    except Category.DoesNotExist:
        errors["category_id"] = "Category does not exist"

    tags = []
    for tag_id in tag_ids:
        tag = None
        try:
            tag = Tag.objects.get(id=tag_id)
        except Tag.DoesNotExist:
            errors["tag_ids"] = "One or more tags does not exist"
        if tag:
            tags.append(tag)


    if errors:
        raise ValidationError(errors)

    book = Book(
        name=name,
        description=description,
        category=category,
        review=review,
    )

    if tags:
        book.tags.set(tags)

    book.full_clean()
    book.save()
    return book

