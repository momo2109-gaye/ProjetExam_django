from rest_framework import permissions

class IsProjectCreator(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # obj est soit un Projet, soit une Tâche (qui a un champ projet)
        if hasattr(obj, 'creator'):
            return obj.creator == request.user
        if hasattr(obj, 'project'):
            return obj.project.creator == request.user
        return False

class IsAssignedToTask(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'assigned_to'):
            return obj.assigned_to == request.user
        return False
