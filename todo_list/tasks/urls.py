from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list),
    path('add/', views.add_task),
    path('update/<int:id>/', views.update_task),
    path('delete/<int:id>/', views.delete_task),
    path('show/<int:id>/', views.show_task),
]