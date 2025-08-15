# tools/models.py
from django.db import models
from django.contrib.auth.models import User


class Vehiculo(models.Model):
    TIPO_VEHICULO = [
        ('sedan', 'Sedán'),
        ('pickup', 'Pickup'),
        ('suv', 'SUV'),
        ('hatchback', 'Hatchback'),
        ('coupe', 'Coupé'),
        ('convertible', 'Convertible'),
        ('van', 'Van'),
        ('otro', 'Otro'),
    ]

    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    tipo = models.CharField(max_length=20, choices=TIPO_VEHICULO)
    anio = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    color = models.CharField(max_length=30)
    kilometraje = models.PositiveIntegerField()
    disponible = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.anio})"

    class Meta:
        ordering = ['-fecha_registro']


class Venta(models.Model):
    vehiculo = models.ForeignKey(
        Vehiculo,
        on_delete=models.CASCADE,
        related_name='ventas'
    )
    vendedor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='ventas_tools'  # nombre único
    )
    nombre_cliente = models.CharField(max_length=100)
    email_cliente = models.EmailField(blank=True)
    telefono_cliente = models.CharField(max_length=20, blank=True)
    precio_venta = models.DecimalField(max_digits=12, decimal_places=2)
    notas = models.TextField(blank=True, default="")  # <-- Corregido
    fecha_venta = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Venta de {self.vehiculo} a {self.nombre_cliente}"

    class Meta:
        ordering = ['-fecha_venta']
