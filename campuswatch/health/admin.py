from django.contrib import admin

# Register your models here.
from .models import health,UserProfile

admin.site.register(health)
admin.site.register(UserProfile)