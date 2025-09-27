from django.contrib import admin
from .models import Reserva


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'fecha_reserva', 'ranura_reserva', 'fecha_creacion']
    list_filter = ['fecha_reserva', 'ranura_reserva']
    search_fields = ['nombre']
    date_hierarchy = 'fecha_reserva'
    ordering = ['fecha_reserva', 'ranura_reserva']
