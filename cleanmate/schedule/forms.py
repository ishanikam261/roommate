from django import forms
from .models import ScheduleEntry, Roommate, Task
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User  


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class ScheduleEntryForm(forms.ModelForm):
    class Meta:
        model = ScheduleEntry
        fields = ['roommate', 'task', 'day','status']
        


class UserForm(forms.ModelForm):
    class Meta:
        model = Roommate
        fields = ['name']


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name']