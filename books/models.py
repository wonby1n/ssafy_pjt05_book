from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Book(models.Model):
    
    title = models.CharField(max_length=50)
    description = models.TextField()
    rank = models.DecimalField(
        max_digits=2, 
        decimal_places=1, 
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        default=3.0
    )
    author = models.CharField(max_length=50)