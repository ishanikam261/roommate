from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from schedule.models import Roommate, Day, Task, ScheduleEntry


class ScheduleViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='gemini', password='gemini')
        self.client.login(username='gemini', password='gemini')

        self.roommate = Roommate.objects.create(name="Isha")
        self.day = Day.objects.create(name="Monday")
        self.task = Task.objects.create(name="Clean kitchen")
        self.entry = ScheduleEntry.objects.create(roommate=self.roommate, day=self.day, task=self.task)

    def test_schedule_view(self):
        response = self.client.get(reverse('schedule'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'schedule/schedule.html')

    def test_add_entry_view_get(self):
        response = self.client.get(reverse('add_entry'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'schedule/add_entry.html')

    def test_add_user_view_get(self):
        response = self.client.get(reverse('add_user'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'schedule/add_user.html')

    def test_delete_user_get(self):
        response = self.client.get(reverse('delete_user'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'schedule/delete_user.html')

    def test_delete_user_post(self):
        response = self.client.post(reverse('delete_user'), {
            'user_id': self.roommate.id
        })
        self.assertRedirects(response, reverse('schedule'))
        self.assertFalse(Roommate.objects.filter(id=self.roommate.id).exists())

    def test_add_task_view_get(self):
        response = self.client.get(reverse('add_task'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'schedule/add_task.html')

    def test_task_update_view_post(self):
        url = reverse('task_update', args=[self.entry.id])
        response = self.client.post(url, {
            'roommate': self.roommate.id,
            'day': self.day.id,
            'task': self.task.id,
        })
        self.assertRedirects(response, reverse('schedule'))

    def test_task_delete_view_post(self):
        url = reverse('schedule_delete', args=[self.entry.id])
        response = self.client.post(url)
        self.assertRedirects(response, reverse('schedule'))
        self.assertFalse(ScheduleEntry.objects.filter(id=self.entry.id).exists())

    def test_register_view_get(self):
        self.client.logout()
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'register.html')

    def test_register_view_post(self):
        self.client.logout()
        response = self.client.post(reverse('register'), {
            'username': 'gauri',
            'password1': 'lalita1234',
            'password2': 'lalita1234',
        })
        self.assertEqual(response.status_code, 302) 

    def test_update_status_post(self):
        url = reverse('update_status', args=[self.entry.id])
        response = self.client.post(url, {
            'roommate': self.roommate.id,
            'day': self.day.id,
            'task': 'Clean kitchen (Updated)'
        })
        self.assertEqual(response.status_code, 200)
        self.entry.refresh_from_db()
        self.assertEqual(self.entry.task.name, 'Clean kitchen (Updated)')

    def test_user_schedule_view(self):
        url = reverse('user_schedule', args=[self.roommate.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'schedule/list.html')

    def test_login_view_post(self):
        self.client.logout()
        response = self.client.post(reverse('login'), {
            'username': 'gemini',
            'password': 'gemini',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue('_auth_user_id' in self.client.session)

    def test_logout_view(self):
        response = self.client.get(reverse('logout'))
        self.assertRedirects(response, reverse('login'))
        self.assertNotIn('_auth_user_id', self.client.session)
