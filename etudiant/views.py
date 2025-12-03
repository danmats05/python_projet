from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import EtudiantForm
from .models import Etudiant
from Administration.models import Administration
from Professeur.models import Professeur

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        motdepasse = request.POST.get('motdepasse', '')
        
        user = authenticate(request, username=username, password=motdepasse)
        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect('/admin/')
            else:
                return redirect('etudiant')
        else:
            try:
                etudiant = Etudiant.objects.get(email=username, motdepasse=motdepasse)
                return redirect('etudiant')
            except Etudiant.DoesNotExist:
                try:
                    admin = Administration.objects.get(email=username, motdepasse=motdepasse)
                    return redirect('administration')
                except Administration.DoesNotExist:
                    try:
                        prof = Professeur.objects.get(email=username, motdepasse=motdepasse)
                        return redirect('professeur')
                    except Professeur.DoesNotExist:
                        return render(request, 'login.html', {'erreur': 'Identifiant ou mot de passe incorrect'})
    
    return render(request, 'login.html')

def etudiant(request):
    """Une seule page pour ajouter, modifier et supprimer un étudiant"""
    action = request.POST.get('action', '')
    etudiant_id = request.POST.get('id', None)
    edit_mode = False
    current_etudiant = None
    
    if request.method == 'POST':
        if action == 'ajouter':
            fm = EtudiantForm(request.POST)
            if fm.is_valid():
                fm.save()
                return redirect('etudiant')
        
        elif action == 'modifier' and etudiant_id:
            try:
                current_etudiant = Etudiant.objects.get(pk=etudiant_id)
                fm = EtudiantForm(request.POST, instance=current_etudiant)
                if fm.is_valid():
                    fm.save()
                    return redirect('etudiant')
                edit_mode = True
            except Etudiant.DoesNotExist:
                pass
        
        elif action == 'supprimer' and etudiant_id:
            try:
                Etudiant.objects.get(pk=etudiant_id).delete()
                return redirect('etudiant')
            except Etudiant.DoesNotExist:
                pass
        
        elif action == 'edit' and etudiant_id:
            try:
                current_etudiant = Etudiant.objects.get(pk=etudiant_id)
                fm = EtudiantForm(instance=current_etudiant)
                edit_mode = True
            except Etudiant.DoesNotExist:
                fm = EtudiantForm()
    else:
        fm = EtudiantForm()
    
    etudiants = Etudiant.objects.all()
    
    return render(request, 'etudiant/etudiant.html', {
        'form': fm,
        'etudiants': etudiants,
        'edit_mode': edit_mode,
        'current_etudiant': current_etudiant
    })
