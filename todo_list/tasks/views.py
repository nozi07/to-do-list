from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

# Create your views here.
def add_task(request):
    if request.method == "POST":
        title = request.POST['title']
        Task.objects.create(title=title)
        return redirect('/')
    
    return render(request, 'add.html')

def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'index.html', {'tasks': tasks})

def update_task(request, id):
    task  = Task.objects.get(id=id)

    if request.method == "POST":
        task.title = request.POST['title']
        task.completed = 'Completed' in request.POST
        task.save()
        return redirect('/')
    
    return render(request, 'update.html', {'task': task})

def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('/')

def show_task(request, id):
    task = Task.objects.get(id=id)
    return render(request, 'show.html', {'task': task} )
    


         