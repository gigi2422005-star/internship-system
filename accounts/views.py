
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied

from .forms import RegistrationForm


# Login View
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


# Logout View
def logout_view(request):
    logout(request)
    return redirect('login')


# Dynamic Dashboard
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


# Lecturer Dashboard
@login_required
def lecturer_dashboard_view(request):
    if (
        request.user.is_superuser
        or request.user.groups.filter(name='Lecturer').exists()
    ):
        return render(request, 'accounts/lecturer_dashboard.html')

    raise PermissionDenied


# Challenge A: Profile Page
@login_required
def profile_view(request):
    user = request.user

    if user.is_superuser or user.groups.filter(name='Admin').exists():
        role = 'Admin'
    elif user.groups.filter(name='Lecturer').exists():
        role = 'Lecturer'
    elif user.groups.filter(name='Student').exists():
        role = 'Student'
    else:
        role = 'No role assigned'

    context = {
        'user': user,
        'role': role,
    }

    return render(request, 'accounts/profile.html', context)


# Challenge B: Registration Page
def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            student_group, created = Group.objects.get_or_create(
                name='Student'
            )
            user.groups.add(student_group)

            return redirect('login')
    else:
        form = RegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )
