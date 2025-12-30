from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.core.mail import send_mail, BadHeaderError
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, get_object_or_404, redirect
from .models import AccountCreation
from .forms import (
    AccountCreationForm,
    ContactForm,
    CustomUserCreationForm
)


# Create your views here.

def Index(request):
    data = {'pagetitle':"Bank of America"}
    return render(request, "index.html", data)
    
def About(request):
    data = {"pagetitle":"Bank of America",
    "subtitle":"About Boa"}
    return render(request,"about.html",data)
    
def Service(request):
    data = {"pagetitle":"Bank of America",
    "subtitle":"Boa Services"}
    return render(request,"service.html",data)
 

def Contact(request):
    

    return render(request, 'contact.html', {
        "pagetitle": "Contact Boa",
        "subtitle": "Contact Us",
        
    })


from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm


def CustomLogin(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # ✅ Redirect based on user type
            if user.is_staff:
                return redirect('/dashboard/')
            else:
                return redirect('/personalacc/')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {
        'form': form,
        'pagetitle': 'Login',
        'subtitle': 'Access your online account'
    })
  

  

def Signup(request):
    if request.user.is_authenticated:
        return redirect("/personalacc")

    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/create")
    else:
        form = CustomUserCreationForm()

    data = {
        "pagetitle": "Bank of America",
        "subtitle": "Signup to open an Online-Bank account with us.",
        "form": form  
    }
    return render(request, "registration/signup.html", data)


@login_required
def Dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "You are not authorized to view the staff dashboard.")
        return redirect('/')  # or wherever you want

    user_data = {
        "username": request.user.username,
        "email": request.user.email,
    }

    data = {
        "pagetitle": "Bank of America",
        "subtitle": "Admin Dashboard",
        "user_data": user_data
    }
    return render(request, "registration/dashboard.html", data)

  
    

    


def CreateAccount(request):
    form = AccountCreationForm(request.POST or None)
    data = {
        "pagetitle": "Bank of America",
        "subtitle": "Create Account",
        "form": form,
        
    }

    return render(request, "account/createaccount.html", data)
    
 
 

def PostProfile(request):
    uid = request.user.id  # Fix request.user_id issue
    rx = AccountCreation.objects.filter(user_id=uid).first()  # Correct existence check
    
    if rx:
        print("User exists!")
        print(rx)
    
    if request.method == "POST":
        fn = request.POST.get('firstname')
        ln = request.POST.get('lastname')
        acc = request.POST.get('account_type')
        dep = request.POST.get('deposit')
        dob = request.POST.get('date_of_birth')
        mst = request.POST.get('marital_status')
        add = request.POST.get('address')
        occu = request.POST.get('occupation')
        coun = request.POST.get('country')
        em = request.POST.get('email')
        ph = request.POST.get('phone')
        nok = request.POST.get('next_of_kin')
        rel = request.POST.get('relationship')
        idm = request.POST.get('id_means')
        idf = request.FILES['id_image']
        
        
        fh = FileSystemStorage()
        upldf = fh.save(idf.name, idf)
        
        # Create Account Entry
        val = AccountCreation(
            user_id=uid, firstname=fn, lastname=ln, account_type=acc,
            deposit=dep, date_of_birth=dob, marital_status=mst, address=add,
            occupation=occu, country=coun, email=em, phone=ph, next_of_kin=nok,
            relationship=rel, id_means=idm, id_image=idf
        )
        val.save()
    
        print("**User ID:", request.user.id)
        print(fn, ln, acc, dep, dob, mst, add, occu, coun, em, ph, nok, rel, idm, idf)
        print("Upload to:", upldf)
    
        return redirect("/account-success")



        

@login_required
def PersonalAccount(request):
    user_id = request.user.id
    account = AccountCreation.objects.filter(user_id=user_id).first()

    if not account:  
        return redirect('/create/')  # Ensure users complete account setup first

    data = {
        "pagetitle": "Bank of America",
        "subtitle": "Account Balance",
        "balance": account.deposit,
        "account_type": account.account_type,
        "firstname": account.firstname,
        "lastname": account.lastname
    }
    
    return render(request, "account/personal_acc.html", data)


def AccountSuccess(request):
    return render(request, 'account/account_success.html')



def admin_required(view):
    return user_passes_test(lambda u: u.is_staff)(view)

