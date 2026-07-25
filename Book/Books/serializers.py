from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def validate_title(self, value):
        if value.isdigit():
            raise serializers.ValidationError(
                'Title cannot contain only numbers!'
            )

        if Book.objects.filter(title__iexact=value).exists():
            raise serializers.ValidationError(
                'Book with this title already exists!'
            )

        return value 