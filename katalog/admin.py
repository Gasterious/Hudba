from django.contrib import admin
from .models import Hudebnik, Pisen

# Register your models here.

class PisenInline(admin.StackedInline):
    model = Pisen
    extra = 1

@admin.register(Hudebnik)
class HudebnikAdmin(admin.ModelAdmin):
    inlines = [PisenInline]

admin.site.register(Pisen)

