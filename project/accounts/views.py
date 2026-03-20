from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model
from django.contrib.auth import logout
from .models import Task

# Create your views here.

User = get_user_model()


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.user.role == 'ADMIN':
        users = User.objects.all()
        tasks = Task.objects.all()
    else:
        users = None
        tasks = Task.objects.filter(user=request.user)

    return render(request, 'dashboard.html', {
        'users': users,
        'tasks': tasks
    })



def delete_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.user.role == 'ADMIN':
        task.delete()

    return redirect('dashboard_view')



def delete_user_view(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.user.role == 'ADMIN':
        user.delete()

    return redirect('dashboard_view')


def logout_view(request):
    logout(request)  
    return redirect('login')