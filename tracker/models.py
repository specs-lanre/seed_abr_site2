# tracker/models.py
from django.db import models
import uuid

class Shipment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Transit', 'In Transit'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    tracking_number = models.CharField(max_length=20, unique=True, blank=True)
    recipient_name = models.CharField(max_length=100, default="Processing")
    country_of_origin = models.CharField(max_length=255, default="Processing")
    destination = models.CharField(max_length=255, default="Processing")
    delivery_date = models.CharField(max_length=255, default="Processing")
    status = models.CharField(max_length=255, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.tracking_number:
            self.tracking_number = self.generate_tracking_number()
        super().save(*args, **kwargs)

    def generate_tracking_number(self):
        # Generate a 12-character uppercase unique ID
        return str(uuid.uuid4()).replace('-', '').upper()[:12]

    def __str__(self):
        return f"{self.tracking_number} - {self.recipient_name}"
