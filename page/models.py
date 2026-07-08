from asyncio.windows_events import NULL

from django.db import models

from account.models import CustomUser


# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=20, unique=True)
    image=models.ImageField(upload_to='book',blank=True,null=True)
    publisher = models.CharField(max_length=255)
    publication_date = models.DateField()
    pages = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Book"
        verbose_name_plural = "Books"

    def __str__(self):
        return self.title




class Course(models.Model):
    title = models.CharField(max_length=300)
    price = models.IntegerField()


class Salom(models.Model):
    course_id = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=300,blank=True,null=True),
    student_count = models.IntegerField()

    def __str__(self):
        return self.title



class Car(models.Model):
    brand = models.CharField(max_length=100)          # Chevrolet, BMW
    model = models.CharField(max_length=100)          # Malibu, X5
    year = models.PositiveIntegerField()              # 2024
    color = models.CharField(max_length=50)
    image=models.ImageField(upload_to='car/',blank=True,null=True)   # Black, White
    price = models.DecimalField(max_digits=12, decimal_places=2)
    mileage = models.PositiveIntegerField()
    likes = models.ManyToManyField(CustomUser, related_name="liked_news", blank=True)


    def __str__(self):
        return f"{self.brand} {self.model}"
