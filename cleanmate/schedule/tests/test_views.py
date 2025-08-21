from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from schedule.models import Roommate, Day, ScheduleEntry,Task


class ScheduleViewTest(TestCase):
   

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='gemini', password='gemini')
        self.roommate = Roommate.objects.create(name='isha')
        self.day = Day.objects.create(name='Monday')
        self.task = Task.objects.create(name='Clean kitchen') 
        ScheduleEntry.objects.create(roommate=self.roommate, day=self.day, task=self.task)  

    def test_schedule_view_authenticated(self):
        self.client.login(username='gemini', password='gemini')
        response = self.client.get(reverse('schedule'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'schedule/schedule.html')
        self.assertContains(response, 'Clean kitchen')


class LoginViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='gemini', password='gemini')

    def test_login_view_redirects(self):
        response = self.client.post(reverse('login'), {
            'username': 'gemini',
            'password': 'gemini'
        })
        self.assertEqual(response.status_code, 302) 
        self.assertTrue('_auth_user_id' in self.client.session)


