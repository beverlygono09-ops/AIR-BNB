from django.urls import path
from . import views


urlpatterns = [
    
    path('', views.home, name='home'),
    path('listing/<int:listing_id>/', views.detail, name='detail'),
]