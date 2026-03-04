from django.shortcuts import render, redirect
# from django.contrib import messages
from .models import Tasks
# Create your views here.


def tasks(request):
    if request.method == 'POST':
        task_name = request.POST.get('tasks')

        if task_name:
            Tasks.objects.create(
                task_name = task_name
            )
            # messages.success(request, 'Task added successfully')
            return redirect(request, 'task_update')
    return render(request, 'main.html')

def task_added(request):
     all_tasks = Tasks.objects.all().order_by('-task_time')
     return render(request, 'tasks_added.html', {'tasks': all_tasks})
