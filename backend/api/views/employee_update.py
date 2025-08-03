from rest_framework.views import APIView
from rest_framework import serializers
from rest_framework.response import Response
from api.services.employee_update import employee_update
from rest_framework.exceptions import ValidationError

from .models import Employee


class EmployeeUpdateApi(APIView):

    class InputSerializer(serializers.Serializer):
        employee_id = serializers.IntegerField()
        department_id = serializers.IntegerField(required=False)
        skill_ids = serializers.ListField(
            child=serializers.IntegerField(), required=False
        )
        is_active = serializers.BooleanField(required=False)

    class OutputSerializer(serializers.ModelSerializer):
        class Meta:
            model = Employee
            fields = "__all__"

    def patch(self, request):
        serializer = self.InputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            employee = employee_update(
                **serializer.validated_data, request_user=request.user
            )
        except ValidationError as e:
            return Response({"errors": e.detail}, status=400)

        return Response(self.OutputSerializer(employee).data, status=200)
