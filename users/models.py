from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    USER_TYPES = (('student', 'Étudiant'), ('professor', 'Professeur'))
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=10, choices=USER_TYPES)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.user_type}"