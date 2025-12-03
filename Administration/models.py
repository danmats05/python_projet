from django.db import models

# Create your models here.
class Administration(models.Model):
    nom = models.CharField(max_length=100, blank=False, null=False)
    prenom = models.CharField(max_length=100, blank=False, null=False)
    email = models.EmailField(unique=True, blank=False, null=False)
    motdepasse = models.CharField(max_length=100, blank=False, null=False)

    def __str__(self):
        return f"{self.nom} {self.prenom} - {self.email}"