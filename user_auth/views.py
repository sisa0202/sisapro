from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.models import User


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not password:
            return render(request, 'user_auth/login.html', {'error': 'Por favor ingresa usuario y contraseña.'})

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('tools:select_tools')  # Redirige al menú de herramientas
        else:
            return render(request, 'user_auth/login.html', {'error': 'Credenciales inválidas'})

    return render(request, 'user_auth/login.html')


def logout_view(request):
    logout(request)
    return redirect('user_auth:login')


def register_view(request):
    if request.method == 'POST':
        print("🔍 Se envió un formulario POST al registro")  # ← esto

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password1', '').strip()
        confirm = request.POST.get('password2', '').strip()

        if not username or not password or not confirm:
            return render(request, 'user_auth/register.html', {'error': 'Todos los campos son obligatorios'})

        if password != confirm:
            return render(request, 'user_auth/register.html', {'error': 'Las contraseñas no coinciden'})

        if User.objects.filter(username=username).exists():
            return render(request, 'user_auth/register.html', {'error': 'El nombre de usuario ya existe'})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('tools:select_tools')

    return render(request, 'user_auth/register.html')
