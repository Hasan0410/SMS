from django.contrib import admin
from .models import Class

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('class_name', 'section', 'teacher', 'student_count')
    search_fields = ('class_name', 'section')
    list_filter = ('class_name',)
