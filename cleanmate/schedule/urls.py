from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import (
    schedule_view, AddEntryView, AddUserView, AddTaskView,
    TaskUpdateView, TaskDeleteView
)

urlpatterns = [
    path('', schedule_view, name='schedule'),
    path('add/', AddEntryView.as_view(), name='add_entry'),
    path('add_user/', AddUserView.as_view(), name='add_user'),
    path('delete_user/', views.delete_user, name='delete_user'),
    path('add_task/', AddTaskView.as_view(), name='add_task'),
    path('<int:pk>/update/', TaskUpdateView.as_view(), name='task_update'),  
    path('<int:pk>/delete/', TaskDeleteView.as_view(), name='schedule_delete'),
    path('register/', views.register_view, name='register'),
    path('update-status/<int:entry_id>/', views.update_status, name='update_status'),
    path('schedule/<int:user_id>/', views.user_schedule, name='user_schedule'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

]
