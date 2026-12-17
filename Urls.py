from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('get/', views.get_reply, name='get_reply'),
]
