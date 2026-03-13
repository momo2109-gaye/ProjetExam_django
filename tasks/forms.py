from django import forms
from .models import Task
from django.contrib.auth.models import User
from users.models import Profile

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'deadline', 'assigned_to', 'status']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        project = kwargs.pop('project', None)
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if project:
            # On ne peut assigner qu'aux membres du projet ou au créateur
            self.fields['assigned_to'].queryset = (project.members.all() | User.objects.filter(pk=project.creator.pk)).distinct()
            
        if user and user.profile.user_type == 'student':
            # Les étudiants ne peuvent pas assigner à des professeurs
            professors = Profile.objects.filter(user_type='professor').values_list('user_id', flat=True)
            self.fields['assigned_to'].queryset = self.fields['assigned_to'].queryset.exclude(id__in=professors)
