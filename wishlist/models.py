from django.db import models

# Create your models here.
class wishlistItem(models.Model):
    #the name of the gift i want
    name = models.CharField(max_length=200)

    #a short description or details (optional)
    description = models.TextField(blank=True, null=True)

    #a link to aan online shop or image of the item (optional)
    url_link = models.URLField(max_length=500, blank=True, null=True)

    #an estimated price for the item (optional)
    estimated_price = models.DecimalField(max_digits=10, decimal_places=2, blank= True, null=True)

    #to check if a friend has claimed it (defaults to False/No)
    is_claimed = models.BooleanField(default=False)

    #automatically saves the exact date/time you added the item
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
     