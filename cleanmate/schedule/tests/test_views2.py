from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from schedule.models import Roommate, Day, ScheduleEntry, Task 

 
class LogoutViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='gemini', password='gemini')
        self.client.login(username='gemini', password='gemini')

    def test_logout_view(self):
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302) 
        self.assertNotIn('_auth_user_id', self.client.session)


class UpdateStatusTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="gemini", password="gemini")
        self.day = Day.objects.create(name="Monday")
        self.roommate = Roommate.objects.create(name="isha")
        self.task = Task.objects.create(name="wash dishes")

        self.entry = ScheduleEntry.objects.create(
            roommate=self.roommate,
            day=self.day,
            task=self.task
        )

    def test_update_status_post(self):
        self.client.login(username="gemini", password="gemini")
        response = self.client.post(reverse("update_status", args=[self.entry.id]), {
        "roommate": self.roommate.id,
        "day": self.day.id,
        "task": self.task.id   
    })
        print("Form errors:", response.context["form"].errors)  
        self.assertEqual(response.status_code, 200)
