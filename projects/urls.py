from django.urls import path
from .views_template import project_list, project_create, project_edit, project_delete

urlpatterns = [
    path('', project_list, name='project_list'),
    path('create/', project_create, name='project_create'),
    path('<int:pk>/edit/', project_edit, name='project_edit'),
    path('<int:pk>/delete/', project_delete, name='project_delete'),
]