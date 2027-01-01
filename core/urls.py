from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('how-consignment-works/', views.how_consignment_works, name='how_consignment_works'),
    path('support/', views.customer_support, name='customer_support'),
]