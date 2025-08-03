from rest_framework import APIView
from rest_framework.decorators import action
from rest_framework import serializers
from api.models.book import Book
from api.services.book_reserve import book_reserve
from django.core.exceptions import ValidationError
from rest_framework.response import Response


class BookReserveApi(APIView):


    class InputSerializer(serializers.Serializer):
        book_id = serializers.IntegerField()
    
    class OutputSerializer(serializers.ModelSerializer):
        class Meta:
            model = Book
            fields = "__all__"

    def post(self, request):
        serializer = self.InputSerializer(data=request.data)
        serializer.is_valid()

        try:
            book = book_reserve(**serializer.validated_data)
        except ValidationError as e:
            return Response({"errors": e.detail}, status=400)
        
        return Response(self.OutputSerializer(book).data, status=200)

        







