"""
URL configuration for crud_vetENQR project.
"""
from django.contrib import admin
from django.urls import path, include
from clientes import views  # <-- Importamos las vistas de tu app

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # La raíz muestra tu index
    path('', views.index, name='index'), 
    
    # La ruta clientes mantiene tu CRUD
    path('clientes/', include('clientes.urls')), 
]
