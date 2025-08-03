from api.models.tag import Tag
from django.db.models import QuerySet

def tag_list() -> QuerySet[Tag]:

    return Tag.objects.all()

