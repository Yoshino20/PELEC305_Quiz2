from django.urls import path

from . import views

urlpatterns = [
    path('', views.register_event, name='register_event'),
    path('success/', views.registration_success, name='registration_success'),
]
