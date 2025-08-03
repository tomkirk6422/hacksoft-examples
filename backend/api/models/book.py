from django.db import models
import uuid
from .category import Category
from .tag import Tag
from .audit_model import AuditModel


class Book(AuditModel):
    # Use UUID as the primary key to ensure global uniqueness and prevent exposure of predictable IDs
    identifier = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=500)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
    )
    tags = models.ManyToManyField(Tag)

    review = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        choices=(
            (1, "1 Star"),
            (2, "2 Stars"),
            (3, "3 Stars"),
            (4, "4 Stars"),
            (5, "5 Stars"),
        ),
        db_index=True,
    )
    is_reserved = models.BooleanField(default=False)
    times_reserved = models.PositiveIntegerField(default=0)

    unused_field1 = models.CharField(max_length=200, null=True, blank=True)

    # ensures a readable name appears in the Django admin and any queryset outputs
    def __str__(self):
        return f"{self.name}"
