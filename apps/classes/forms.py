from django import forms
from .models import Class

class ClassForm(forms.ModelForm):
    class Meta:
        model = Class
        fields = ['class_name', 'section', 'subjects', 'teacher', 'student_count']
        widgets = {
            'subjects': forms.TextInput(attrs={'placeholder': 'Comma-separated subjects'}),
        }
