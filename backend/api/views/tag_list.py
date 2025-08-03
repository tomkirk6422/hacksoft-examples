from rest_framework.views import APIView
from rest_framework import serializers
from api.selectors.tag_list import tag_list
from rest_framework.response import Response



class TagListApi(APIView):

    class OutputSerializer(serializers.Serializer):
        identifier = serializers.UUIDField()
        name = serializers.CharField()


    def get(self, request):

        tags = tag_list()

        serializer = self.OutputSerializer(tags, many=True)

        return Response(serializer.data, status=200)







