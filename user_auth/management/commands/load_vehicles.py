from django.core.management.base import BaseCommand
from user_auth.models import Marca, Modelo, Vehiculo
import random
from datetime import datetime

class Command(BaseCommand):
    help = 'Carga 15 vehículos de prueba en la base de datos'

    def handle(self, *args, **kwargs):
        # Crear marcas si no existen
        marcas_data = [
            {'nombre': 'Toyota'},
            {'nombre': 'Honda'},
            {'nombre': 'Ford'},
            {'nombre': 'Chevrolet'},
            {'nombre': 'Nissan'},
        ]
        
        for marca_data in marcas_data:
            Marca.objects.get_or_create(**marca_data)
        
        # Obtener las marcas creadas
        toyota = Marca.objects.get(nombre='Toyota')
        honda = Marca.objects.get(nombre='Honda')
        ford = Marca.objects.get(nombre='Ford')
        chevrolet = Marca.objects.get(nombre='Chevrolet')
        nissan = Marca.objects.get(nombre='Nissan')

        # Crear modelos asociados a marcas
        modelos_data = [
            {'marca': toyota, 'nombre': 'Corolla', 'tipos_permitidos': 'sedan,hatchback'},
            {'marca': toyota, 'nombre': 'RAV4', 'tipos_permitidos': 'suv'},
            {'marca': honda, 'nombre': 'Civic', 'tipos_permitidos': 'sedan,coupe'},
            {'marca': honda, 'nombre': 'CR-V', 'tipos_permitidos': 'suv'},
            {'marca': ford, 'nombre': 'Fiesta', 'tipos_permitidos': 'hatchback,sedan'},
            {'marca': ford, 'nombre': 'Ranger', 'tipos_permitidos': 'pickup'},
            {'marca': chevrolet, 'nombre': 'Spark', 'tipos_permitidos': 'hatchback'},
            {'marca': chevrolet, 'nombre': 'Silverado', 'tipos_permitidos': 'pickup'},
            {'marca': nissan, 'nombre': 'Sentra', 'tipos_permitidos': 'sedan'},
            {'marca': nissan, 'nombre': 'X-Trail', 'tipos_permitidos': 'suv'},
        ]
        
        for modelo_data in modelos_data:
            Modelo.objects.get_or_create(**modelo_data)

        # Colores disponibles
        colores = [color[0] for color in Vehiculo.COLORES]
        
        # Crear 15 vehículos de prueba
        vehiculos_data = [
            # Toyota
            {'marca': toyota, 'modelo': Modelo.objects.get(nombre='Corolla'), 'tipo': 'sedan', 'anio': 2020, 'precio': 25000, 'color': random.choice(colores), 'kilometraje': 15000},
            {'marca': toyota, 'modelo': Modelo.objects.get(nombre='RAV4'), 'tipo': 'suv', 'anio': 2021, 'precio': 32000, 'color': random.choice(colores), 'kilometraje': 8000},
            {'marca': toyota, 'modelo': Modelo.objects.get(nombre='Corolla'), 'tipo': 'hatchback', 'anio': 2019, 'precio': 22000, 'color': random.choice(colores), 'kilometraje': 25000},
            
            # Honda
            {'marca': honda, 'modelo': Modelo.objects.get(nombre='Civic'), 'tipo': 'sedan', 'anio': 2022, 'precio': 24000, 'color': random.choice(colores), 'kilometraje': 5000},
            {'marca': honda, 'modelo': Modelo.objects.get(nombre='CR-V'), 'tipo': 'suv', 'anio': 2020, 'precio': 29000, 'color': random.choice(colores), 'kilometraje': 18000},
            {'marca': honda, 'modelo': Modelo.objects.get(nombre='Civic'), 'tipo': 'coupe', 'anio': 2021, 'precio': 26000, 'color': random.choice(colores), 'kilometraje': 12000},
            
            # Ford
            {'marca': ford, 'modelo': Modelo.objects.get(nombre='Fiesta'), 'tipo': 'hatchback', 'anio': 2018, 'precio': 18000, 'color': random.choice(colores), 'kilometraje': 30000},
            {'marca': ford, 'modelo': Modelo.objects.get(nombre='Ranger'), 'tipo': 'pickup', 'anio': 2022, 'precio': 35000, 'color': random.choice(colores), 'kilometraje': 7000},
            {'marca': ford, 'modelo': Modelo.objects.get(nombre='Fiesta'), 'tipo': 'sedan', 'anio': 2019, 'precio': 19000, 'color': random.choice(colores), 'kilometraje': 22000},
            
            # Chevrolet
            {'marca': chevrolet, 'modelo': Modelo.objects.get(nombre='Spark'), 'tipo': 'hatchback', 'anio': 2020, 'precio': 15000, 'color': random.choice(colores), 'kilometraje': 20000},
            {'marca': chevrolet, 'modelo': Modelo.objects.get(nombre='Silverado'), 'tipo': 'pickup', 'anio': 2021, 'precio': 40000, 'color': random.choice(colores), 'kilometraje': 10000},
            
            # Nissan
            {'marca': nissan, 'modelo': Modelo.objects.get(nombre='Sentra'), 'tipo': 'sedan', 'anio': 2022, 'precio': 23000, 'color': random.choice(colores), 'kilometraje': 3000},
            {'marca': nissan, 'modelo': Modelo.objects.get(nombre='X-Trail'), 'tipo': 'suv', 'anio': 2020, 'precio': 28000, 'color': random.choice(colores), 'kilometraje': 15000},
            
            # Algunos adicionales
            {'marca': toyota, 'modelo': Modelo.objects.get(nombre='RAV4'), 'tipo': 'suv', 'anio': 2019, 'precio': 27000, 'color': random.choice(colores), 'kilometraje': 25000},
            {'marca': honda, 'modelo': Modelo.objects.get(nombre='CR-V'), 'tipo': 'suv', 'anio': 2021, 'precio': 31000, 'color': random.choice(colores), 'kilometraje': 9000},
            {'marca': ford, 'modelo': Modelo.objects.get(nombre='Ranger'), 'tipo': 'pickup', 'anio': 2020, 'precio': 33000, 'color': random.choice(colores), 'kilometraje': 12000},
        ]
        
        for vehiculo_data in vehiculos_data:
            Vehiculo.objects.get_or_create(**vehiculo_data)
        
        self.stdout.write(self.style.SUCCESS('Se han creado 15 vehículos de prueba en el inventario'))