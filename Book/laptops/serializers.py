from rest_framework import serializers
from .models import Laptop


class LaptopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laptop
        fields = '__all__'

    def validate(self, attrs):
        if Laptop.objects.filter(
            brand__iexact=attrs['brand'],
            model__iexact=attrs['model']
        ).exists():
            
            raise serializers.ValidationError(
                'Laptop with this brand and model already exists!'
            )


        return attrs