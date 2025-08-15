# tools/views.py
from decimal import Decimal, InvalidOperation
from datetime import datetime

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Vehiculo, Venta


# =========
# DASHBOARD
# =========
@login_required
def select_tools(request):
    tools = [
        {'id': 'currency', 'name': 'Convertidor de Moneda', 'url': 'tools:currency', 'icon': 'fa-money-bill-wave'},
        {'id': 'grades',   'name': 'Calculadora de Notas',   'url': 'tools:grades',   'icon': 'fa-calculator'},
        {'id': 'calendar', 'name': 'Calendario',             'url': 'tools:calendar', 'icon': 'fa-calendar-alt'},
        {'id': 'vehicles', 'name': 'Gestión de Vehículos',   'url': 'tools:vehicles', 'icon': 'fa-car'},
    ]
    return render(request, 'tools/select_tools.html', {'tools': tools})


# ==================
# CONVERTIDOR MONEDA
# ==================
@login_required
def currency_view(request):
    context = {
        'currencies': ['USD', 'EUR', 'MXN', 'DOP', 'COP'],
        'result': None,
        'error': None,
    }

    if request.method == 'POST':
        try:
            amount = Decimal(str(request.POST.get('amount', '0')))
            from_curr = request.POST.get('from_curr')
            to_curr = request.POST.get('to_curr')

            if amount < 0:
                raise InvalidOperation('El monto no puede ser negativo.')

            import requests
            api_key = getattr(settings, 'EXCHANGE_API_KEY', None)
            if not api_key:
                context['error'] = 'No hay API key configurada para el conversor.'
                return render(request, 'tools/currency.html', context)

            url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_curr}/{to_curr}/{amount}"
            resp = requests.get(url, timeout=12)
            data = resp.json()

            if data.get('result') == 'success':
                context['result'] = {
                    'amount': float(amount),
                    'from_curr': from_curr,
                    'to_curr': to_curr,
                    'converted': data['conversion_result'],
                    'rate': data['conversion_rate'],
                }
            else:
                context['error'] = 'Error en la conversión. Verifica los datos.'
        except (InvalidOperation, ValueError):
            context['error'] = 'Ingresa un monto válido.'
        except Exception as e:
            context['error'] = f'Error al procesar: {e}'

    return render(request, 'tools/currency.html', context)


# ==================
# CALCULADORA NOTAS
# ==================
@login_required
def grades_view(request):
    context = {
        'result': None,
        'ranges': [
            (90, 100, 'Excelente', 'success'),
            (80, 89,  'Muy Bueno', 'info'),
            (70, 79,  'Aprobado',  'primary'),
            (0, 69,   'Reprobado', 'danger'),
        ],
    }

    if request.method == 'POST':
        try:
            score = float(request.POST.get('score', 0))
            category, color = None, None
            for min_s, max_s, cat, col in context['ranges']:
                if min_s <= score <= max_s:
                    category, color = cat, col
                    break
            context['result'] = {'score': score, 'category': category, 'color': color}
        except ValueError:
            context['result'] = {'error': 'Ingresa un número válido'}

    return render(request, 'tools/grades.html', context)


# =========
# CALENDARIO
# =========
@login_required
def calendar_view(request):
    current_year = datetime.now().year
    start_year = 2025
    end_year = 2055
    return render(request, 'tools/calendar.html', {
        'current_year': current_year,
        'start_year': start_year,
        'end_year': end_year,
    })


# =========================
# GESTIÓN DE VEHÍCULOS (CRUD)
# =========================
@login_required
def vehicles_view(request):
    vehiculos = Vehiculo.objects.all().order_by('-fecha_registro')
    return render(request, 'tools/vehicles.html', {'vehiculos': vehiculos})


