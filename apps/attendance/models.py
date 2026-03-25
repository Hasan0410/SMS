from django.db import models
from students.models import Student
from classes.models import Class


class Attendance(models.Model):
    STATUS_CHOICES = (
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
    )
    student      = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    class_ref    = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='attendance_records')
    date         = models.DateField()
    status       = models.CharField(max_length=10, choices=STATUS_CHOICES, default='present')
    recorded_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'date')
        ordering = ['-date']

    def __str__(self):
        return f"{self.student.name} — {self.date} — {self.get_status_display()}"
