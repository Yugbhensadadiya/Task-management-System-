from django.contrib import admin
from .models import Task
# Register your models here.
class Task_admin(admin.ModelAdmin):
    list_display=('title','user')
    search_fields=('title',)

admin.site.register(Task,Task_admin)