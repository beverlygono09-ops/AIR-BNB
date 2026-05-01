from django.db import models


class Listing(models.Model):
    
    CATEGORY_CHOICES = [
        ('all', 'All Listings'),
        ('popular', 'Popular'),
        ('harare', 'Available in Harare'),
        ('bulawayo', 'Bulawayo'),
    ]
    
    title = models.CharField(max_length=100)        
    address = models.CharField(max_length=200)     
    price = models.IntegerField()                   
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='all')  # Which section
    
    image1 = models.URLField(blank=True)
    image2 = models.URLField(blank=True)
    image3 = models.URLField(blank=True)
    image4 = models.URLField(blank=True)
    image5 = models.URLField(blank=True)

    def __str__(self):
        return self.title


