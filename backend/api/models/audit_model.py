from django.db import models


class AuditModel(models.Model):
    created_at = models.DateTimeField(
        auto_now_add=True, editable=False, null=True, blank=True
    )
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    created_by_id = models.IntegerField(null=True, blank=True)
    updated_by_id = models.IntegerField(null=True, blank=True)

    class Meta:
        abstract = True
