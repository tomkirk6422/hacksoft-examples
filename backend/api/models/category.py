from django.db import models
import uuid
from .audit_model import AuditModel


class Category(AuditModel):
    # Use UUID as the primary key to ensure global uniqueness and prevent exposure of predictable IDs
    identifier = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    name = models.CharField(max_length=200, db_index=True, unique=True)
    unused_field1 = models.CharField(max_length=200, null=True, blank=True)
    unused_field2 = models.CharField(max_length=200, null=True, blank=True)

    # ensures a readable name appears in the Django admin and any queryset outputs
    def __str__(self):
        return f"{self.name}"


# comments