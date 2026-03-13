from rest_framework import serializers
from .models import Task
from users.serializers import UserSerializer
from projects.serializers import ProjectSerializer

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

    def validate(self, data):
        # Étudiants ne peuvent pas assigner à professeurs
        request = self.context.get('request')
        user = request.user
        assigned_to = data.get('assigned_to')
        
        if assigned_to and user.profile.user_type == 'student' and assigned_to.profile.user_type == 'professor':
            raise serializers.ValidationError("Les étudiants ne peuvent pas assigner des tâches à des professeurs.")
        return data

    def update(self, instance, validated_data):
        user = self.context.get('request').user
        # Seul le créateur du projet peut modifier tout,
        # Sinon l'utilisateur assigné ne peut modifier que le statut
        if instance.project.creator != user and instance.assigned_to != user:
            raise serializers.PermissionDenied("Vous n'avez pas la permission de modifier cette tâche.")
        
        if instance.project.creator != user:
            # Si c'est l'utilisateur assigné (non créateur), il ne peut changer QUE le statut
            allowed_fields = {'status'}
            for field in list(validated_data.keys()):
                if field not in allowed_fields:
                    validated_data.pop(field)
                    
        return super().update(instance, validated_data)