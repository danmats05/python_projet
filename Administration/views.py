from django.shortcuts import render, redirect
from .forms import AdministrationForm
from .models import Administration

def administration(request):
    """Une seule page pour ajouter, modifier et supprimer un administrateur"""
    action = request.POST.get('action', '')
    admin_id = request.POST.get('id', None)
    edit_mode = False
    current_admin = None
    
    if request.method == 'POST':
        if action == 'ajouter':
            fm = AdministrationForm(request.POST)
            if fm.is_valid():
                fm.save()
                return redirect('administration')
        
        elif action == 'modifier' and admin_id:
            try:
                current_admin = Administration.objects.get(pk=admin_id)
                fm = AdministrationForm(request.POST, instance=current_admin)
                if fm.is_valid():
                    fm.save()
                    return redirect('administration')
                edit_mode = True
            except Administration.DoesNotExist:
                pass
        
        elif action == 'supprimer' and admin_id:
            try:
                Administration.objects.get(pk=admin_id).delete()
                return redirect('administration')
            except Administration.DoesNotExist:
                pass
        
        elif action == 'edit' and admin_id:
            try:
                current_admin = Administration.objects.get(pk=admin_id)
                fm = AdministrationForm(instance=current_admin)
                edit_mode = True
            except Administration.DoesNotExist:
                fm = AdministrationForm()
    else:
        fm = AdministrationForm()
    
    admins = Administration.objects.all()
    
    return render(request, 'Administration/administration.html', {
        'form': fm,
        'admins': admins,
        'edit_mode': edit_mode,
        'current_admin': current_admin
    })