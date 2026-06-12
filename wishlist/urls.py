#wishlist/urls.py
from django.urls import path
from . import views

urlpatterns = [
    #this will be my main wishlist dashboard page
    path('', views.wishlist_dashboard, name='wishlist_dashboard'),
    #this dynamic URL handles when a friend clicks a claim button
    path('claim/<int:item_id>/', views.claim_item, name='claim_item'),
    #my friends will use this link !
    path('share/', views.public_wishlist, name='public_wishlist'),
]