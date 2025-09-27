from django import forms
from django.core.exceptions import ValidationError
from .models import Reserva
from django.utils import timezone


class ReservaForm(forms.ModelForm):
    """Formulario para crear y editar reservas"""
    
    class Meta:
        model = Reserva
        fields = ['nombre', 'fecha_reserva', 'ranura_reserva']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese su nombre completo',
                'required': True
            }),
            'fecha_reserva': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
                'required': True,
                'min': timezone.now().date().strftime('%Y-%m-%d')
            }),
            'ranura_reserva': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            })
        }
        labels = {
            'nombre': 'Nombre completo',
            'fecha_reserva': 'Fecha de reserva',
            'ranura_reserva': 'Hora de reserva'
        }
    
    def clean_fecha_reserva(self):
        """Validar que la fecha no sea en el pasado"""
        fecha = self.cleaned_data.get('fecha_reserva')
        if fecha and fecha < timezone.now().date():
            raise ValidationError('No se pueden hacer reservas en fechas pasadas.')
        return fecha
    
    def clean(self):
        """Validación personalizada para evitar duplicados"""
        cleaned_data = super().clean()
        fecha = cleaned_data.get('fecha_reserva')
        ranura = cleaned_data.get('ranura_reserva')
        
        if fecha and ranura:
            # Verificar si ya existe una reserva para esta fecha y ranura
            if self.instance.pk:
                # Si estamos editando, excluir la instancia actual
                existing = Reserva.objects.filter(
                    fecha_reserva=fecha,
                    ranura_reserva=ranura
                ).exclude(pk=self.instance.pk)
            else:
                # Si estamos creando, verificar todas las reservas
                existing = Reserva.objects.filter(
                    fecha_reserva=fecha,
                    ranura_reserva=ranura
                )
            
            if existing.exists():
                raise ValidationError(
                    f'Ya existe una reserva para el {fecha} a las {ranura}. '
                    'Por favor, seleccione otra fecha u hora.'
                )
        
        return cleaned_data
