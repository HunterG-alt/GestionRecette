from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest
from .models import Recette
from .forms import RecetteForm

def recette_list(request: HttpRequest):
    recettes = Recette.objects.all().order_by('-date_recette')
    return render(request, 'recette/recette_list.html', {'recettes': recettes})

def recette_create(request: HttpRequest):
    if request.method == 'POST':
        form = RecetteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('recette_list')
    else:
        form = RecetteForm()
    return render(request, 'recette/recette_form.html', {'form': form, 'title': 'Ajouter une recette'})

def recette_update(request: HttpRequest, pk):
    recette = get_object_or_404(Recette, pk=pk)
    if request.method == 'POST':
        form = RecetteForm(request.POST, instance=recette)
        if form.is_valid():
            form.save()
            return redirect('recette_list')
    else:
        form = RecetteForm(instance=recette)
    return render(request, 'recette/recette_form.html', {'form': form, 'title': 'Modifier une recette'})

def recette_delete(request: HttpRequest, pk):
    recette = get_object_or_404(Recette, pk=pk)
    if request.method == 'POST':
        recette.delete()
        return redirect('recette_list')
    return render(request, 'recette/recette_confirm_delete.html', {'recette': recette})
