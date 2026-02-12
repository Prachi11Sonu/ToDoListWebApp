from django.urls import path
from . import views
from django.contrib import admin
from .views import task_list,task_create,task_update,task_delete

urlpatterns = [
   # path('admin/', admin.site.urls),
    path('', views.index, name='home'),
    path('home/',views.index, name='index'),
    path("tasks/", views.task_list, name="task-list"),
    path("add/", views.task_create, name="task-add"),
    # path("edit/", views.task_update, name="task-update"),
    path('edit/<int:id>/', views.task_update, name='task-update'),
    path('delete/<int:id>/', views.task_delete, name='task-delete'),
]
