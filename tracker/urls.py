"""
URL configuration for del_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# tracker/urls.py
from django.urls import path
from .views import create_shipment, update_shipment, track_shipment

app_name = 'tracker'

urlpatterns = [
    path('createshipment/', create_shipment, name='create_shipment'),
    path('track/', track_shipment, name='track_shipment'),
    path('update/<str:tracking_number>/', update_shipment, name='update_shipment'),
    
]
