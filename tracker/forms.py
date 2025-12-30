# tracker/forms.py
from django import forms
from .models import Shipment

class ShipmentForm(forms.ModelForm):
    """Form for creating a new shipment (admin use only)."""
    class Meta:
        model = Shipment
        fields = ['recipient_name', 'country_of_origin', 'destination', 'delivery_date', 'status']
        widgets = {
            'recipient_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Recipient Name'}),
            'country_of_origin': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Country of Origin'}),
            'destination': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Destination'}),
            'delivery_date': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Delivery date'}),
            'status': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Status'}),
        }


class TrackForm(forms.Form):
    """Form used by public users to track their shipment."""
    tracking_number = forms.CharField(
        max_length=20,
        label="Tracking Number",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your tracking number'
        })
    )


class ShipmentUpdateForm(forms.ModelForm):
    """Form for admin to update the status of a shipment."""
    class Meta:
        model = Shipment
        fields = ['delivery_date','status']
        widgets = {
            'delivery_date': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Delivery date'}),
            'status': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Status'}),
            
        }
