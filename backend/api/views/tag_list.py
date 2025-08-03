from rest_framework import APIView
from rest_framework import serializers
from api.selectors import tag_list



class TagListApi(APIView):

    class OutputSerializer(APIView):
        identifier = serializers.IntegerField()
        name = serializers.CharField()


