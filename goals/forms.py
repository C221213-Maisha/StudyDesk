from django import forms
from .models import Goal

class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['title', 'description', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'For example: Submit the database assignment'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'For example: All five questions answered and uploaded to the portal'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
