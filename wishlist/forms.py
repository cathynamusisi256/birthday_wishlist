#wishlist/forms.py
from django import forms
from .models import wishlistItem

class wishlistItemForm(forms.ModelForm):
    class Meta:
        model = wishlistItem
        #These are the fields i want to type into the screen
        fields = ['name', 'description', 'url_link', 'estimated_price']

        #this adds placeholders so the imput fields look nice
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Item Name(e.g., Crocs Shoes)'}),
            'description': forms.TextInput(attrs={'placeholder': 'Details(size, color, specifications...)', 'rows': 2}),
            'url_link': forms.TextInput(attrs={'placeholder': 'https://jumia.ug/...'}),
            'estimated_price': forms.NumberInput(attrs={'placeholder': 'Price in UGX'}),
            }