

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
class users(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    #address=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    #phone_number=models.CharField(max_length=15)
    def __str__(self):
        return f"{self.first_name} {self.last_name}<{self.email}>"





class Task(models.Model):

    DAY_CHOICES = [
        ('Mon', 'Monday'),
        ('Tue', 'Tuesday'),
        ('Wed', 'Wednesday'),
        ('Thu', 'Thursday'),
        ('Fri', 'Friday'),
        ('Sat', 'Saturday'),
        ('Sun', 'Sunday'),
    ]

    day = models.CharField(max_length=10, choices=DAY_CHOICES)
    date = models.DateField()
    task = models.CharField(max_length=200)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.task
