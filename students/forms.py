from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'enrollment_date', 'gpa']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'e.g. John', 'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'e.g. Doe', 'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'placeholder': 'john.doe@example.com', 'class': 'form-control'}),
            'enrollment_date': forms.DateInput(attrs={'placeholder': 'YYYY-MM-DD', 'class': 'form-control', 'type': 'date'}),
            'gpa': forms.NumberInput(attrs={'placeholder': 'e.g. 3.50', 'class': 'form-control', 'step': '0.01'}),
        }