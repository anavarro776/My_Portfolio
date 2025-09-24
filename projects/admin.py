from django.contrib import admin
from . import models 
from django.urls import path 



# Register your models here.
admin.site.register(models.Project)
admin.site.register(models.Skill)


