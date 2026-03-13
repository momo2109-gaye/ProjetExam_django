from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users.views import RegisterView
from projects.views import ProjectViewSet
from tasks.views import TaskViewSet, StatsView

router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'tasks', TaskViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('stats/', StatsView.as_view(), name='stats'),
    path('register/', RegisterView.as_view(), name='register'),
]