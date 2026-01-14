# club/admin.py - ПРАВИЛЬНО
from django.contrib import admin
from .models import Trener, Sorevnovanie, Sportsmen, Rezultat, Travma

@admin.register(Trener)
class TrenerAdmin(admin.ModelAdmin):
    list_display = ['fio', 'telefon', 'kategoria', 'oklad', 'reiting']
    search_fields = ['fio']

@admin.register(Sorevnovanie)
class SorevnovanieAdmin(admin.ModelAdmin):
    list_display = ['nazvanie', 'vid', 'kategoria', 'mesto', 'data']
    list_filter = ['vid', 'kategoria']
    search_fields = ['nazvanie', 'mesto']

@admin.register(Sportsmen)
class SportsmenAdmin(admin.ModelAdmin):
    list_display = ['familiya', 'imya', 'kategoria', 'reiting', 'trener']
    list_filter = ['kategoria', 'trener']
    search_fields = ['familiya', 'imya']

@admin.register(Rezultat)
class RezultatAdmin(admin.ModelAdmin):
    list_display = ['sportsmen', 'sorevnovanie', 'mesto', 'ball_sportsmena', 'ball_trenera']
    list_filter = ['sorevnovanie']

@admin.register(Travma)
class TravmaAdmin(admin.ModelAdmin):
    list_display = ['sportsmen', 'vid', 'data_polucheniya', 'data_vosstanovleniya']