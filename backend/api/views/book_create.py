from rest_framework.views import APIView
from rest_framework import serializers
from api.services.book_create import book_create
from api.models.book import Book
from django.core.exceptions import ValidationError
from rest_framework.response import Response



class BookCreateApi(APIView):

    class InputSerializer(serializers.Serializer):
        name = serializers.CharField(max_length=300)
        description = serializers.CharField(max_length=400)
        category_id = serializers.IntegerField()
        tag_ids = serializers.ListField(child=serializers.IntegerField(), required=False)
        review = serializers.IntegerField()


    class OutputSerializer(serializers.ModelSerializer):
        class Meta:
            model = Book
            fields = "__all__"


    def post(self, request):
        serializer = self.InputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            book = book_create(**serializer.validated_data)
        except ValidationError as e:
            return Response({"error": e.detail}, status=400)

        
        return Response(self.OutputSerializer(book).data, status=200)






