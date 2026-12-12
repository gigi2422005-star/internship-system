
from rest_framework import serializers
from .models import InternshipRequest


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = serializers.PrimaryKeyRelatedField(read_only=True)

    student_username = serializers.CharField(
        source='student.username',
        read_only=True
    )

    class Meta:
        model = InternshipRequest
        fields = [
            'id',
            'student',
            'student_username',
            'company_name',
            'position',
            'start_date',
            'end_date',
            'status',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'student',
            'status',
            'created_at',
        ]
