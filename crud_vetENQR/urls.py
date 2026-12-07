"""
URL configuration for crud_vetENQR project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView  # <-- Importamos esto para la redirección

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Si entran a la raíz (la URL vacía), los manda a /clientes/
    path('', RedirectView.as_view(url='/clientes/', permanent=True)),
    
    path('clientes/', include('clientes.urls')),
]