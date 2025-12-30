import uuid
from django.db import models
from django.contrib.auth.models import User

class Shipment(models.Model):
    STATUS_CHOICES = [
        ("Processing", "Processing"),
        ("Shipped", "Shipped"),
        ("In Transit", "In Transit"),
        ("Going Through Custom Check", "Going Through Custom Check"),
        ("Delivered", "Delivered"),
        ("Cancelled", "Cancelled"),
    ]

    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    tracking_number = models.CharField(max_length=12, unique=True, default=uuid.uuid4().hex[:12])
    tracking_id = models.CharField(max_length=8, unique=True, editable=False)
    name = models.CharField(max_length=255, default="Processing")
    country_of_origin = models.CharField(max_length=255, default="Processing")
    destination = models.CharField(max_length=255, default="Processing")
    status = models.CharField(max_length=255, default="Processing")
    estimated_delivery = models.CharField(max_length=255, default="Processing")

    
    def save(self, *args, **kwargs):
        if not self.tracking_id:
            while True:
                unique_id = uuid.uuid4().hex[:8]
                if not Shipment.objects.filter(tracking_id=unique_id).exists():
                    self.tracking_id = unique_id
                    break
        super().save(*args, **kwargs)
