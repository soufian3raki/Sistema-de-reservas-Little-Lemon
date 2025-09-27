from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Reserva
from .forms import ReservaForm
import json


def home(request):
    """Vista principal con el formulario de reserva"""
    form = ReservaForm()
    
    # Obtener reservas para mostrar en la página
    reservas = Reserva.objects.all().order_by('-fecha_creacion')[:10]
    
    context = {
        'form': form,
        'reservas': reservas,
        'fecha_actual': timezone.now().date().strftime('%Y-%m-%d')
    }
    
    return render(request, 'restaurante/home.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def crear_reserva(request):
    """API endpoint para crear una nueva reserva"""
    try:
        data = json.loads(request.body)
        form = ReservaForm(data)
        
        if form.is_valid():
            reserva = form.save()
            return JsonResponse({
                'success': True,
                'message': 'Reserva creada exitosamente',
                'reserva': {
                    'id': reserva.id,
                    'nombre': reserva.nombre,
                    'fecha_reserva': reserva.fecha_reserva.strftime('%Y-%m-%d'),
                    'ranura_reserva': reserva.ranura_reserva
                }
            })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Error en la validación',
                'errors': form.errors
            }, status=400)
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': f'Error del servidor: {str(e)}'
        }, status=500)


def obtener_reservas(request):
    """API endpoint para obtener todas las reservas en formato JSON"""
    reservas = Reserva.objects.all().order_by('fecha_reserva', 'ranura_reserva')
    
    reservas_data = []
    for reserva in reservas:
        reservas_data.append({
            'id': reserva.id,
            'nombre': reserva.nombre,
            'fecha_reserva': reserva.fecha_reserva.strftime('%Y-%m-%d'),
            'ranura_reserva': reserva.ranura_reserva,
            'fecha_creacion': reserva.fecha_creacion.strftime('%Y-%m-%d %H:%M:%S')
        })
    
    return JsonResponse({
        'reservas': reservas_data,
        'total': len(reservas_data)
    })


def reservas_por_fecha(request, fecha):
    """API endpoint para obtener reservas de una fecha específica"""
    try:
        reservas = Reserva.objects.filter(fecha_reserva=fecha).order_by('ranura_reserva')
        
        if not reservas.exists():
            return JsonResponse({
                'reservas': [],
                'fecha': fecha,
                'mensaje': 'No hay reservas para esa fecha'
            })
        
        reservas_data = []
        for reserva in reservas:
            reservas_data.append({
                'id': reserva.id,
                'nombre': reserva.nombre,
                'fecha_reserva': reserva.fecha_reserva.strftime('%Y-%m-%d'),
                'ranura_reserva': reserva.ranura_reserva,
                'fecha_creacion': reserva.fecha_creacion.strftime('%Y-%m-%d %H:%M:%S')
            })
        
        return JsonResponse({
            'reservas': reservas_data,
            'fecha': fecha,
            'total': len(reservas_data)
        })
        
    except Exception as e:
        return JsonResponse({
            'error': f'Error al obtener reservas: {str(e)}'
        }, status=500)


def obtener_ranuras_disponibles(request, fecha):
    """API endpoint para obtener las ranuras disponibles para una fecha específica"""
    try:
        reservas_existentes = Reserva.objects.filter(fecha_reserva=fecha).values_list('ranura_reserva', flat=True)
        
        # Todas las ranuras posibles
        todas_ranuras = [choice[0] for choice in Reserva.RANURAS_CHOICES]
        
        # Ranuras disponibles (no reservadas)
        ranuras_disponibles = [ranura for ranura in todas_ranuras if ranura not in reservas_existentes]
        
        return JsonResponse({
            'fecha': fecha,
            'ranuras_disponibles': ranuras_disponibles,
            'ranuras_ocupadas': list(reservas_existentes)
        })
        
    except Exception as e:
        return JsonResponse({
            'error': f'Error al obtener ranuras disponibles: {str(e)}'
        }, status=500)


def pagina_reservas(request):
    """Página que muestra todas las reservas en formato JSON"""
    reservas = Reserva.objects.all().order_by('fecha_reserva', 'ranura_reserva')
    
    context = {
        'reservas': reservas
    }
    
    return render(request, 'restaurante/reservas.html', context)
