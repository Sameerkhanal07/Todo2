from django.urls import path

from todo_app import views
from .views import todo_delete

urlpatterns = [
    path("", views.todo_list, name="Todo_list" ),
    path("delete/<int:id>/", views.todo_delete, name='Todo_delete'),
]
