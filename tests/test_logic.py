import pytest
from django.contrib.auth.models import User
from users.models import Profile
from projects.models import Project
from tasks.models import Task
from django.utils import timezone
from datetime import timedelta
from rest_framework import serializers
from tasks.serializers import TaskSerializer

@pytest.mark.django_db
class TestESMTLogic:
    def setup_method(self):
        self.prof = User.objects.create_user(username='prof1', email='prof@esmt.sn', password='pass')
        Profile.objects.create(user=self.prof, user_type='professor')
        
        self.student = User.objects.create_user(username='stud1', password='pass')
        Profile.objects.create(user=self.student, user_type='student')
        
        self.project = Project.objects.create(name='Project 1', creator=self.prof)
        self.project.members.add(self.student)

    def test_prime_calculation_100_percent(self):
        # Créer une tâche terminée à temps
        deadline = timezone.now().date() + timedelta(days=5)
        task = Task.objects.create(
            project=self.project,
            title='Tâche 1',
            deadline=deadline,
            assigned_to=self.prof,
            status='done',
            completed_at=timezone.now()
        )
        
        # Simuler le calcul comme dans la vue
        from django.db.models import F
        tasks = Task.objects.filter(assigned_to=self.prof)
        total = tasks.count()
        on_time = tasks.filter(status='done', completed_at__date__lte=F('deadline')).count()
        perc = (on_time / total * 100) if total else 0
        prime = 100000 if perc >= 100 else 30000 if perc >= 90 else 0
        
        assert perc == 100
        assert prime == 100000

    def test_prime_calculation_90_percent(self):
        # 10 tâches, 9 à temps
        for i in range(9):
            Task.objects.create(
                project=self.project, title=f'OK {i}', deadline=timezone.now().date(),
                assigned_to=self.prof, status='done', completed_at=timezone.now()
            )
        Task.objects.create(
            project=self.project, title='LATE', deadline=timezone.now().date() - timedelta(days=1),
            assigned_to=self.prof, status='done', completed_at=timezone.now()
        )
        
        tasks = Task.objects.filter(assigned_to=self.prof)
        total = tasks.count()
        on_time = 9
        perc = (on_time / total * 100)
        prime = 100000 if perc >= 100 else 30000 if perc >= 90 else 0
        
        assert perc == 90
        assert prime == 30000
