from django.urls import path
from .views import ListTodo, DetialTodo
from django.http import JsonResponse




urlpatterns = [
    path('<int:pk>/', DetialTodo.as_view()),
    path('', ListTodo.as_view()),
    
]