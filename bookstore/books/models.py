from django.db import models

# Create your models here.
class Library(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    description=models.CharField(max_length=100)

    def __str__(self):
        return f'{self.title} {self.author} {self.description}'