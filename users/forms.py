from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile

class ExtendedUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text="Entrez une adresse email valide.")
    
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ('email',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': "Nom d'utilisateur"})
        self.fields['email'].widget.attrs.update({'placeholder': "Adresse Email"})
        for field in self.fields:
            if 'password' in field:
                self.fields[field].widget.attrs.update({'placeholder': "Mot de passe"})

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['user_type', 'avatar']