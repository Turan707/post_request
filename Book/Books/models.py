from django.db import models
from django.core.validators import MinLengthValidator,MinValueValidator, MaxValueValidator

class Book(models.Model):
    title = models.CharField(
        max_length=120,
        validators=[
            MinLengthValidator(
                3,
                message='Title must be at least 3!'
            )
        ]
    )
    
    author = models.CharField(max_length=80)
    
    price = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[
            MinValueValidator(
                1,
                message='Price must be greater than or equal to 1!'
            )
        ]
    )
    
    pages = models.PositiveIntegerField(
        validators=[
            MinValueValidator(
                10, 
                message='Pages must be at least 10!'
            )
        ]
    )
    
    rating = models.FloatField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
