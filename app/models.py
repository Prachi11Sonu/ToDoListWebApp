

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
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=200)
    Pending=models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

