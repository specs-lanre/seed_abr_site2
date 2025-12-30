from django.shortcuts import redirect, render
from decimal import Decimal, InvalidOperation
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponse
from django.urls import reverse
import threading
import time

from .models import Transfer
from .forms import TransferForm


@login_required
def transfer(request):
    if request.method == "POST":
        sender = request.user
        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        bankname = request.POST.get("bankname")
        iban = request.POST.get("iban")
        swift = request.POST.get("swift")
        address = request.POST.get("bankaddress")
        amount_input = request.POST.get("amount", "").strip()
        amount_input=str(float(amount_input))
        print("(************01)",firstname,lastname,bankname)
       

        # Create transfer entry
        transfer = Transfer.objects.create(
            sender=sender,
            firstname=firstname,
            lastname=lastname,
            bankname=bankname,
            iban=iban,
            swift=swift,
            amount=amount_input,
            address=address,
        )

        # Store transfer ID in session
        request.session["transfer_id"] = transfer.id
        #return redirect
        # Start background progress simulation
        print("(************02)",firstname,lastname,bankname)
       
        def simulate_transfer(transfer_id):
            try:
                transfer_obj = Transfer.objects.get(id=transfer_id)
                progress_steps = [10, 20, 30, 40, 50, 60, 70]

                for step in progress_steps:
                    transfer_obj.progress = step
                    transfer_obj.save()

                    if step == 70:
                        break  # Let frontend handle stall message

                    time.sleep(3)

            except Transfer.DoesNotExist:
                pass  # Transfer not found

        threading.Thread(target=simulate_transfer, args=(transfer.id,)).start()

        messages.info(request, "Transfer started... please wait...")
        print("********")
        return redirect('/progress/')

    return render(request, "transfer/transfer_form.html")


@login_required
def get_transfer_progress(request):
    latest_transfer = Transfer.objects.filter(sender=request.user).order_by('-created_at').first()

    if latest_transfer:
        return JsonResponse({
            'progress': latest_transfer.progress,
            'status': latest_transfer.status,
        })

    return JsonResponse({'progress': 0, 'status': 'unknown'})


@login_required
def progress_page(request):
    transfer_id = request.session.get("transfer_id")
    if not transfer_id:
        return HttpResponse("No transfer in progress.", status=400)

    return render(request, "transfer/progress_page.html", {"transfer_id": transfer_id})


@staff_member_required
def transfer_dashboard(request):
    stalled_transfers = Transfer.objects.filter(progress__gte=70, status='pending')
    cancelled_transfers = Transfer.objects.filter(status='cancelled')

    return render(request, 'transfer/transfer_dashboard.html', {
        'stalled_transfers': stalled_transfers,
        'cancelled_transfers': cancelled_transfers
    })


@login_required
def support(request):
    return render(request, "transfer/support.html")
