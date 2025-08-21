from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView, DeleteView
from .models import ScheduleEntry, Day, Roommate,Task
from .forms import ScheduleEntryForm, UserForm, TaskForm,RegisterForm, LoginForm
from django.views.generic.edit import FormView, View
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout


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
    
    

@login_required
def delete_user(request):
    if request.method == "POST":
        user_id = request.POST.get("user_id")
        roommate = get_object_or_404(Roommate, id=user_id)
        roommate.delete()
        return redirect('schedule')

    
    roommates = Roommate.objects.all()
    return render(request, 'schedule/delete_user.html', {'roommates': roommates})


class DeleteUserView(LoginRequiredMixin, DeleteView):
    model = Roommate
    form_class = UserForm
    template_name = 'schedule/delete_user.html'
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


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
        return redirect('schedule')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

@login_required
def update_status(request, entry_id):
    entry = ScheduleEntry.objects.get(id=entry_id)

    if request.method == 'POST':
        roommate_id = request.POST.get('roommate')
        day_id = request.POST.get('day')
        task_name = request.POST.get('task')

        entry.roommate_id = roommate_id
        entry.day_id = day_id

       
        task_obj, created = Task.objects.get_or_create(name=task_name)
        entry.task = task_obj

        entry.save()
        return HttpResponse(status=200)

    return HttpResponse(status=405)
@login_required
def user_schedule(request, user_id):
    roommate = get_object_or_404(Roommate, id=user_id)
    schedule = ScheduleEntry.objects.filter(roommate=roommate)
    return render(request, 'schedule/list.html', {'roommate': roommate, 'schedule': schedule})


class LoginView(FormView):
    template_name = 'schedule/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('schedule')

    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)
        return redirect(self.get_success_url())



class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')
