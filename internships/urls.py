
from django.urls import path
from . import views

urlpatterns = [
    # Lab 05 - Internship Pages
    path('create/', views.create_request, name='create_request'),
    path('my-requests/', views.my_requests, name='my_requests'),
    path('lecturer-review/', views.lecturer_review, name='lecturer_review'),
    path(
        'update-status/<int:request_id>/',
        views.update_request_status,
        name='update_request_status'
    ),
    path('admin-controls/', views.admin_controls, name='admin_controls'),

    # Lab 06 - REST API
    path(
        'api/v1/internships/',
        views.InternshipRequestListCreateView.as_view(),
        name='internship-list-create'
    ),
    path(
        'api/v1/internships/<int:pk>/',
        views.InternshipRequestDetailView.as_view(),
        name='internship-detail'
    ),
]