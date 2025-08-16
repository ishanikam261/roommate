from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView, DeleteView
from .models import ScheduleEntry, Day, Roommate
from .forms import ScheduleEntryForm, UserForm, TaskForm


def schedule_view(request):
    days = Day.objects.all()
    schedule = {day.name: ScheduleEntry.objects.filter(day=day) for day in days}
    roommates = Roommate.objects.all()
    return render(request, 'schedule/schedule.html', {
        'schedule': schedule,
        'roommates': roommates,
    })


class AddEntryView(LoginRequiredMixin, CreateView):
    model = ScheduleEntry
    form_class = ScheduleEntryForm
    template_name = 'schedule/add_entry.html'
    success_url = reverse_lazy('schedule')


class AddUserView(LoginRequiredMixin, CreateView):
    model = Roommate
    form_class = UserForm
    template_name = 'schedule/add_user.html'
    success_url = reverse_lazy('schedule')


class AddTaskView(LoginRequiredMixin, CreateView):
    model = ScheduleEntry 
    form_class = TaskForm
    template_name = 'schedule/add_task.html'
    success_url = reverse_lazy('schedule')


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = ScheduleEntry
    template_name = 'schedule/update.html'
    fields = ['roommate', 'day', 'task']
    success_url = reverse_lazy('schedule')


class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = ScheduleEntry
    template_name = 'schedule/delete.html'
    success_url = reverse_lazy('schedule')
