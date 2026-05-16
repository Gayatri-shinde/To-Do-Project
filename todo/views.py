from django.shortcuts import render, redirect
from .models import Task

def home(request):

    if request.method == 'POST':
        title = request.POST.get('title')

        if title:
            Task.objects.create(title=title)

        return redirect('home')

    tasks = Task.objects.all()

    return render(request, 'todo/home.html', {'tasks': tasks})

def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('home')

def complete_task(request, id):
    task = Task.objects.get(id=id)

    task.completed = True
    task.save()
    return redirect('home')

def update_task(request, id):

    task = Task.objects.get(id=id)

    if request.method == 'POST':

        title = request.POST.get('title')

        task.title = title
        task.save()

        return redirect('home')

    return render(request, 'todo/update.html', {'task': task})
