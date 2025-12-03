"""
URL configuration for GestionEtudiant project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path
from etudiant import views as etudiant_views
from Administration import views as adminviews
from Professeur import views as professeur_views
from Cours import views as cours_views

urlpatterns = [
    # PAGE DE LOGIN 
    path('', etudiant_views.login_view, name='login'),
    
    # Admin Django
    path('admin/', admin.site.urls),
    
    # Etudiant - une seule page
    path('etudiant/', etudiant_views.etudiant, name='etudiant'),
    
    # Administration - une seule page
    path('administration/', adminviews.administration, name='administration'),
    
    # Professeur - une seule page
    path('professeur/', professeur_views.professeur, name='professeur'),
    
    # Cours - une seule page
    path('cours/', cours_views.cours, name='cours'),
]
