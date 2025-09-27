from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone


class Reserva(models.Model):
    """Modelo para las reservas del restaurante Little Lemon"""
    
    # Opciones para las ranuras de tiempo
    RANURAS_CHOICES = [
        ('12:00', '12:00 PM'),
        ('13:00', '1:00 PM'),
        ('14:00', '2:00 PM'),
        ('15:00', '3:00 PM'),
        ('16:00', '4:00 PM'),
        ('17:00', '5:00 PM'),
        ('18:00', '6:00 PM'),
        ('19:00', '7:00 PM'),
        ('20:00', '8:00 PM'),
        ('21:00', '9:00 PM'),
        ('22:00', '10:00 PM'),
    ]
    
    nombre = models.CharField(max_length=100, verbose_name="Nombre del cliente")
    fecha_reserva = models.DateField(verbose_name="Fecha de reserva")
    ranura_reserva = models.CharField(
        max_length=5, 
        choices=RANURAS_CHOICES, 
        verbose_name="Ranura de reserva"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        # Evitar duplicados en la misma fecha y ranura
        unique_together = ['fecha_reserva', 'ranura_reserva']
        ordering = ['fecha_reserva', 'ranura_reserva']
    
    def clean(self):
        """Validación personalizada para evitar reservas en fechas pasadas"""
        if self.fecha_reserva and self.fecha_reserva < timezone.now().date():
            raise ValidationError({
                'fecha_reserva': 'No se pueden hacer reservas en fechas pasadas.'
            })
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.nombre} - {self.fecha_reserva} a las {self.ranura_reserva}"
