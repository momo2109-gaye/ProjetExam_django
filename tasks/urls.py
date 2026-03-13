from django.urls import path
from . import views_template

urlpatterns = [
    path('', views_template.task_list, name='task_list'),
    path('create/<int:project_id>/', views_template.task_create, name='task_create'),
    path('dashboard/', views_template.stats_dashboard, name='stats_dashboard'),
    path('<int:pk>/edit/', views_template.task_edit, name='task_edit'),

    path('<int:pk>/delete/', views_template.task_delete, name='task_delete'),
]