from django.db import models

class Student(models.Model):
    STATUS_CHOICES = (
        ('new', 'New'),
        ('enrolled', 'Enrolled'),
        ('inactive', 'Inactive'),
    )
    name = models.CharField(max_length=100)
    class_assigned = models.ForeignKey('classes.Class', on_delete=models.CASCADE, related_name='students')
    section = models.CharField(max_length=10)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    email = models.EmailField(unique=True, null=True, blank=True)
    enrollment_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.class_assigned}"


class AdmissionApplication(models.Model):
    GRADE_CHOICES = (
        ('kindergarten', 'Kindergarten'),
        ('primary', 'Primary / Elementary'),
        ('middle', 'Middle School'),
        ('high', 'High School'),
    )
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('reviewed', 'Reviewed'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )
    parent_name = models.CharField(max_length=100)
    child_name  = models.CharField(max_length=100)
    child_dob   = models.DateField()
    grade_level = models.CharField(max_length=20, choices=GRADE_CHOICES)
    email       = models.EmailField()
    phone       = models.CharField(max_length=20)
    message     = models.TextField(blank=True)
    status      = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Admission Application'
        verbose_name_plural = 'Admission Applications'

    def __str__(self):
        return f"{self.child_name} ({self.parent_name}) - {self.get_grade_level_display()}"
