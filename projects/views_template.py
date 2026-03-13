from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ProjectForm
from .models import Project

@login_required
def project_list(request):
    projects = (Project.objects.filter(members=request.user) | Project.objects.filter(creator=request.user)).distinct()
    return render(request, 'projects/list.html', {'projects': projects})

@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.creator = request.user
            project.save()
            form.save_m2m()  # Important for ManyToMany fields when using commit=False
            return redirect('project_list')
    form = ProjectForm()
    return render(request, 'projects/create.html', {'form': form})


@login_required
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    # Protection : seul le créateur peut modifier le projet (ou modifier selon vos règles)
    if project.creator != request.user:
        return redirect('project_list')
        
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/create.html', {'form': form})


@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.creator != request.user:
        return redirect('project_list')
    if request.method == 'POST':
        project.delete()
        return redirect('project_list')
    return render(request, 'projects/delete.html', {'project': project})