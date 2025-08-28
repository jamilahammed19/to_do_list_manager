from rest_framework import serializers
from .models import Task

class TaskSerializerDetail(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=200)
    description = serializers.CharField(allow_blank=True, required=False)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    due_date = serializers.DateTimeField(required=False, allow_null=True)
    is_complete = serializers.BooleanField(default=False)
    priority = serializers.ChoiceField(choices=Task.PRIORITY_CHOICES, default=Task.PRIORITY_MEDIUM)


class TaskSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    due_date = serializers.DateTimeField(required=False, allow_null=True)
    is_complete = serializers.BooleanField(default=False)