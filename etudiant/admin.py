from django.contrib import admin
from .models import Etudiant
# Register your models here.
@admin.register(Etudiant)

class EtudiantAdmin(admin.ModelAdmin):   
    list_display = ('id','nom', 'prenom', 'email','motdepasse')
    search_fields = ('nom', 'prenom', 'email')