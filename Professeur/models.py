from django.db import models
# Create your models here.
class Professeur(models.Model):
    nom = models.CharField(max_length=100, blank=False, null=False)
    prenom = models.CharField(max_length=100, blank=False, null=False)
    email = models.EmailField(unique=True, blank=False, null=False)
    motdepasse = models.CharField(max_length=100, blank=False, null=False)