from django import forms
from .models import ScheduleEntry, Roommate,Task

class ScheduleEntryForm(forms.ModelForm):
    class Meta:
        model = ScheduleEntry
        fields = ['roommate', 'task', 'day']
        


class UserForm(forms.ModelForm):
    class Meta:
        model = Roommate
        fields = ['name']


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name']