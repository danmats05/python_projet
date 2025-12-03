from django.core import validators
from django import forms
from .models import Administration

class AdministrationForm(forms.ModelForm):
    class Meta:
        model = Administration
        fields = ['nom', 'prenom', 'email', 'motdepasse']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'motdepasse': forms.PasswordInput(render_value=True, attrs={'class': 'form-control'}),
        }  