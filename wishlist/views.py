# wishlist/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import wishlistItem
from .forms import wishlistItemForm # <--- Make sure to import your new form!

def wishlist_dashboard(request):
    # 1. If you filled out the form and clicked "Add Item"
    if request.method == "POST" and 'add_item' in request.POST:
        form = wishlistItemForm(request.POST)
        if form.is_valid():
            form.save() # Saves it directly into the database!
            return redirect('wishlist_dashboard') # Refreshes the page to show it
            
    # 2. Otherwise, just prepare a fresh empty form
    else:
        form = wishlistItemForm()

    # Fetch all items to display in the table
    items = wishlistItem.objects.all().order_by('-created_at')
    
    context = {
        'items': items,
        'form': form # <--- Pass the form to our HTML page
    }
    return render(request, 'wishlist/dashboard.html', context)


#new function to handle claiming an item
def claim_item(request, item_id):
    if request.method == "POST":
        #find item by its specific id or throw and error if it doesnot exist
        item = get_object_or_404(wishlistItem, id=item_id)
        #change status to True
        item.is_claimed = True
        item.save()

    #reload the page so that they see the updated table instantly!
    return redirect('wishlist_dashboard')

# ... (Keep your wishlist_dashboard and claim_item functions exactly as they are)

# ➕ ADD THIS NEW FUNCTION AT THE VERY BOTTOM FOR YOUR FRIENDS
def public_wishlist(request):
    # Fetch all the items just like before
    items = wishlistItem.objects.all().order_by('-created_at')
    
    # Send them to a brand new, clean template that doesn't have the input form!
    return render(request, 'wishlist/public_list.html', {'items': items})