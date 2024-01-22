from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def custom_login(request):
    error_message = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin-sitemanagement')
        elif user is not None and user.is_staff is not True:
            # Denied
            error_message = "Accès non-autorisé"
        else:
            # Denied
            error_message = "Nom d'utilisateur ou mot de passe invalide"

    return render(request, 'registration/login.html', {'error_message': error_message})

def custom_logout(request):
    logout(request)
    return redirect('admin-login') 

@login_required
def dashboard(request):
    return render(request, "admin/dashboard.html")

@login_required
def sitemanagement(request):
    return render(request, "admin/sitemanagement.html")
