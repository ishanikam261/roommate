from django.contrib import admin
from .models import Roommate, Task, Day, ScheduleEntry

@admin.register(Roommate)
class RoommateAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Day)
class DayAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(ScheduleEntry)
class ScheduleEntryAdmin(admin.ModelAdmin):
    list_display = ('id', 'roommate', 'task', 'day')
    list_filter = ('day', 'roommate')
    search_fields = ('roommate__name', 'task__name', 'day__name')
