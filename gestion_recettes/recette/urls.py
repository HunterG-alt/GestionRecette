from django.urls import path
from . import views

urlpatterns = [
    path('', views.recette_list, name='recette_list'),
    path('create/', views.recette_create, name='recette_create'),
    path('<int:pk>/update/', views.recette_update, name='recette_update'),
    path('<int:pk>/delete/', views.recette_delete, name='recette_delete'),
]
