from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=200)
    age = models.IntegerField()
    native = models.CharField(max_length=100)

    def __str__(self):
        return self.name
