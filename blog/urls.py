from django.urls import path
from blog import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('agregar-autor/', views.agregar_autor, name='agregar_autor'),
    path('agregar-categoria/', views.agregar_categoria, name='agregar_categoria'),
    path('agregar-post/', views.agregar_post, name='agregar_post'),
    path('buscar-post/', views.buscar_post, name='buscar_post'),
    
    path('lista/', views.lista_posts, name='lista_posts'),
]

# Cambio para forzar commit