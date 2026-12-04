 
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
 
 
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
 
    return render(request, 'accounts/login.html', {'form': form})
 
 
def logout_view(request):
    logout(request)
    return redirect('login')
 
 
@login_required
def dashboard_view(request):
    user = request.user
 
    if user.is_superuser or user.groups.filter(name='Admin').exists():
        role = 'Admin'
 
    elif user.groups.filter(name='Lecturer').exists():
        role = 'Lecturer'
 
    else:
        role = 'Student'
 
    return render(request, 'accounts/dashboard.html', {
        'role': role
    })
 
 
@login_required
def lecturer_dashboard_view(request):
    if (
        request.user.is_superuser
        or request.user.groups.filter(name='Lecturer').exists()
    ):
        return render(request, 'accounts/lecturer_dashboard.html')
 
    raise PermissionDenied
 