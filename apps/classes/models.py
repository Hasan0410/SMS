from django.db import models

class Class(models.Model):
    class_name = models.CharField(max_length=100)
    section = models.CharField(max_length=10)
    subjects = models.TextField(null=True, blank=True)
    teacher = models.ForeignKey('teachers.Teacher', on_delete=models.SET_NULL, null=True, blank=True, related_name='main_classes')
    student_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.class_name} - {self.section}"
