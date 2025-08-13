from tkinter.constants import CASCADE
from django.db import models

class Category(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=50)
    image = models.ImageField(upload_to='media/')
    place = models.IntegerField()


    def __str__(self):
        return f"{self.title}, {self.description}"


class Photo(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='photos')
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=50)
    image = models.ImageField(upload_to='photos/')
    author = models.CharField(max_length=50)
    date = models.DateField(
                            auto_now_add=True,
                            blank=True,
                            null=True)

    def __str__(self):
        return f"{self.title}, {self.category.title}"

class ExtraPhoto(models.Model):
    photo = models.ForeignKey(Photo, on_delete=models.CASCADE, related_name="extra_photos")
    image = models.ImageField(upload_to='photos/')

    def __str__(self):
        return f"Для фото {self.photo.title}"