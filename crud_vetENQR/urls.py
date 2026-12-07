"""
URL configuration for crud_vetENQR project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.shortcuts import render

urlpatterns = [
    path('admin/', admin.site.urls),
    
    
    path('', RedirectView.as_view(url='/clientes/', permanent=True)),
    
    path('clientes/', include('clientes.urls')),
]

def index(request):
    return render(request, 'clientes/indexENQR.html')