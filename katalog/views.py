from django.shortcuts import render, redirect, get_object_or_404
from forms import PisenForm
from models import *

# Create your views here.

def pisen_nova(request, hudebnik_id):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    if request.method == "POST":
        form = PisenForm(request.POST)
        if form.is_valid():
            pisen = form.save(commit=False)
            pisen.hudebnik = hudebnik
            pisen.save()
            return redirect("hudebnik_detail", pk=hudebnik.id)
    else:
        form = PisenForm()
    return render(request, "katalog/pisen_form.html", {"form": form, "hudebnik": hudebnik})

def  pisen_upravit()