@login_required
def add_vehicle_view(request):
    """
    Formulario para agregar vehículo con selects dependientes:
    - Marca -> carga modelos y limita tipos.
    - Opción 'Otro' en marca/modelo habilita inputs de texto.
    - Colores predefinidos (20).
    """

    # Diccionario de ejemplo (puedes ampliarlo cuando quieras)
    marcas_modelos = {
         "Toyota": {"modelos":["Corolla","Camry","RAV4","Highlander","Prius","Tacoma","Tundra","Sienna","4Runner","Land Cruiser","Yaris","C-HR","Avalon","Sequoia","GR Supra"], "tipos":["sedan","suv","pickup","minivan","hibrido","deportivo"]},
    "Honda": {"modelos":["Civic","Accord","CR-V","Pilot","HR-V","Odyssey","Fit","Ridgeline","Passport","Insight","S2000","Element","Clarity","Legend","NSX"], "tipos":["sedan","suv","hatchback","minivan","hibrido","deportivo"]},
    "Ford": {"modelos":["F-150","Mustang","Explorer","Escape","Focus","Fusion","Ranger","Edge","Bronco","Expedition","Transit","EcoSport","Taurus","Fiesta","Maverick"], "tipos":["pickup","sedan","suv","hatchback","deportivo","furgoneta"]},
    "Chevrolet": {"modelos":["Silverado","Camaro","Equinox","Tahoe","Suburban","Malibu","Traverse","Spark","Trax","Bolt EV","Corvette","Impala","Blazer","Colorado","Cruze"], "tipos":["pickup","sedan","suv","hatchback","electrico","deportivo"]},
    "BMW": {"modelos":["Serie 3","Serie 5","Serie 7","X3","X5","X7","i8","Z4","M3","M5","i3","X1","X6","2 Series","8 Series"], "tipos":["sedan","suv","electrico","hibrido","roadster","deportivo"]},
    "Mercedes-Benz": {"modelos":["Clase C","Clase E","Clase S","GLA","GLC","GLE","GLS","A-Class","CLA","AMG GT","EQC","Sprinter","SL","GLB","Maybach"], "tipos":["sedan","suv","electrico","furgoneta","roadster","deportivo"]},
    "Audi": {"modelos":["A3","A4","A6","A8","Q3","Q5","Q7","Q8","e-tron","TT","R8","S4","RS6","A5","SQ7"], "tipos":["sedan","suv","electrico","coupé","deportivo","familiar"]},
    "Nissan": {"modelos":["Sentra","Altima","Maxima","Rogue","Pathfinder","Armada","Kicks","Murano","Frontier","Titan","370Z","GT-R","Leaf","Versa","NV200"], "tipos":["sedan","suv","pickup","electrico","furgoneta","deportivo"]},
    "Hyundai": {"modelos":["Elantra","Sonata","Tucson","Santa Fe","Palisade","Kona","Venue","Accent","Veloster","Ioniq","Nexo","Genesis G70","Staria","i30","i20"], "tipos":["sedan","suv","hatchback","electrico","hibrido","minivan"]},
    "Kia": {"modelos":["Sportage","Sorento","Rio","Telluride","EV6","Stinger","Carnival","Soul","Seltos","Niro","Ceed","Picanto","Forte","Optima","Mohave"], "tipos":["suv","subcompacto","electrico","sedan","minivan"]},
    "Subaru": {"modelos":["Outback","Forester","Impreza","WRX","Ascent","Crosstrek","Legacy","BRZ","Levorg","XV","Justy","Trezia","Exiga","SVX","Alcyone"], "tipos":["suv","sedan","compacto","deportivo"]},
    "Mazda": {"modelos":["CX-5","Mazda3","MX-5 Miata","CX-9","Mazda6","CX-30","CX-50","CX-90","Mazda2","Mazda5","RX-7","RX-8","BT-50","Premacy","Familia"], "tipos":["suv","compacto","roadster","sedan"]},
    "Volvo": {"modelos":["XC90","S60","V60","XC40","C40","XC60","S90","V90","V40","XC Classic","S80","V70","240","740","850"], "tipos":["suv","sedan","familiar","electrico"]},
    "Jeep": {"modelos":["Wrangler","Grand Cherokee","Cherokee","Renegade","Gladiator","Compass","Patriot","Commander","Wagoneer","Cherokee XJ","CJ7","Liberty","Grand Wagoneer","sterling","Cherokee Sport"], "tipos":["suv","pickup"]},
    "Tesla": {"modelos":["Model 3","Model S","Model X","Model Y","Cybertruck","Roadster","Semi","Plaid","Performance","Long Range","Standard","Dual Motor","Tri Motor","Raven","Signature"], "tipos":["sedan","suv","pickup","electrico"]},
    "Lexus": {"modelos":["RX","ES","LS","NX","LC","GX","UX","IS","RC","LM","HS","CT","LX","SC","LF-Z"], "tipos":["sedan","suv","coupé"]},
    "Porsche": {"modelos":["911","Cayenne","Macan","Taycan","Panamera","718 Boxster","718 Cayman","Carrera GT","918 Spyder","Cayman S","Macan S","Panamera GTS","Turbo","GT3","Targa"], "tipos":["sedan","suv","deportivo","electrico"]},
    "Land Rover": {"modelos":["Range Rover","Defender","Discovery","Range Rover Sport","Evoque","Velar","Freelander","LR3","LR4","Series II","Series III","Defender 90","Defender 110","Discovery Sport","Range Rover Evoque"], "tipos":["suv","todoterreno"]},
    "Fiat": {"modelos":["500","Panda","Tipo","500X","Ducato","Bravo","Punto","Stilo","Fiorino","Qubo","Doblo","Palio","Linea","Croma","Multipla"], "tipos":["subcompacto","compacto","furgoneta"]},
    "Renault": {"modelos":["Clio","Megane","Captur","Kadjar","Zoe","Talisman","Kangoo","Espace","Fluence","Scenic","Duster","Lodgy","Logan","Twizy","Master"], "tipos":["hatchback","compacto","electrico"]},
    "Peugeot": {"modelos":["208","3008","508","2008","Rifter","308","5008","407","207","406","205","104","306","604","605"], "tipos":["hatchback","sedan","suv","monovolumen"]},
    "Citroën": {"modelos":["C3","C4","C5 Aircross","Berlingo","Ami","C1","C2","DS3","DS4","DS5","Jumpy","Spacetourer","Xsara","Saxo","XM"], "tipos":["hatchback","compacto","suv","furgoneta","electrico"]},
    "Mitsubishi": {"modelos":["Outlander","L200","Eclipse Cross","ASX","Pajero","Mirage","Montero","Space Star","Lancer","Galant","Colt","i-MiEV","3000GT","Pajero Sport","Delica"], "tipos":["suv","pickup"]},
    "Suzuki": {"modelos":["Swift","Vitara","Jimny","Baleno","S-Cross","Celerio","Alto","SX4","Kizashi","Ignis","Wagon R","Grand Vitara","XL7","Splash","Equator"], "tipos":["hatchback","suv"]},
    "Dodge": {"modelos":["Charger","Challenger","Durango","Journey","Grand Caravan","Viper","Ram Van","Neon","Caliber","Magnum","Dakota","Nitro","Avenger","Stealth","Intrepid"], "tipos":["sedan","suv","minivan"]},
    "Chrysler": {"modelos":["300","Pacifica","Voyager","Aspen","PT Cruiser","Town & Country","Sebring","Crossfire","Saratoga","LeBaron","Imperial","Grand Voyager","Neon","Concorde","Cirrus"], "tipos":["sedan","minivan","compacto"]},
    "Jaguar": {"modelos":["F-Pace","XE","I-Pace","XF","E-Pace","XJ","XK","S-Type","Mark X","F-Type","X-Type","C-X75","F-Type SVR","XJ220","XJR"], "tipos":["sedan","suv","electrico"]},
    "Infiniti": {"modelos":["Q50","QX60","QX80","Q60","QX50","EX35","G35","M35","Q70","FX35","FX45","QX70","QX30","QX55","QX56"], "tipos":["sedan","suv","coupé"]},
    "Buick": {"modelos":["Encore","Enclave","Regal","LaCrosse","Cascada","Park Avenue","Riviera","Lucerne","Electra","Skylark","Century","Rainier","Skyhawk","Verano","Excelle"], "tipos":["sedan","suv","convertible"]},
    "Cadillac": {"modelos":["Escalade","CT5","XT4","XT6","Lyriq","CTS","ATS","STS","DTS","SRX","CT6","XLR","Eldorado","Allante","Seville"], "tipos":["sedan","suv","electrico"]},
    "GMC": {"modelos":["Sierra","Yukon","Acadia","Terrain","Canyon","Envoy","Savana","Jimmy","Safari","Sierra Denali","Terrain Denali","Acadia Denali","Yukon XL","Sierra HD","Sierra 1500"], "tipos":["pickup","suv"]},
    "Ram": {"modelos":["1500","2500","Promaster","Rebel","TRX","3500","Chassis Cab","ProMaster City","1500 Classic","ProMaster 3500","1500 TRX","2500 TRX","3500 Laramie","ProMaster Van","1500 Big Horn"], "tipos":["pickup","furgoneta"]},
    "Lincoln": {"modelos":["Navigator","Aviator","Corsair","Nautilus","Continental","MKZ","MKT","MKC","MKX","Zephyr","Town Car","LS","Navigator L","Aviator Grand","Continental Black Label"], "tipos":["suv","sedan"]},
    "Acura": {"modelos":["MDX","RDX","TLX","NSX","Integra","ILX","RLX","CL","TSX","ZDX","Legend","SLX","EL","RL","RSX"], "tipos":["suv","sedan","deportivo"]},
    "Mini": {"modelos":["Cooper","Countryman","Clubman","Convertible","Electric","John Cooper Works","Paceman","Coupe","Roadster","Clubvan","One","Cooper S","Cooper SE","Cooper D","Cooper SD"], "tipos":["hatchback","suv","familiar","electrico"]},
    "Alfa Romeo": {"modelos":["Giulia","Stelvio","Tonale","4C","Spider","MiTo","Giulietta","159","Brera","GTV","Montreal","SZ","75","33","Spider Veloce"], "tipos":["sedan","suv","deportivo","roadster"]},
    "Maserati": {"modelos":["Ghibli","Levante","Quattroporte","MC20","GranTurismo","GranCabrio","Biturbo","3200GT","Shamal","Coupe","Spyder","Folio","F430","F250","Merak"], "tipos":["sedan","suv","deportivo"]},
    "Bentley": {"modelos":["Continental GT","Bentayga","Flying Spur","Mulsanne","Azure","Brooklands","Arnage","Turbo R","Turbo S","Turbo RT","Continental Flying Spur","Flying Spur W12","Bentayga Speed","Continental Supersports","EXP 10"], "tipos":["sedan","suv","deportivo","lujo"]},
    "Rolls-Royce": {"modelos":["Ghost","Phantom","Cullinan","Wraith","Dawn","Silver Shadow","Silver Spirit","Silver Spur","Corniche","Camargue","Sweptail","Boat Tail","Black Badge Ghost","Black Badge Cullinan","Phantom Drophead"], "tipos":["sedan","suv","lujo"]},
    "Ferrari": {"modelos":["488","F8","Roma","Portofino","SF90","812 Superfast","GTC4Lusso","F430","F40","F50","599 GTB","California","Enzo","LaFerrari","Monza SP1"], "tipos":["deportivo","roadster","coupé"]},
    "Lamborghini": {"modelos":["Huracan","Aventador","Urus","Sian","Gallardo","Veneno","Centenario","Reventon","Murcielago","Diablo","Espada","Countach","Jalpa","Miura","Estoque"], "tipos":["deportivo","coupé","suv"]},
    "McLaren": {"modelos":["720S","GT","Artura","Senna","P1","570S","650S","675LT","600LT","MP4-12C","Elva","Speedtail","F1","12C","P13"], "tipos":["deportivo","roadster"]},
    "Otro": {"modelos": [], "tipos": [choice[0] for choice in Vehiculo.TIPO_VEHICULO]}
    }

    colores = [
        "Negro", "Blanco", "Gris", "Plata", "Azul", "Rojo", "Verde", "Amarillo",
        "Naranja", "Marrón", "Beige", "Dorado", "Violeta", "Turquesa",
        "Rosa", "Celeste", "Burdeos", "Arena", "Champán", "Grafito"
    ]

    if request.method == 'POST':
        try:
            marca = request.POST.get('marca', '').strip()
            if marca == 'Otro':
                marca = request.POST.get('marca_otro', '').strip()

            modelo = request.POST.get('modelo', '').strip()
            if modelo == 'Otro':
                modelo = request.POST.get('modelo_otro', '').strip()

            if not marca:
                raise ValueError('La marca es obligatoria.')
            if not modelo:
                raise ValueError('El modelo es obligatorio.')

            tipo = request.POST.get('tipo')
            tipos_disponibles = marcas_modelos.get(request.POST.get('marca', 'Otro'), {}).get('tipos') \
                                or [choice[0] for choice in Vehiculo.TIPO_VEHICULO]
            if tipo not in tipos_disponibles:
                raise ValueError('El tipo de vehículo no es válido para la marca seleccionada.')

            anio = int(request.POST.get('anio', '0'))
            if anio < 1990 or anio > 2035:
                raise ValueError('El año debe estar entre 1990 y 2035.')

            try:
                precio = Decimal(str(request.POST.get('precio', '0')))
                if precio < 0:
                    raise InvalidOperation
            except (InvalidOperation, ValueError):
                raise ValueError('El precio no es válido.')

            color = request.POST.get('color', '').strip()
            if not color:
                raise ValueError('El color es obligatorio.')

            kilometraje = int(request.POST.get('kilometraje', '0'))
            if kilometraje < 0:
                raise ValueError('El kilometraje no puede ser negativo.')

            vehiculo = Vehiculo.objects.create(
                marca=marca, modelo=modelo, tipo=tipo,
                anio=anio, precio=precio, color=color,
                kilometraje=kilometraje, disponible=True
            )

            messages.success(request, f'Vehículo {vehiculo.marca} {vehiculo.modelo} agregado exitosamente.')
            return redirect('tools:vehicles')

        except Exception as e:
            messages.error(request, f'Error al agregar vehículo: {e}')

    return render(request, 'tools/add_vehicle.html', {
        'marcas_modelos': marcas_modelos,
        'colores': colores,
    })


