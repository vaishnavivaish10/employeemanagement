from django.contrib import admin

# Register your models here.
from . import models

admin.site.register(models.Department)
admin.site.register(models.Designation)

