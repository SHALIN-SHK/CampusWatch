from django.db import models
from django.contrib.auth.models import User

class health(models.Model):
    health_problem = models.CharField(max_length=200)
    descriptions = models.TextField(null=True, blank=True)

    def __str__(self):
        return str(self.health_problem)
    
class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True, null=True)
    
    def __str__(self) -> str:
        return str(self.name)