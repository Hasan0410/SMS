from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display  = ('student', 'class_ref', 'date', 'status', 'recorded_at')
    list_filter   = ('status', 'date', 'class_ref')
    search_fields = ('student__name',)
    date_hierarchy = 'date'
