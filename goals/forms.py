from django import forms
from .models import Goal

class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['title', 'description', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'e.g. Finish NEXARIS literature review'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'What does "done" look like for this goal?'}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
