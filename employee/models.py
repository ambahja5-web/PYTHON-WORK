from django.db import models
from django.contrib.auth.models import User


class Work(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    status = models.CharField(max_length=20)
    hours_worked = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    def __str__(self):
        return self.title