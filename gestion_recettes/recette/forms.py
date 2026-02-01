from django import forms
from .models import Recette

class RecetteForm(forms.ModelForm):
    class Meta:
        model = Recette
        fields = ['montant', 'immatriculation', 'nom_chauffeur', 'note', 'date_recette']
        widgets = {
            'date_recette': forms.DateInput(attrs={'type': 'date'}),
            'note': forms.Textarea(attrs={'rows': 4}),
        }
