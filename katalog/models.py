from django.core.validators import MinValueValidator
from django.db import models


# Create your models here.

class Hudebnik(models.Model):
    class Meta: ordering = ["jmeno"]
    jmeno = models.CharField(max_length=50)
    zanr = models.CharField(max_length=50)
    rok_zalozeni = models.IntegerField()
    popis = models.TextField()
    def __str__(self):
        return self.jmeno

class Pisen(models.Model):
    class Meta: ordering = ["nazev"]
    nazev = models.CharField(max_length=50)
    delka = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    rok_vydani = models.IntegerField()
    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name='pisne',
    )
    def __str__(self):
        return self.nazev

    def delka_text(self):
        minuty, sekundy = divmod(self.delka, 60)
        return f"{minuty}:{sekundy:02d}"