from django.shortcuts import render, redirect
from .models import Cours

def cours(request):
    """Une seule page pour ajouter, modifier et supprimer un cours"""
    action = request.POST.get('action', '')
    cours_id = request.POST.get('id', None)
    edit_mode = False
    current_cours = None
    
    if request.method == 'POST':
        if action == 'ajouter':
            nom = request.POST.get('nom', '')
            description = request.POST.get('description', '')
            if nom:
                Cours.objects.create(nom=nom, description=description)
                return redirect('cours')
        
        elif action == 'modifier' and cours_id:
            try:
                current_cours = Cours.objects.get(pk=cours_id)
                current_cours.nom = request.POST.get('nom', current_cours.nom)
                current_cours.description = request.POST.get('description', current_cours.description)
                current_cours.save()
                return redirect('cours')
            except Cours.DoesNotExist:
                pass
        
        elif action == 'supprimer' and cours_id:
            try:
                Cours.objects.get(pk=cours_id).delete()
                return redirect('cours')
            except Cours.DoesNotExist:
                pass
        
        elif action == 'edit' and cours_id:
            try:
                current_cours = Cours.objects.get(pk=cours_id)
                edit_mode = True
            except Cours.DoesNotExist:
                pass
    
    tous_les_cours = Cours.objects.all()
    
    return render(request, 'Cours/cours.html', {
        'cours': tous_les_cours,
        'edit_mode': edit_mode,
        'current_cours': current_cours
    })
