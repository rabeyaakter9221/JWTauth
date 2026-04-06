from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):
    USER_TYPE_CHOICES = (
        ('manager', 'Manager'),
        ('staff', 'Staff'),
    )

    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES)

    def __str__(self):
        return self.username
    
class stuffModel(models.Model):
    name=models.CharField(max_length=100,null=True)
    email=models.EmailField(max_length=100,null=True)
    address=models.TextField(null=True)
    def __str__(self):
        return f"{self.name}"


# Create your models here.
