
from django.contrib.auth.models import User


# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import users,Task
from django.template import loader
from .forms import TaskForm
def index(request):
    myusers=users.objects.all().values()
    template=loader.get_template('home.html')
    context={
        'myusers':myusers,
    }
    return HttpResponse(template.render(context,request))


def task_list(request):
    tasks = Task.objects.all().order_by('date')
    context = {
        "tasks": tasks
    }
    return render(request, "task_list.html", context)

def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("task-list")
    else:
        form = TaskForm()

    context = {
        "form": form
    }
    return render(request, "task_form.html", context)





def task_update(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("task-list")
    else:
        form = TaskForm(instance=task)

    return render(request, "task_form.html", {"form": form})




def task_delete(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        task.delete()
        return redirect("task-list")

    #return render(request, "task_confirm_delete.html", {"task": task})
