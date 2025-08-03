
from rest_framework.views import APIView
from api.selectors.book_list_by_filter import book_list_by_filter
from rest_framework import serializers
from api.models.tag import Tag
from api.models.category import Category
from api.models.book import Book
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.pagination import PageNumberPagination



class BookThrottle(AnonRateThrottle):
    rate = "50/min"


class BookPagination(PageNumberPagination):
    page_size = 10
    max_page_size = 15
    page_size_query_param = "page_size"


class BookListApi(APIView):
    throttle_classes = [BookThrottle] 

    class TagSerializer(serializers.ModelSerializer):
        class Meta:
            model = Tag
            fields = "__all__"

    class CategorySerializer(serializers.ModelSerializer):
        class Meta:
            model = Category
            fields = "__all__"

    class BookSerializer(serializers.ModelSerializer):
        tags = TagSerializer(many=True, read_only=True)
        category = CategorySerializer(read_only=True)
        class Meta:
            model = Book
            fields = "__all__"
            
    def get(self, request):
        books = book_list_by_filter(filter=request.query_params)

        paginator = BookPagination()
        paginated_books = paginator.paginate_queryset(books, request)

        serializer = self.BookSerializer(paginated_books, many=True)

        return Response(serializer.data, status=200)

        