@login_required
def sell_vehicle_view(request, vehicle_id):
    vehiculo = get_object_or_404(Vehiculo, id=vehicle_id)

    if request.method == 'POST':
        try:
            try:
                precio_venta = Decimal(str(request.POST.get('precio_venta', '0')))
                if precio_venta < 0:
                    raise InvalidOperation
            except (InvalidOperation, ValueError):
                raise ValueError('El precio de venta no es válido.')

            venta = Venta.objects.create(
                vehiculo=vehiculo,
                vendedor=request.user,
                nombre_cliente=request.POST.get('nombre_cliente', '').strip(),
                email_cliente=request.POST.get('email_cliente', '').strip(),
                telefono_cliente=request.POST.get('telefono_cliente', '').strip(),
                precio_venta=precio_venta,
                notas=request.POST.get('notas', '').strip() or ''
            )

            vehiculo.disponible = False
            vehiculo.save(update_fields=['disponible', 'fecha_actualizacion'])

            messages.success(request, f'Vehículo vendido exitosamente a {venta.nombre_cliente}.')
            return redirect('tools:vehicles')

        except Exception as e:
            messages.error(request, f'Error al procesar venta: {e}')

    return render(request, 'tools/sell_vehicle.html', {'vehiculo': vehiculo})


@login_required
def vehicle_detail_view(request, vehicle_id):
    """
    Mostrar información del vehículo y datos del comprador si fue vendido
    """
    vehiculo = get_object_or_404(Vehiculo, id=vehicle_id)
    venta = vehiculo.ventas.last()


    return render(request, 'tools/vehicle_detail.html', {
        'vehiculo': vehiculo,
        'venta': venta,
    })
