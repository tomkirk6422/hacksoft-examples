import django_filters
from api.models.book import Book
from django.db.models import QuerySet


class BookFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name="category__name", lookup_expr="exact")
    description = django_filters.CharFilter(field_name="description", lookup_expr="icontains")
    review = django_filters.NumberFilter(field_name="review", lookup_expr="gte")

    class Meta:
        model = Book
        fields = ("category", "description", "review")  # Remove "tags" if it's not defined in the model


def book_list_by_filter(*, filter: dict = None) -> QuerySet[Book]:
    """
    Selector function to return a filtered queryset of books based on provided filters.
    """

    def get_queryset(self):
        queryset = Book.objects.select_related("category").prefetch_related("tags")
        tag_names = self.request.query_params.getlist("tags__name")
        if tag_names:
            queryset = queryset.filter(tags__name__in=tag_names).distinct()

        return queryset

    return BookFilter(filters, queryset=self.get_queryset()).qs