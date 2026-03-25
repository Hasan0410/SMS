from django import forms
from .models import AdmissionApplication

class AdmissionForm(forms.ModelForm):
    child_dob = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label="Child's Date of Birth"
    )

    class Meta:
        model = AdmissionApplication
        fields = ['parent_name', 'child_name', 'child_dob', 'grade_level', 'email', 'phone', 'message']
        labels = {
            'parent_name': "Parent / Guardian Name",
            'child_name':  "Child's Full Name",
            'grade_level': "Grade Level Applying For",
            'email':       "Contact Email Address",
            'phone':       "Contact Phone Number",
            'message':     "Additional Notes (Optional)",
        }
        widgets = {
            'parent_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. John Doe'}),
            'child_name':  forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Child's full name"}),
            'grade_level': forms.Select(attrs={'class': 'form-select'}),
            'email':       forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@example.com'}),
            'phone':       forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1 555 000 0000'}),
            'message':     forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any special requirements or questions...'}),
        }
