from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from .models import Task
from .serializers import TaskSerializer
from users.permissions import IsProjectCreator, IsAssignedToTask
from django.db.models import F

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (Task.objects.filter(project__members=self.request.user) | 
                Task.objects.filter(project__creator=self.request.user)).distinct()

    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            return [IsAuthenticated(), IsProjectCreator()]
        if self.action in ['update', 'partial_update']:
            # Seuls le créateur du projet OU la personne assignée peuvent modifier
            return [IsAuthenticated(), (IsProjectCreator | IsAssignedToTask)]
        return super().get_permissions()

    def perform_create(self, serializer):
        task = serializer.save()
        if task.assigned_to and (task.deadline - timezone.now().date()) < timedelta(days=3):
            try:
                send_mail('Tâche urgente', f'{task.title} expire bientôt !', 'admin@esmt.sn', [task.assigned_to.email])
            except:
                pass


class StatsView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        tasks = Task.objects.filter(assigned_to=request.user)
        
        # Stats annuelle
        annual_tasks = tasks.filter(deadline__year=now.year)
        # Stats trimestrielle
        current_quarter = (now.month - 1) // 3 + 1
        quarter_tasks = tasks.filter(deadline__year=now.year, deadline__month__gte=(current_quarter-1)*3+1, deadline__month__lte=current_quarter*3)

        def calculate_stats(task_queryset):
            total = task_queryset.count()
            on_time = task_queryset.filter(status='done', completed_at__date__lte=F('deadline')).count()
            perc = (on_time / total * 100) if total else 0
            prime = 0
            if request.user.profile.user_type == 'professor':
                prime = 100000 if perc >= 100 else 30000 if perc >= 90 else 0
            return {'total': total, 'on_time': on_time, 'percentage': round(perc, 2), 'prime': prime}

        return Response({
            'annual': calculate_stats(annual_tasks),
            'quarterly': calculate_stats(quarter_tasks),
            'user_type': request.user.profile.user_type,
            'message': 'Statistiques et primes calculées selon le barème ESMT (90%=30k, 100%=100k)'
        })