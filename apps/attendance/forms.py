from django import forms
from .models import Attendance


class AttendanceFilterForm(forms.Form):
    class_ref = forms.ModelChoiceField(
        queryset=None,
        label='Select Class',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label='Date'
    )

    def __init__(self, *args, **kwargs):
        from classes.models import Class
        super().__init__(*args, **kwargs)
        self.fields['class_ref'].queryset = Class.objects.all()
