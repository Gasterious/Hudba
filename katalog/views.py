from django.shortcuts import render, redirect, get_object_or_404
from .forms import PisenForm, HudebnikForm
from .models import Hudebnik, Pisen
from django.db.models import Count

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
    return render(request, "katalog/pisen_form.html", {"form": form, "action": "Nová", "hudebnik": hudebnik})

def hudebnik_novy(request):
    form = HudebnikForm(request.POST or None)
    if form.is_valid():
        hudebnik = form.save()
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/hudebnik_form.html", {"form": form, "action": "Přidat"})


def  pisen_upravit(request, hudebnik_id, pk):
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    form = PisenForm(request.POST or None, instance=pisen)
    if form.is_valid():
        form.save()
        return redirect("hudebnik_detail", pk=hudebnik_id)
    return render(request, "katalog/pisen_form.html", {"form": form, "action": "Upravit", "hudebnik": pisen.hudebnik})

def hudebnik_upravit(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    form = HudebnikForm(request.POST or None, instance=hudebnik)
    if form.is_valid():
        form.save()
        return redirect("hudebnik_detail", pk=hudebnik.id)
    return render(request, "katalog/hudebnik_form.html", {"form": form, "action": "Upravit"})


def hudebnik_detail(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    return render(request, "katalog/hudebnik_detail.html", {"hudebnik": hudebnik})

def hudebnik_seznam(request):
    hudebnici = Hudebnik.objects.annotate(pocet_pisen=Count("pisne"))
    return render(request, "katalog/hudebnik_seznam.html", {"hudebnici": hudebnici})

def hudebnik_smazat(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    if request.method == "POST":
        hudebnik.delete()
        return redirect("hudebnik_seznam")
    return render(request, "katalog/hudebnik_smazat.html", {"hudebnik": hudebnik})

def pisen_smazat(request, pk, hudebnik_id):
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    if request.method == "POST":
        pisen.delete()
        return redirect("hudebnik_detail", pk=hudebnik_id)
    return render(request, "katalog/pisen_smazat.html", {"pisen": pisen, "hudebnik": pisen.hudebnik})