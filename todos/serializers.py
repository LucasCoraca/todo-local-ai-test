from rest_framework import serializers
from .models import Todo, Category
from django.contrib.auth.models import User

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'created_at']

class TodoSerializer(serializers.ModelSerializer):
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = Todo
        fields = ['id', 'title', 'description', 'completed', 'category', 'created_at', 'updated_at']

    def create(self, validated_data):
        # Set the user from the request
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            validated_data['user'] = request.user

        category_id = validated_data.pop('category', None)
        todo = super().create(validated_data)
        if category_id is not None:
            todo.category_id = category_id
            todo.save()
        return todo

    def update(self, instance, validated_data):
        category_id = validated_data.pop('category', None)
        instance = super().update(instance, validated_data)
        if category_id is not None:
            instance.category_id = category_id
            instance.save()
        return instance
