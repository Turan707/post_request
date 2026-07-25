from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator

class Laptop(models.Model):
    brand = models.CharField(
        validators=[
            MinLengthValidator(
                2,
                message="brand name's must be at least 3 characters!"
            )
        ]
    )
    
    model = models.CharField(
        validators=[
            MinLengthValidator(
                2,
                message='Model must be at least 2 characters!'
            )
        ]
    )
    
    ram = models.PositiveIntegerField(
        validators=[
            MinValueValidator(
                4, 
                message='Ram must be at least 4!'
            )
        ]
    )
    
    storage = models.PositiveIntegerField(
        validators=[
            MinValueValidator(
                128,
                message='Storage must be at least 128!'
            )
        ]
    )
    
    price = models.DecimalField(
        max_digits=10, decimal_places=2,
        validators=[
            MinValueValidator(
                100, 
                message='Price must be at least 100!'   
            )
        ]
    )