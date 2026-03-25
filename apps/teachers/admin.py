from django.contrib import admin
from .models import Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'email', 'joining_date')
    search_fields = ('name', 'subject', 'email')
