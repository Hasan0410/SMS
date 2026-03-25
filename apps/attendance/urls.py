from django.urls import path
from .views import AttendanceListView, AttendanceTakeView

urlpatterns = [
    path('', AttendanceListView.as_view(), name='attendance_list'),
    path('take/', AttendanceTakeView.as_view(), name='attendance_take'),
]
