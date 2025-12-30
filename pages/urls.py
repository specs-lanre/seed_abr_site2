from django.urls import path
from .views import *

app_name = "pages"

urlpatterns = [
    path("", Index, name="homepage"),
    path("about/", About, name="aboutpage"),
    path("contact/", Contact, name="contactpage"),
    path("service/", Service, name="services"),
    path("login/", CustomLogin, name="login"),
    path("signup/", Signup, name="signup"),
    path("dashboard/", Dashboard, name="dashboard"),
    path("accounts/profile/", Dashboard, name="dashboard"),
    path("create/", CreateAccount, name="createaccount"),
    path("post_profile/", PostProfile, name="postprofile"),
    path("personalacc/", PersonalAccount, name="personal"),
    path("account-success/", AccountSuccess, name="account-success"),

]