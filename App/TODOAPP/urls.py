from django.urls import path
from . import views

app_name = 'TODOAPP'

urlpatterns = [
    path('', views.task_list, name="task_list"),
    path('add/', views.task_add, name="task_add"),
    path('edit/<int:pk>/', views.task_update, name="task_update"),
    path('delete/<int:pk>/', views.task_delete, name="task_delete"),
    path('toggle/<int:pk>/', views.toggle, name="toggle"),
]