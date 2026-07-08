from django.db import models

from account.models import CustomUser


class Car(models.Model):
    brand = models.CharField(max_length=100)          # Chevrolet, BMW
    model = models.CharField(max_length=100)          # Malibu, X5
    year = models.PositiveIntegerField()              # 2024
    color = models.CharField(max_length=50)           # Black, White
    price = models.DecimalField(max_digits=12, decimal_places=2)
    mileage = models.PositiveIntegerField()           # bosib o'tgan masofa (km)
    created_at = models.DateTimeField(auto_now_add=True)
    likes=models.ManyToManyField(CustomUser,related_name="liked_cars",blank=True)


    def __str__(self):
        return f"{self.brand} {self.model}"

