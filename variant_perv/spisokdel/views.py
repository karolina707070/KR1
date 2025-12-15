
from django.shortcuts import render, redirect, get_object_or_404
from .models import Tasks, Status
from .forms import TasksForm
# Create your views here.

def index(request):
    task = Tasks.objects.all()

    completed_filter = request.GET.get('completed', '')
    if completed_filter:
        task = task.filter(completed__name=completed_filter)
    return render(request, 'index.html', {'task': task, 'completed_filter': completed_filter})


def add_data(request):
    if request.method == 'POST':
        form = TasksForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = TasksForm()

    return render(request, 'add_data.html', {'form': form})


def delete_task(request, task_id):
    task = get_object_or_404(Tasks, id=task_id)
    task.delete()
    return redirect('/')


def mm_as_completed(request, task_id):
    task = get_object_or_404(Tasks, id=task_id)

    completed_status = Status.objects.get(name='выполненная')
    task.completed = completed_status
    task.save()
    return redirect('/')