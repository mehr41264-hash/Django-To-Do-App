from django.contrib import admin
from TODOAPP.models import Task

# Register your models here.

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'task_completion', 'date_added')
    search_fields = ('title', 'date_added')
    list_filter = ('task_completion', 'date_added')
    ordering = ('date_added',)