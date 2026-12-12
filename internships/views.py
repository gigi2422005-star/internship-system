
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied

from rest_framework import generics

from .forms import InternshipRequestForm
from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


# Lab 05 - Student Views

@login_required
def create_request(request):
    if request.method == 'POST':
        form = InternshipRequestForm(request.POST)
        if form.is_valid():
            internship_request = form.save(commit=False)
            internship_request.student = request.user
            internship_request.save()
            return redirect('my_requests')
    else:
        form = InternshipRequestForm()

    return render(request, 'internships/create_request.html', {
        'form': form
    })


@login_required
def my_requests(request):
    requests = InternshipRequest.objects.filter(student=request.user)
    return render(request, 'internships/my_requests.html', {
        'requests': requests
    })


# Lab 05 - Lecturer Views

@login_required
def lecturer_review(request):
    if not (
        request.user.is_superuser
        or request.user.groups.filter(name='Lecturer').exists()
    ):
        raise PermissionDenied

    requests = InternshipRequest.objects.all().order_by('-id')

    return render(request, 'internships/lecturer_review.html', {
        'requests': requests
    })


@login_required
def update_request_status(request, request_id):
    if not (
        request.user.is_superuser
        or request.user.groups.filter(name='Lecturer').exists()
    ):
        raise PermissionDenied

    if request.method == 'POST':
        internship_request = get_object_or_404(
            InternshipRequest, id=request_id
        )
        new_status = request.POST.get('status')

        if new_status in ['APPROVED', 'REJECTED']:
            internship_request.status = new_status
            internship_request.save()

    return redirect('lecturer_review')


# Lab 05 - Admin Views

@login_required
def admin_controls(request):
    if not (
        request.user.is_superuser
        or request.user.groups.filter(name='Admin').exists()
    ):
        raise PermissionDenied

    User = get_user_model()

    users = User.objects.all().order_by('username')
    all_requests = InternshipRequest.objects.all().order_by('-id')

    context = {
        'users': users,
        'all_requests': all_requests,
        'total_users': users.count(),
        'total_requests': all_requests.count(),
    }

    return render(
        request,
        'internships/admin_controls.html',
        context
    )


# Lab 06 - Django REST Framework Generic Views

class InternshipRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = InternshipRequestSerializer

    def get_queryset(self):
        queryset = InternshipRequest.objects.all()

        status_filter = self.request.query_params.get('status')

        if status_filter:
            queryset = queryset.filter(status=status_filter.upper())

        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
