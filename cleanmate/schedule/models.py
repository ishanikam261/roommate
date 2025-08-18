from django.db import models

class Roommate(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Task(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Day(models.Model):
    name = models.CharField(max_length=10)  

    def __str__(self):
        return self.name

class ScheduleEntry(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    roommate = models.ForeignKey(Roommate, on_delete=models.CASCADE)
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    day = models.ForeignKey(Day, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')  # ✅ NEW

    def __str__(self):
        return f"{self.roommate.name} - {self.task.name} on {self.day.name} [{self.status}]"
