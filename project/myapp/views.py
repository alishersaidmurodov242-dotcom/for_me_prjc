from django.shortcuts import render, redirect
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

def home(request):
    if request.user.is_authenticated:
        return render(request, 'dashboard.html')
    return render(request, 'landing.html')

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        
        if password != password2:
            context = {'error': 'Parollar mos emas'}
            return render(request, 'register.html', context)
        
        if User.objects.filter(username=username).exists():
            context = {'error': 'Bu foydalanuvchi nomi allaqachon bor'}
            return render(request, 'register.html', context)
        
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('dashboard')
    
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            context = {'error': 'Foydalanuvchi nomi yoki parol xato'}
            return render(request, 'login.html', context)
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')