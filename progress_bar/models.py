from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User

class Transfer(models.Model):
    PENDING = 'pending'
    COMPLETED = 'completed'
    FAILED = 'failed'
    CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (PENDING, 'Pending'),
        (COMPLETED, 'Completed'),
        (FAILED, 'Failed'),
        (CANCELLED, 'Cancelled'),
    ]
    
    sender = models.ForeignKey(User, related_name='sent_transfers', on_delete=models.CASCADE)
    firstname = models.CharField(" First name", max_length=255)
    lastname  = models.CharField("Last name", max_length=255)
    bankname = models.CharField("Bank name", max_length=255)
    iban = models.CharField(" Iban number", max_length=30)
    swift = models.CharField(" Swift/Bic number", max_length=30)
    amount = models.CharField("Amount", max_length=14)
    account_number = models.CharField(default="Account number", max_length=14)
    address = models.CharField(" Bank address", max_length=30)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=PENDING)
    progress = models.IntegerField(default=0)  # Track progress from 0 to 100%
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)  # Time when transfer completes
    cancelled_at = models.DateTimeField(null=True, blank=True)  # Time when transfer is cancelled

    def __str__(self):
        return f'Transfer from {self.sender} to {self.firstname} {self.lastname} of ${self.amount}'

