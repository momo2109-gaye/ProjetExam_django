from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm
from projects.models import Project

from django.utils import timezone

@login_required
def task_list(request):
    tasks = Task.objects.filter(assigned_to=request.user) | Task.objects.filter(project__creator=request.user)
    return render(request, 'tasks/list.html', {
        'tasks': tasks.distinct().order_by('deadline'),
        'today': timezone.now().date()
    })


@login_required
def task_create(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    if project.creator != request.user:
        return redirect('project_list')
        
    if request.method == 'POST':
        form = TaskForm(request.POST, project=project, user=request.user)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            return redirect('project_list')
    else:
        form = TaskForm(project=project, user=request.user)
    return render(request, 'tasks/task_form.html', {'form': form, 'project': project})

@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    # Créateur ou personne assignée
    if task.project.creator != request.user and task.assigned_to != request.user:
        return redirect('project_list')
        
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task, project=task.project, user=request.user)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = TaskForm(instance=task, project=task.project, user=request.user)
    return render(request, 'tasks/task_form.html', {'form': form, 'task': task})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.project.creator != request.user:
        return redirect('project_list')
    task.delete()
    return redirect('project_list')

@login_required
def stats_dashboard(request):

    from django.db.models import F
    from django.utils import timezone
    now = timezone.now()
    tasks = Task.objects.filter(assigned_to=request.user)
    
    # Stats annuelle
    annual_tasks = tasks.filter(deadline__year=now.year)
    # Stats trimestrielle
    current_quarter = (now.month - 1) // 3 + 1
    quarter_tasks = tasks.filter(deadline__year=now.year, deadline__month__gte=(current_quarter-1)*3+1, deadline__month__lte=current_quarter*3)

    def calculate_stats(task_queryset):
        total = task_queryset.count()
        on_time = task_queryset.filter(status='done', completed_at__date__lte=F('deadline')).count()
        perc = (on_time / total * 100) if total else 0
        prime = 0
        if request.user.profile.user_type == 'professor':
            prime = 100000 if perc >= 100 else 30000 if perc >= 90 else 0
        return {'total': total, 'on_time': on_time, 'percentage': round(perc, 2), 'prime': prime}

    stats = {
        'annual': calculate_stats(annual_tasks),
        'quarterly': calculate_stats(quarter_tasks),
    }
    return render(request, 'tasks/stats.html', {'stats': stats})
