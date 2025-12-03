from django.contrib import admin
from .models import Administration
# Register your models here.
@admin.register(Administration)

class AdministrationAdmin(admin.ModelAdmin):   
    list_display = ('id','nom', 'prenom', 'email','motdepasse')
    search_fields = ('nom', 'prenom', 'email')