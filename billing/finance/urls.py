from django.urls import path
from .views import transaction_list,amount_list
urlpatterns = [
    path('bill/',transaction_list),
    path('price/',amount_list),
    


    ]