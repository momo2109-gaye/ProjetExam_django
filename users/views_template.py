from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm, ExtendedUserCreationForm
from .models import Profile



def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('profile')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = ExtendedUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, user_type=request.POST.get('user_type'))
            return redirect('login')
    else:
        form = ExtendedUserCreationForm()
    return render(request, 'users/register.html', {'form': form})


@login_required
def profile_view(request):
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        # Créer un profil par défaut si manquant (ex: superuser)
        profile = Profile.objects.create(user=request.user, user_type='student')
        
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        email = request.POST.get('email')
        if form.is_valid():
            form.save()
            if email:
                request.user.email = email
                request.user.save()
            return redirect('profile')

    else:
        form = ProfileForm(instance=profile)
    return render(request, 'users/profile.html', {'form': form})