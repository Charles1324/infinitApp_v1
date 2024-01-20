from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

def custom_login(request):
    error_message = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('admin-dashboard')
        else:
            # Denied
            error_message = "Invalid username or password."

    return render(request, 'registration/login.html', {'error_message': error_message})

@login_required
def dashboard(request):
    return render(request, "admin/dashboard.html")
