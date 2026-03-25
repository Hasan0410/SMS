from django.contrib import admin
from .models import Student, AdmissionApplication

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'class_assigned', 'section', 'status', 'email', 'created_at')
    list_filter = ('status', 'class_assigned', 'section')
    search_fields = ('name', 'email')

@admin.register(AdmissionApplication)
class AdmissionApplicationAdmin(admin.ModelAdmin):
    list_display  = ('child_name', 'parent_name', 'grade_level', 'email', 'phone', 'status', 'submitted_at')
    list_filter   = ('status', 'grade_level')
    search_fields = ('child_name', 'parent_name', 'email')
    readonly_fields = ('submitted_at',)
    list_editable  = ('status',)
