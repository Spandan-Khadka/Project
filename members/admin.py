from django.contrib import admin
from .models import Table1

# Register your models here.

class AdminModel(admin.ModelAdmin):
    list_display = ('FirstName', 'LastName')

admin.site.register(Table1, AdminModel)