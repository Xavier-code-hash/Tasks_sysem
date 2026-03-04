from django.urls import path
from task_manager import views

urlpatterns = [
    path('', views.tasks, name = 'main'),
    path('task_added', views.tasks, name = 'task_update')
]
