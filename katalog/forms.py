from django import forms
from .models import Hudebnik, Pisen
from datetime import date

class PisenForm(forms.ModelForm):
    class Meta:
        model = Pisen
        fields = ["nazev", "delka", "rok_vydani"]

    def clean_rok_vydani(self):
        rok = self.cleaned_data["rok_vydani"]
        if rok > date.today().year:
            raise forms.ValidationError("Rok vydání nesmí být v budoucnosti.")
        return rok

class HudebnikForm(forms.ModelForm):
    class Meta:
        model = Hudebnik
        fields = ["jmeno", "zanr", "rok_zalozeni", "popis"]