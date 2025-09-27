from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/reservas/', views.obtener_reservas, name='obtener_reservas'),
    path('api/reservas/crear/', views.crear_reserva, name='crear_reserva'),
    path('api/reservas/<str:fecha>/', views.reservas_por_fecha, name='reservas_por_fecha'),
    path('api/ranuras-disponibles/<str:fecha>/', views.obtener_ranuras_disponibles, name='ranuras_disponibles'),
    path('reservas/', views.pagina_reservas, name='pagina_reservas'),
]
