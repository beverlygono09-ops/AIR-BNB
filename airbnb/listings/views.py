from django.shortcuts import render
from .models import Listing


def home(request):
    all_listings = Listing.objects.all()
    
    return render(request, 'listings/home.html', {'listings': all_listings})


def detail(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    
    return render(request, 'listings/detail.html', {'listing': listing})
