from django import forms
from .models import Students


class studentForm(forms.ModelForm):
    class Meta:
        model = Students
        fields = "__all__"
        labels = {
            'name': 'Full name',
            'age': 'Age',
            'grade': 'Primary condition / Category',
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'e.g. John Doe',
                'class': 'form-input',
                'autocomplete': 'name'
            }),
            'age': forms.NumberInput(attrs={
                'placeholder': 'e.g. 34',
                'class': 'form-input',
                'min': '0'
            }),
            'grade': forms.TextInput(attrs={
                'placeholder': 'e.g. Hypertension, Diabetes, Annual Checkup',
                'class': 'form-input'
            }),
        }