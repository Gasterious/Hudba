from django import forms
from models import Pisen

class PisenForm(forms.ModelForm):
    class Meta:
        model = Pisen
        fields = ["nazev", "delka", "rok_vydani"]