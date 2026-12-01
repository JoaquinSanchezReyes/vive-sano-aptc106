from django.contrib import admin
from .models import TipoHerida, RegistroClinico

@admin.register(TipoHerida, RegistroClinico)
class BaseAdminRegister(admin.ModelAdmin):
    pass