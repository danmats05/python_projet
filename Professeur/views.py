from django.shortcuts import render, redirect
from .forms import ProfesseurForm
from .models import Professeur

def professeur(request):
    """Une seule page pour ajouter, modifier et supprimer un professeur"""
    action = request.POST.get('action', '')
    prof_id = request.POST.get('id', None)
    edit_mode = False
    current_prof = None
    
    if request.method == 'POST':
        if action == 'ajouter':
            fm = ProfesseurForm(request.POST)
            if fm.is_valid():
                fm.save()
                return redirect('professeur')
        
        elif action == 'modifier' and prof_id:
            try:
                current_prof = Professeur.objects.get(pk=prof_id)
                fm = ProfesseurForm(request.POST, instance=current_prof)
                if fm.is_valid():
                    fm.save()
                    return redirect('professeur')
                edit_mode = True
            except Professeur.DoesNotExist:
                pass
        
        elif action == 'supprimer' and prof_id:
            try:
                Professeur.objects.get(pk=prof_id).delete()
                return redirect('professeur')
            except Professeur.DoesNotExist:
                pass
        
        elif action == 'edit' and prof_id:
            try:
                current_prof = Professeur.objects.get(pk=prof_id)
                fm = ProfesseurForm(instance=current_prof)
                edit_mode = True
            except Professeur.DoesNotExist:
                fm = ProfesseurForm()
    else:
        fm = ProfesseurForm()
    
    professeurs = Professeur.objects.all()
    
    return render(request, 'Professeur/professeur.html', {
        'form': fm,
        'professeurs': professeurs,
        'edit_mode': edit_mode,
        'current_prof': current_prof
    })