from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', dashboard_view, name='dashboard_view'),
    path('delete-task/<int:task_id>/', delete_task_view, name='delete_task_view'),
    path('delete-user/<int:user_id>/', delete_user_view, name='delete_user_view'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', logout_view, name='logout'),
]

