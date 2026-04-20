from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Task

# Create your views here.

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'index.html', {"tasks" : tasks})

def task_add(request):
    if request.method == "POST":
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Task.objects.create(title=title, description=description)
            return redirect(reverse('TODOAPP:task_list'))
        error = "Title can't be empty"
        return render(request, 'taskadd.html', {"error":error})
    return render(request, 'taskadd.html')

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        task_completion = request.POST.get('task_completion') == 'on'
        if title:
            task.title = title
            task.description = description
            task.task_completion = task_completion
            task.save()
            return redirect(reverse('TODOAPP:task_list'))
        return render(request, 'task_update.html', {"task":task, "error" : "Title can't be empty"})
    return render(request, 'task_update.html', {"task":task})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect('TODOAPP:task_list') 
    return render(request, 'confirmation_delete.html', {"task":task})

def toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.task_completion = not task.task_completion
        task.save()
    return redirect('TODOAPP:task_list')