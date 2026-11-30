from django.db import models
from django.db.models.fields import TextField


# Create your models here.

class Hudebnik(models.Model):
    jmeno = models.CharField(max_length=50)
    zanr = models.CharField(max_length=50)
    rok_zalozeni = models.IntegerField()
    popis = models.CharField(max_length=200)
    def __str__(self):
        return self.jmeno, self.zanr, self.rok_zalozeni, self.popis

class Pisen(models.Model):
    nazev = models.CharField(max_length=50)
    delka = models.IntegerField()
    rok_vydani = models.IntegerField()
    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name='pisen',
    )