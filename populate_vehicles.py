# populate_vehicles.py
import random
from decimal import Decimal
import django
import os

# Configura Django si lo ejecutas desde un script externo
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "SISAPRO.settings")
django.setup()

from tools.models import Vehiculo

# Colores de ejemplo
colores = [
    "Negro", "Blanco", "Gris", "Plata", "Azul", "Rojo", "Verde", "Amarillo",
    "Naranja", "Marrón", "Beige", "Dorado", "Violeta", "Turquesa",
    "Rosa", "Celeste", "Burdeos", "Arena", "Champán", "Grafito"
]

# Diccionario completo de marcas y modelos (50 marcas)
marcas_modelos = {
    "Toyota": [
        ("Corolla", "sedan"), ("Camry", "sedan"), ("RAV4", "suv"), ("Highlander", "suv"),
        ("Prius", "sedan"), ("Tacoma", "pickup"), ("Tundra", "pickup"), ("Sienna", "van"),
        ("4Runner", "suv"), ("Land Cruiser", "suv"), ("Yaris", "sedan"), ("C-HR", "suv"),
        ("Avalon", "sedan"), ("Sequoia", "suv"), ("GR Supra", "coupe")
    ],
    "Volkswagen": [
        ("Golf", "hatchback"), ("Jetta", "sedan"), ("Passat", "sedan"), ("Tiguan", "suv"),
        ("Atlas", "suv"), ("Arteon", "sedan"), ("ID.4", "suv"), ("Polo", "hatchback"),
        ("T-Roc", "suv"), ("Touareg", "suv"), ("Beetle", "sedan"), ("CC", "sedan"),
        ("Up!", "hatchback"), ("Amarok", "pickup"), ("ID.3", "hatchback")
    ],
    "Ford": [
        ("F-150", "pickup"), ("Mustang", "coupe"), ("Explorer", "suv"), ("Escape", "suv"),
        ("Focus", "hatchback"), ("Fusion", "sedan"), ("Ranger", "pickup"), ("Edge", "suv"),
        ("Bronco", "suv"), ("Expedition", "suv"), ("Transit", "van"), ("EcoSport", "suv"),
        ("Taurus", "sedan"), ("Fiesta", "hatchback"), ("Maverick", "pickup")
    ],
    "Chevrolet": [
        ("Silverado", "pickup"), ("Camaro", "coupe"), ("Equinox", "suv"), ("Tahoe", "suv"),
        ("Suburban", "suv"), ("Malibu", "sedan"), ("Traverse", "suv"), ("Spark", "hatchback"),
        ("Trax", "suv"), ("Bolt EV", "hatchback"), ("Corvette", "coupe"), ("Impala", "sedan"),
        ("Blazer", "suv"), ("Colorado", "pickup"), ("Cruze", "sedan")
    ],
    "Honda": [
        ("Civic", "sedan"), ("Accord", "sedan"), ("CR-V", "suv"), ("Pilot", "suv"),
        ("HR-V", "suv"), ("Odyssey", "van"), ("Fit", "hatchback"), ("Ridgeline", "pickup"),
        ("Passport", "suv"), ("Insight", "sedan"), ("S2000", "coupe"), ("Element", "suv"),
        ("Clarity", "sedan"), ("Legend", "sedan"), ("NSX", "coupe")
    ],
    "BMW": [
        ("Serie 3", "sedan"), ("Serie 5", "sedan"), ("Serie 7", "sedan"), ("X3", "suv"),
        ("X5", "suv"), ("X7", "suv"), ("i8", "coupe"), ("Z4", "coupe"), ("M3", "sedan"),
        ("M5", "sedan"), ("i3", "hatchback"), ("X1", "suv"), ("X6", "suv"), ("2 Series", "coupe"),
        ("8 Series", "coupe")
    ],
    "Mercedes-Benz": [
        ("Clase C", "sedan"), ("Clase E", "sedan"), ("Clase S", "sedan"), ("GLA", "suv"),
        ("GLC", "suv"), ("GLE", "suv"), ("GLS", "suv"), ("A-Class", "hatchback"),
        ("CLA", "coupe"), ("AMG GT", "coupe"), ("EQC", "suv"), ("Sprinter", "van"),
        ("SL", "coupe"), ("GLB", "suv"), ("Maybach", "sedan")
    ],
    "Audi": [
        ("A3", "hatchback"), ("A4", "sedan"), ("A6", "sedan"), ("A8", "sedan"),
        ("Q3", "suv"), ("Q5", "suv"), ("Q7", "suv"), ("Q8", "suv"), ("e-tron", "suv"),
        ("TT", "coupe"), ("R8", "coupe"), ("S4", "sedan"), ("RS6", "sedan"),
        ("A5", "coupe"), ("SQ7", "suv")
    ],
    "Nissan": [
        ("Sentra", "sedan"), ("Altima", "sedan"), ("Maxima", "sedan"), ("Rogue", "suv"),
        ("Pathfinder", "suv"), ("Armada", "suv"), ("Kicks", "suv"), ("Murano", "suv"),
        ("Frontier", "pickup"), ("Titan", "pickup"), ("370Z", "coupe"), ("GT-R", "coupe"),
        ("Leaf", "hatchback"), ("Versa", "sedan"), ("NV200", "van")
    ],
    "Hyundai": [
        ("Elantra", "sedan"), ("Sonata", "sedan"), ("Tucson", "suv"), ("Santa Fe", "suv"),
        ("Palisade", "suv"), ("Kona", "suv"), ("Venue", "suv"), ("Accent", "hatchback"),
        ("Veloster", "coupe"), ("Ioniq", "sedan"), ("Nexo", "suv"), ("Genesis G70", "sedan"),
        ("Staria", "van"), ("i30", "hatchback"), ("i20", "hatchback")
    ],
    "Kia": [
        ("Sportage", "suv"), ("Sorento", "suv"), ("Rio", "hatchback"), ("Telluride", "suv"),
        ("EV6", "hatchback")
    ],
    "Subaru": [
        ("Outback", "suv"), ("Forester", "suv"), ("Impreza", "hatchback"), ("WRX", "sedan"),
        ("Ascent", "suv")
    ],
    "Mazda": [
        ("CX-5", "suv"), ("Mazda3", "hatchback"), ("MX-5 Miata", "coupe"), ("CX-9", "suv"),
        ("Mazda6", "sedan")
    ],
    "Volvo": [
        ("XC90", "suv"), ("S60", "sedan"), ("V60", "van"), ("XC40", "suv"), ("C40", "hatchback")
    ],
    "Jeep": [
        ("Wrangler", "suv"), ("Grand Cherokee", "suv"), ("Cherokee", "suv"),
        ("Renegade", "suv"), ("Gladiator", "pickup")
    ],
    "Tesla": [
        ("Model 3", "sedan"), ("Model S", "sedan"), ("Model X", "suv"), ("Model Y", "suv"),
        ("Cybertruck", "pickup")
    ],
    "Lexus": [
        ("RX", "suv"), ("ES", "sedan"), ("LS", "sedan"), ("NX", "suv"), ("LC", "coupe")
    ],
    "Porsche": [
        ("911", "coupe"), ("Cayenne", "suv"), ("Macan", "suv"), ("Taycan", "sedan"),
        ("Panamera", "sedan")
    ],
    "Land Rover": [
        ("Range Rover", "suv"), ("Defender", "suv"), ("Discovery", "suv"),
        ("Range Rover Sport", "suv"), ("Evoque", "suv")
    ],
    "Fiat": [
        ("500", "hatchback"), ("Panda", "hatchback"), ("Tipo", "hatchback"),
        ("500X", "suv"), ("Ducato", "van")
    ],
    "Renault": [
        ("Clio", "hatchback"), ("Megane", "hatchback"), ("Captur", "suv"),
        ("Kadjar", "suv"), ("Zoe", "hatchback")
    ],
    "Peugeot": [
        ("208", "hatchback"), ("3008", "suv"), ("508", "sedan"), ("2008", "suv"),
        ("Rifter", "van")
    ],
    "Citroën": [
        ("C3", "hatchback"), ("C4", "hatchback"), ("C5 Aircross", "suv"),
        ("Berlingo", "van"), ("Ami", "hatchback")
    ],
    "Mitsubishi": [
        ("Outlander", "suv"), ("L200", "pickup"), ("Eclipse Cross", "suv"),
        ("ASX", "suv"), ("Pajero", "suv")
    ],
    "Suzuki": [
        ("Swift", "hatchback"), ("Vitara", "suv"), ("Jimny", "suv"), ("Baleno", "hatchback"),
        ("S-Cross", "suv")
    ],
    "Dodge": [
        ("Charger", "sedan"), ("Challenger", "coupe"), ("Durango", "suv"), ("Journey", "suv"),
        ("Grand Caravan", "van")
    ],
    "Chrysler": [
        ("300", "sedan"), ("Pacifica", "van"), ("Voyager", "van"), ("Aspen", "suv"),
        ("PT Cruiser", "hatchback")
    ],
    "Jaguar": [
        ("F-Pace", "suv"), ("XE", "sedan"), ("I-Pace", "suv"), ("XF", "sedan"), ("E-Pace", "suv")
    ],
    "Infiniti": [
        ("Q50", "sedan"), ("QX60", "suv"), ("QX80", "suv"), ("Q60", "coupe"), ("QX50", "suv")
    ],
    "Buick": [
        ("Encore", "suv"), ("Enclave", "suv"), ("Regal", "sedan"), ("LaCrosse", "sedan"),
        ("Cascada", "convertible")
    ],
    "Cadillac": [
        ("Escalade", "suv"), ("CT5", "sedan"), ("XT4", "suv"), ("XT6", "suv"), ("Lyriq", "suv")
    ],
    "GMC": [
        ("Sierra", "pickup"), ("Yukon", "suv"), ("Acadia", "suv"), ("Terrain", "suv"), ("Canyon", "pickup")
    ],
    "Ram": [
        ("1500", "pickup"), ("2500", "pickup"), ("Promaster", "van"), ("Rebel", "pickup"), ("TRX", "pickup")
    ],
    "Lincoln": [
        ("Navigator", "suv"), ("Aviator", "suv"), ("Corsair", "suv"), ("Nautilus", "suv"), ("Continental", "sedan")
    ],
    "Acura": [
        ("MDX", "suv"), ("RDX", "suv"), ("TLX", "sedan"), ("NSX", "coupe"), ("Integra", "coupe")
    ],
    "Mini": [
        ("Cooper", "hatchback"), ("Countryman", "suv"), ("Clubman", "van"), ("Convertible", "coupe"), ("Electric", "hatchback")
    ],
    "Alfa Romeo": [
        ("Giulia", "sedan"), ("Stelvio", "suv"), ("Tonale", "suv"), ("4C", "coupe"), ("Spider", "coupe")
    ],
    "Maserati": [
        ("Ghibli", "sedan"), ("Levante", "suv"), ("Quattroporte", "sedan"), ("MC20", "coupe"), ("GranTurismo", "coupe")
    ],
    "Bentley": [
        ("Continental GT", "coupe"), ("Bentayga", "suv"), ("Flying Spur", "sedan"), ("Mulsanne", "sedan"), ("Azure", "convertible")
    ],
    "Rolls-Royce": [
        ("Phantom", "sedan"), ("Ghost", "sedan"), ("Cullinan", "suv"), ("Wraith", "coupe"), ("Dawn", "convertible")
    ],
    "Lamborghini": [
        ("Huracán", "coupe"), ("Urus", "suv"), ("Aventador", "coupe"), ("Gallardo", "coupe"), ("Countach", "coupe")
    ],
    "Ferrari": [
        ("488 GTB", "coupe"), ("Portofino", "convertible"), ("SF90 Stradale", "coupe"), ("F8 Tributo", "coupe"), ("Roma", "coupe")
    ],
    "Aston Martin": [
        ("DB11", "coupe"), ("Vantage", "coupe"), ("DBS", "coupe"), ("DBX", "suv"), ("Valhalla", "coupe")
    ],
    "McLaren": [
        ("720S", "coupe"), ("Artura", "coupe"), ("GT", "coupe"), ("570S", "coupe"), ("P1", "coupe")
    ],
    "Bugatti": [
        ("Chiron", "coupe"), ("Veyron", "coupe"), ("Divo", "coupe"), ("Bolide", "coupe"), ("Centodieci", "coupe")
    ],
    "Lotus": [
        ("Emira", "coupe"), ("Evora", "coupe"), ("Elise", "coupe"), ("Exige", "coupe"), ("Eletre", "suv")
    ],
    "Genesis": [
        ("GV70", "suv"), ("G80", "sedan"), ("GV80", "suv"), ("G90", "sedan"), ("GV60", "suv")
    ],
    "BYD": [
        ("Han", "sedan"), ("Tang", "suv"), ("Atto 3", "suv"), ("Seal", "sedan"), ("Dolphin", "hatchback")
    ],
    "Geely": [
        ("Coolray", "suv"), ("Emgrand", "sedan"), ("Tugella", "suv"), ("Monjaro", "suv"), ("Geometry C", "hatchback")
    ],
    "Great Wall Motors": [
        ("Haval H6", "suv"), ("Poer", "pickup"), ("Tank 300", "suv"), ("Ora Good Cat", "hatchback"), ("Wey Coffee 01", "suv")
    ]
}

# Función para generar año, precio, color y kilometraje
def valores_aleatorios():
    anio = random.randint(2015, 2025)
    precio = Decimal(random.randint(10000, 100000))
    kilometraje = random.randint(0, 150000)
    color = random.choice(colores)
    return anio, precio, kilometraje, color

# Insertar en la base de datos
for marca, modelos in marcas_modelos.items():
    for modelo, tipo in modelos:
        anio, precio, kilometraje, color = valores_aleatorios()
        Vehiculo.objects.create(
            marca=marca,
            modelo=modelo,
            tipo=tipo,
            anio=anio,
            precio=precio,
            color=color,
            kilometraje=kilometraje,
            disponible=True
        )

print("Todos los vehículos cargados exitosamente.")
