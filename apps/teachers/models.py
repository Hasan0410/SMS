from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    sections = models.ManyToManyField('classes.Class', blank=True, related_name='teachers_assigned')
    joining_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
