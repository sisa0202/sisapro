from django.db import models
from django.contrib.auth.models import User

# Nuevos modelos agregados
class Marca(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.nombre

class Modelo(models.Model):
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50)
    tipos_permitidos = models.CharField(max_length=100)  # Guardar como CSV o JSON
    
    def __str__(self):
        return f"{self.marca.nombre} {self.nombre}"

# Modelo Vehiculo actualizado
class Vehiculo(models.Model):
    TIPO_VEHICULO = [
        ('sedan', 'Sedán'),
        ('suv', 'SUV'),
        ('pickup', 'Pickup'),
        ('hatchback', 'Hatchback'),
        ('coupe', 'Coupé'),
        ('convertible', 'Convertible'),
        ('minivan', 'Minivan'),
    ]
    
    COLORES = [
        ('blanco', 'Blanco'),
        ('negro', 'Negro'),
        # ... (tus otros colores)
    ]
    
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE)
    modelo = models.ForeignKey(Modelo, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=20, choices=TIPO_VEHICULO)
    anio = models.PositiveIntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    color = models.CharField(max_length=20, choices=COLORES)
    kilometraje = models.PositiveIntegerField(default=0)
    disponible = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.marca.nombre} {self.modelo.nombre} ({self.anio})"

# Modelo Venta (se mantiene igual)
class Venta(models.Model):
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)
    vendedor = models.ForeignKey(User, on_delete=models.CASCADE)
    nombre_cliente = models.CharField(max_length=100)
    email_cliente = models.EmailField()
    telefono_cliente = models.CharField(max_length=20)
    fecha_venta = models.DateTimeField(auto_now_add=True)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    notas = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"Venta {self.vehiculo} - {self.nombre_cliente}"