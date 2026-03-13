import pytest
from django.contrib.auth.models import User
from users.models import Profile
from projects.models import Project
from tasks.models import Task
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_task_creation():
    user = User.objects.create_user(username='prof', password='pass')
    Profile.objects.create(user=user, user_type='professor')
    project = Project.objects.create(name='TestProj', creator=user)
    task = Task.objects.create(project=project, title='Test', deadline='2026-12-31')
    assert task.title == 'Test'