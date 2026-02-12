from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['day', 'date', 'task']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})
        }
