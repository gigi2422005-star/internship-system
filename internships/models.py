 
from django.conf import settings
from django.db import models
 
 
class InternshipRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
 
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='internship_requests'
    )
    company_name = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )
 
    def __str__(self):
        return f"{self.student.username} - {self.company_name}"
 