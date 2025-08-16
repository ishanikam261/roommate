from django.urls import path
from .views import (
    schedule_view, AddEntryView, AddUserView, AddTaskView,
    TaskUpdateView, TaskDeleteView
)

urlpatterns = [
    path('', schedule_view, name='schedule'),
    path('add/', AddEntryView.as_view(), name='add_entry'),
    path('add_user/', AddUserView.as_view(), name='add_user'),
    path('add_task/', AddTaskView.as_view(), name='add_task'),
    path('<int:pk>/update/', TaskUpdateView.as_view(), name='task_update'),  
    path('<int:pk>/delete/', TaskDeleteView.as_view(), name='schedule_delete'),
]
