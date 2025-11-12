from django.urls import path
from . import views

urlpatterns = [
    path('', views.topup_request, name='topup_request'),
]
