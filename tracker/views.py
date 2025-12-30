# tracker/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Shipment
from .forms import TrackForm, ShipmentUpdateForm

# tracker/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Shipment
from .forms import ShipmentForm, TrackForm
from django.contrib import messages

def create_shipment(request):
    if request.method == 'POST':
        form = ShipmentForm(request.POST)
        if form.is_valid():
            shipment = form.save()  # tracking_number auto-generated on save
            messages.success(request, f'Shipment created with tracking number: {shipment.tracking_number}')
            return redirect('tracker:track_shipment')  # or wherever you want
    else:
        form = ShipmentForm()
    return render(request, 'shipment/create_shipment.html', {'form': form})

def track_shipment(request):
    form = TrackForm()
    result = None

    if request.method == "POST":
        form = TrackForm(request.POST)
        if form.is_valid():
            tracking_number = form.cleaned_data['tracking_number'].strip().upper()
            result = Shipment.objects.filter(tracking_number=tracking_number).first()
    
    return render(request, "shipment/track_shipment.html", {
        "form": form,
        "result": result
    })


def update_shipment(request, tracking_number):
    shipment = get_object_or_404(Shipment, tracking_number=tracking_number)
    if request.method == 'POST':
        form = ShipmentUpdateForm(request.POST, instance=shipment)
        if form.is_valid():
            form.save()
            return redirect('tracker:track_shipment')  # Redirect back to tracking page or wherever you want
    else:
        form = ShipmentUpdateForm(instance=shipment)
    return render(request, "shipment/update_shipment.html", {
        'form': form,
        'shipment': shipment
    })